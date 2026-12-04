# Lernmaterial EASA Part-66 – Arbeitsmuster

Dieses Repo enthält Lernmaterial zu EASA Part-66 Modulen. Modul 17 (Propeller) ist das Referenzbeispiel. **Jedes weitere Modul wird nach genau diesem Muster gebaut.**

## Nutzerwünsche (verbindlich)
- Die Gliederung folgt immer dem **EASA Part-66 Appendix I Syllabus** des Moduls: Submodule (z. B. 17.1 … 17.7), deren Syllabus-Inhalte und Levels (A/B1/B2/B3). Das Ziel ist die B1-Prüfung. Ausnahmen: **M5 und M14 sind nach dem B2-Syllabus gebaut** (Nutzerwunsch, Levels B2; M5 inkl. 5.7–5.9; M14 gibt es nur für B2).
- Das Quellskript des Nutzers ist die Hauptquelle. Lücken gegenüber dem Syllabus werden ergänzt und als Ergänzung markiert.
- **Fehler im Quellskript** werden klar benannt und richtiggestellt. Beispiel aus M17: fine/coarse beim Start vertauscht, Eddy Current „nur ferrous“.
- Vorlesungen **ausführlich**: pro Submodul ca. 1.700–4.000 Wörter, das ergibt etwa 12–25 Minuten Audio. Bei Level-3-Submodulen eher mehr. Referenz sind die Skripte in `vorlesung/en` und `vorlesung/de`. Mit Erklärungen des Warum, Beispielen aus der Praxis, Merksätzen, Prüfungsfallen und einer kurzen Wiederholung am Ende. Zu kurz ist schlecht.
- **Deutsche Fassung: rein deutsch.** Keine englischen Fachbegriffe in der deutschen Audio-Fassung, das stört. Deutsche Fachbegriffe verwenden.
- **Englische Fassung:** komplett englisch, mit den Original-Prüfungsbegriffen.
- **Stimme: warm, weiblich.**
  - Englisch: Kokoro `af_heart`, Geschwindigkeit 0.95.
  - Deutsch: Piper `de-kerstin-low`.
- Je **ein MP3 pro Submodul und Sprache**.

## Dateien pro Modul
Modul 17 liegt im Repo-Root (Referenz). Jedes weitere Modul bekommt einen eigenen Unterordner, z. B. `M16/` mit derselben Struktur.

| Datei | Inhalt |
|---|---|
| `M<nr>_Lernskript_EASA.md` | Lernskript, deutsch mit englischen Begriffen fett. Syllabus- und Level-Tabelle, Inhalte je Submodul, Fehler im Quellskript, Prüfungsfallen, Diskussionsfragen |
| `M<nr>_Quiz_Voice.md` | Quiz für den Voice-Modus: Quizmaster-Anweisungen oben, dann Fragen je Submodul mit Kernpunkten. Etwa 10–20 Fragen pro Submodul, Mischung aus Erklär-, Szenario-, Zahlen- und Fallenfragen |
| `vorlesung/en/<submodul>.txt` | Englisches Vorlesungsskript, gesprochener Stil |
| `vorlesung/de/<submodul>.txt` | Deutsches Vorlesungsskript, rein deutsch, gesprochener Stil |
| `vorlesung/mp3_en/`, `vorlesung/mp3_de/` | Fertige MP3s |

## Aufbau eines Vorlesungsskripts (pro Submodul)
1. Modul und Submodul nennen, die Syllabus-Inhalte vorlesen, das Level und seine Bedeutung nennen.
2. Inhalt in der Reihenfolge der Syllabus-Punkte: erst das Prinzip, dann Details, Zahlen und Praxisbeispiele.
3. Hinweise auf Fehler im Quellskript.
4. Prüfungsfallen.
5. Zusammenfassung in fünf bis acht Merksätzen, dazu eine Aufforderung zur Selbstabfrage.

**Sprechstil:** keine Tabellen, keine Klammern, keine Symbole. Zahlen und Einheiten ausschreiben, wo nötig („null Komma null vier null Zoll“). Abkürzungen buchstabieren: „C T M“, „P S I“. Kurze Sätze, ein Absatz pro Gedanke.

## Sprachausgabe (TTS)
Online-Dienste (Microsoft Edge TTS, Google) sind aus der Cloud-Umgebung blockiert. Die Modelle kommen von GitHub-Releases:
- Kokoro:
  - `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx`
  - `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin`
  - Installation: `pip install kokoro-onnx soundfile`
- Piper: `https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-de-kerstin-low.tar.gz`
  - Installation: `pip install piper-tts`

Erzeugung mit `tools/tts.py <voices-dir> <skript.txt> <ausgabe-dir> <en|de> ["Album-Titel"]`:
- Das Skript wird an `### <nr> <Titel>` in Kapitel geteilt, jedes Kapitel ergibt ein MP3.
- Dateiname `M<modul>_<EN|DE>_<nr>_<Titel>.mp3`, Umlaute werden umschrieben (ä → ae). Pro Submodul eine eigene `.txt` ist praktisch, mehrere Worker können dann parallel laufen.
- Ausgabe: 24 kHz, Mono, 64 kbit/s, Lautheit normalisiert.
- Kokoro braucht etwa 0,5 × Echtzeit auf 4 CPUs. Lange Läufe im Hintergrund starten.
