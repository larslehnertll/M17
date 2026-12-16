import sys, re, wave, subprocess, os, numpy as np
from piper import PiperVoice
from kokoro_onnx import Kokoro
V, script, outdir, lang = sys.argv[1:5]
ALBUM = sys.argv[5] if len(sys.argv) > 5 else ""
SR = 24000
kok = Kokoro(f"{V}/kokoro-v1.0.onnx", f"{V}/voices-v1.0.bin")
de = PiperVoice.load(f"{V}/de-kerstin-low.onnx") if lang == "de" else None
def rs(a, sr):
    a = a.astype(np.float32)
    if sr != SR:
        n = int(len(a)*SR/sr); a = np.interp(np.linspace(0, len(a)-1, n), np.arange(len(a)), a)
    return a
def en(text):
    out = []
    for s in re.split(r"(?<=[.!?:])\s+", text.strip()):
        if re.search(r"\w", s):
            a, sr = kok.create(s, voice="af_heart", speed=0.95, lang="en-us")
            out += [rs(a*32767, sr), np.zeros(int(SR*0.25))]
    return np.concatenate(out) if out else np.zeros(0)
def ge(text):
    parts = []; sr = None
    for c in de.synthesize(text):
        sr = c.sample_rate; parts.append(np.frombuffer(c.audio_int16_bytes, dtype=np.int16))
    return rs(np.concatenate(parts), sr) if parts else np.zeros(0)
sil = lambda s: np.zeros(int(SR*s))
txt = open(script, encoding="utf-8").read()
os.makedirs(outdir, exist_ok=True)
for c in re.split(r"^### ", txt, flags=re.M)[1:]:
    title, body = c.split("\n", 1)
    num = title.split()[0]
    out = [sil(0.5)]
    for para in [p for p in body.split("\n") if p.strip()]:
        m = re.fullmatch(r"\s*\[pause (\d+(?:\.\d+)?)\]\s*", para)
        if m: out.append(sil(float(m.group(1)))); continue
        if lang == "en":
            out.append(en(para.replace("{", "").replace("}", "")))
        else:
            for seg in re.split(r"(\{[^}]*\})", para):
                if not re.search(r"\w", seg): continue
                if seg.startswith("{"): out += [sil(0.05), en(seg[1:-1])[:-int(SR*0.2)], sil(0.05)]
                else: out.append(ge(seg.strip()))
        out.append(sil(0.6))
    audio = np.clip(np.concatenate(out), -32767, 32767).astype(np.int16)
    t2 = title
    for a, b in (("ä","ae"),("ö","oe"),("ü","ue"),("Ä","Ae"),("Ö","Oe"),("Ü","Ue"),("ß","ss")): t2 = t2.replace(a, b)
    slug = re.sub(r"[^A-Za-z0-9]+", "_", t2).strip("_")
    mod = num.split(".")[0]
    pre = f"M{mod}_{lang.upper()}"
    wav = f"{outdir}/tmp_{num}.wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(audio.tobytes())
    mp3 = f"{outdir}/{pre}_{slug}.mp3"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16", "-ar", "24000", "-ac", "1", "-b:a", "64k",
        "-metadata", f"title={pre} {title}", "-metadata", f"album={ALBUM or 'Modul ' + mod}", "-metadata", f"track={num.split('.')[1]}", mp3], check=True)
    os.remove(wav); print(os.path.basename(mp3), round(len(audio)/SR/60, 1), "min", flush=True)
