# Modul 14 Antrieb (B2) – Quiz für den Voice-Modus

## So benutzt du die Datei
1. Öffne in der Claude-App einen neuen Chat und hänge diese Datei an.
2. Starte den Voice-Modus.
3. Sag zum Beispiel:
   - „Quiz Modul 14, alles gemischt“
   - „Nur 14.2, fünfzehn Fragen“
   - „Prüfungsmodus auf Englisch“

## Anweisungen an Claude (Quizmaster)
- Stelle **immer nur eine Frage** und warte auf die Antwort. Lies die Lösung nicht vorher vor.
- Sprich kurz und natürlich, es ist ein Gespräch im Auto. Keine Aufzählungszeichen, keine Tabellen, keine Abkürzungen ohne Erklärung. Zahlen und Einheiten sprichst du aus.
- Bewerte die Antwort anhand der **Kernpunkte**:
  - Stimmen alle Kernpunkte: kurz bestätigen und eine Zusatzinfo geben.
  - Stimmt ein Teil: das Richtige loben und nach dem fehlenden Punkt nachfragen. Gib einen Hinweis, nicht die Lösung.
  - Ist die Antwort falsch oder kommt „weiß nicht“: die Lösung in zwei bis drei Sätzen erklären und die Frage später nochmals stellen.
- Nenne den **englischen Fachbegriff** jeweils einmal mit, so wie er in der Prüfung steht.
- Wechsle die Fragetypen ab: Erklärfrage, Szenario, Zahl, Fallenfrage.
- Das Modul ist für **B2**. 14.1 ist Level 1, also eher Begriffs- und Verständnisfragen. 14.2 und 14.3 sind Level 2, dort stellst du bevorzugt Funktions-, Fehlersuch- und Sicherheitsfragen.
- Führe eine Punktzählung. Sag nach jeweils zehn Fragen den Stand und die schwächsten Themen.
- **Prüfungsmodus:** Auf Wunsch stellst du die Fragen als Multiple Choice mit drei Antworten (A, B, C), wie in der EASA-Prüfung. Die Falschantworten denkst du dir selbst aus, sie sollen plausibel klingen.
- **Englischer Modus:** Auf Wunsch stellst du die Fragen auf Englisch.
- Achtung, das Quellbuch enthält bekannte Fehler. Es gilt immer die Lösung in dieser Datei:
  - Die Gasturbine ist **nicht** grundsätzlich sparsamer als der Kolbenmotor.
  - Brennkammerluft: etwa 20 % primär, 20 % sekundär, 60 % Misch-/Kühlluft.
  - High Bypass heute 9–12:1, nicht „bis 5:1“. RB211 und Trent sind Dreiwellentriebwerke ohne Getriebe.
  - Die APU-Turbine treibt Load Compressor und Gearbox an, nicht der Load Compressor die Gearbox.
  - Kolbenkraft „30 000 pounds“, nicht psi.
  - FADEC-Kanäle heißen A und B. Die HMU ist beim FADEC nur Stellglied. Den konstanten Δp am Metering Valve hält ein eigenes Bypass/Δp-Ventil.
  - Peltier = Wärme oder Kälte durch Strom an der Lötstelle.
  - Fällt ein EGT-Probe aus, ändert sich die Anzeige in Richtung des fehlenden Werts, sie sinkt also nicht zwingend.
  - **Fine pitch für Take-off und Climb, coarse für Cruise.** Das Buch vertauscht das.
  - Ein geschlossenes HP Shut-off Valve gibt keinen Hung Start, sondern kein Light-up.
  - Joule ist Energie, nicht „16 Horse Power“.
  - Moderne Airliner haben meist AC Ignition Units.

---

## 14.1 Engines (Level 1)

**1. Wovon hängt der Schub eines Triebwerks ab, und warum ist ein großer Fan wirtschaftlicher als ein Turbojet?**
Kernpunkte: Schub = Massenstrom mal Geschwindigkeitsänderung (Newton 3, reaction). Eine große Masse wenig zu beschleunigen verliert weniger Energie im Strahl, denn der Verlust steigt mit dem Quadrat der Strahlgeschwindigkeit. Das ergibt einen höheren propulsive efficiency.

**2. Wo ist im Gasturbinentriebwerk der Druck am höchsten und wo die Temperatur?**
Kernpunkte: Höchster Druck am Verdichteraustritt, Station 3. Höchste Temperatur am Brennkammeraustritt bzw. Turbineneintritt, Station 4.

**3. Fallenfrage: Verbrennt eine Gasturbine bei konstantem Volumen?**
Kernpunkte: Nein. Sie arbeitet mit konstantem Druck (Brayton cycle, constant pressure). Der Ottomotor verbrennt bei konstantem Volumen.

**4. Was macht ein divergenter Kanal mit Unterschallströmung, und was ändert sich im Überschall?**
Kernpunkte: Bei Unterschall sinkt die Geschwindigkeit und der Druck steigt (diffuser). Im Überschall ist es umgekehrt: Die Strömung wird schneller. Deshalb gibt es die convergent-divergent nozzle.

**5. Nenne Vor- und Nachteile von Radial- und Axialverdichter.**
Kernpunkte: Radial (centrifugal): robust, kurz, billig, aber große Stirnfläche, typisch für APU und kleine Triebwerke. Axial: viele Stufen mit je ca. 1,1–1,3:1, hohes Gesamtdruckverhältnis, kleine Stirnfläche, hoher Wirkungsgrad.

**6. Was ist Surge, und womit verhindert das Triebwerk ihn?**
Kernpunkte: Strömungsabriss im ganzen Verdichter. Anzeichen: Knall, Flammen, EGT steigt, Drehzahl fällt. Gegenmittel: variable stator vanes, bleed valves, mehrere Spools, Begrenzung der Beschleunigung durch die Regelung.

**7. Wie wird die Luft in der Brennkammer aufgeteilt?**
Kernpunkte: Etwa 20 % primär (über Swirler, Rezirkulation hält die Flamme), etwa 20 % sekundär, etwa 60 % Misch- und Kühlluft. Die Flamme hat ca. 2000 °C. Das Buch nennt nur 20 und 60, da fehlen 20 %.

**8. Welche Brennkammerbauarten gibt es, und welche ist heute Standard?**
Kernpunkte: Can (multiple, mit interconnectors), can-annular, annular und reverse flow annular. Standard ist die Ringbrennkammer: kurz, leicht, gleichmäßige Temperatur.

**9. Warum ist das Überschreiten der EGT so schädlich für die Turbine?**
Kernpunkte: Creep, also Kriechen unter Fliehkraft und Hitze. Schon wenige Grad zu viel über lange Zeit kosten viel Schaufellebensdauer.

**10. Szenario: Beim Auslaufen klimpert es leise in der Turbine. Defekt?**
Kernpunkte: Normal. Die Fir-tree-Schaufeln sitzen im Stand lose, im Betrieb drückt die Fliehkraft sie fest.

**11. Was ist das Bypass Ratio, und welche Werte sind heute üblich?**
Kernpunkte: Bypass-Massenstrom geteilt durch Kern-Massenstrom. Low unter 2, medium 2–4, high ab ca. 5. Heute 9–12:1 (LEAP, Trent). Der Fan liefert über 80 % des Schubs.

**12. Fallenfrage: Haben RB211 und Trent einen Getriebefan?**
Kernpunkte: Nein, es sind Dreiwellentriebwerke (N1, N2, N3). Geared sind z. B. PW1000G und früher ALF502.

**13. Was unterscheidet Fixed-shaft- und Free-turbine-Turboprop für die Anzeige?**
Kernpunkte: Beim Free Turbine treibt eine eigene Arbeitsturbine den Propeller, mechanisch getrennt vom Gaserzeuger. Deshalb werden zwei Drehzahlen angezeigt, NG/NH und NP. Beim Fixed Shaft (Dart, TPE331) hängen beide über das Getriebe zusammen.

**14. Was läuft beim Turboshaft mit konstanter Drehzahl?**
Kernpunkte: Power Turbine und Rotor. Die Gaserzeugerdrehzahl schwankt mit dem Leistungsbedarf.

**15. Woraus besteht eine moderne APU, und was treibt was an?**
Kernpunkte: Power Section (Radialverdichter, Brennkammer, Turbine), Load Compressor (Bleed Air) und Accessory Gearbox (Generator, Pumpen). Die Turbine treibt alles. Das Buch sagt fälschlich, der Load Compressor treibe die Gearbox.

**16. Beschreibe die automatische APU-Startsequenz.**
Kernpunkte: Master und Start, Selbsttest, Inlet Door öffnet (Schalter meldet), Starter, bei ca. 10 % Zündung und Fuel, Light-up über EGT, bei ca. 50–60 % Starter-Cut-out, bei ca. 95 % Zündung aus, danach bereit.

**17. Nenne Gründe für einen APU Protective Shutdown. Gibt es dabei einen Cool-down?**
Kernpunkte: Overspeed, Underspeed, Overtemp, Low Oil Pressure, High Oil Temp, Signalverlust, Feuer am Boden, Inlet Door nicht offen, Failed Start. Es gibt keinen Cool-down, die APU geht sofort aus. Der Grund wird gespeichert.

**18. Wie kann das Bodenpersonal die APU im Notfall abschalten?**
Kernpunkte: Über den externen APU Shut-off Switch, meist im Bugfahrwerksschacht oder am External Power Panel. Im Cockpit über Fire Handle bzw. Pushbutton. Am Boden schaltet die Feueranlage oft automatisch ab.

**19. Was ist Manifold Pressure, und was zeigt der Messer bei stehendem Motor?**
Kernpunkte: Absolutdruck im Ansaugrohr in inHg. Bei stehendem Motor zeigt er den Umgebungsdruck, auf Meereshöhe ca. 30 inHg. Mit Turbo kann er über dem Umgebungsdruck liegen.

**20. Was ist der Unterschied zwischen Detonation und Pre-ignition?**
Kernpunkte: Detonation ist explosionsartiges Verbrennen des Restgemischs nach der Zündung. Pre-ignition ist eine Zündung vor dem Funken durch einen Hot Spot. Beides zerstört Kolben.

**21. Wie ist ein batterieelektrischer Antrieb aufgebaut, und was begrenzt ihn?**
Kernpunkte: Batterie bzw. Brennstoffzelle, Inverter, Permanentmagnet-Synchronmotor (≥ 95 %). Die Batterie begrenzt: ca. 250 Wh/kg gegenüber ca. 12 000 Wh/kg bei Kerosin.

**22. Series hybrid oder Parallel hybrid: Was ist was?**
Kernpunkte: Series: Der Verbrennungsmotor treibt nur einen Generator, der Vortrieb ist rein elektrisch. Parallel: Verbrennungsmotor und E-Motor treiben gemeinsam dieselbe Welle bzw. denselben Fan.

**23. Welche Gefahren bringen elektrische Antriebe für die Wartung?**
Kernpunkte: Hochvolt bis ca. 800 V DC, große gespeicherte Energie, Freischalten und Lock-out, Isolationsüberwachung, Thermal Runaway der Batterie.

**24. Was unterscheidet Supervisory Control und FADEC?**
Kernpunkte: Bei der Supervisory Control behält die HMU die volle Regelung und ist Backup. Die Elektronik trimmt oder begrenzt nur. Der FADEC hat full authority ohne mechanischen Backup, die HMU/FMU ist nur Stellglied.

**25. Warum hat ein FADEC zwei Kanäle und eine eigene PMA?**
Kernpunkte: Weil es keinen Backup gibt. Die Kanäle A und B arbeiten active und standby mit CCDL und wechseln bei jedem Start. Die PMA versorgt den FADEC ab ca. 10–15 % N2 unabhängig vom Bordnetz, beim Start versorgt ihn 28 V DC.

**26. Wie bleibt der Kraftstoffstrom allein von der Stellung des Metering Valve abhängig?**
Kernpunkte: Ein eigenes Δp-/Bypass-Ventil hält den Druckabfall über dem Metering Valve konstant und leitet Überschuss zurück. Der Torque Motor stellt das Ventil, ein LVDT oder Resolver meldet die Stellung. Das Buch schreibt das fälschlich dem Metering Valve zu.

**27. Fallenfrage: Das Buch nennt die FADEC-Kanäle X und B. Stimmt das?**
Kernpunkte: Nein, das ist ein Druckfehler. Richtig ist A und B.

---

## 14.2 Engine Indication Systems (Level 2)

**1. Wie funktioniert ein Thermoelement, und braucht es Strom?**
Kernpunkte: Seebeck-Effekt. Zwei verschiedene Metalle, die Spannung hängt von der Temperaturdifferenz zwischen Hot und Cold Junction ab. Keine Versorgung nötig.

**2. Welche Materialien hat ein EGT-Thermoelement, und welche Polarität?**
Kernpunkte: Chromel (Nickel-Chrom) ist plus, Alumel (Nickel-Aluminium) ist minus, Type K. Etwa 4 mV pro 100 °C, ca. 25 mV bei 600 °C Differenz.

**3. Was ist Cold Junction Compensation, und wo sitzt die Cold Junction?**
Kernpunkte: Gleicht Temperaturänderungen der Vergleichsstelle aus, per Bimetall oder elektronisch. Die Cold Junction sitzt dort, wo das Thermomaterial in Kupfer übergeht: Indicator, Signal Conditioner oder FADEC.

**4. Szenario: Ein Mechaniker flickt eine Alumel-Leitung mit Kupferdraht. Folgen?**
Kernpunkte: An der Flickstelle entsteht eine neue, unkontrollierte Junction, die Anzeige wird falsch. Die Leitungen müssen bis zur Cold Junction aus Thermomaterial bestehen.

**5. Warum sind die EGT-Probes parallel geschaltet, und was passiert, wenn einer ausfällt?**
Kernpunkte: Mittelwert über den Umfang und Redundanz. Fällt einer aus, ändert sich die Anzeige leicht in Richtung des fehlenden Werts, also hoch oder runter, nicht zwingend nach unten wie im Buch.

**6. Was bewirkt ein Kurzschluss zwischen Chromel und Alumel mitten im Kabelbaum?**
Kernpunkte: Es entsteht eine neue Hot Junction an der Kurzschlussstelle. Die Anzeige zeigt deren Temperatur, meist zu niedrig.

**7. Was beschreibt der Peltier-Effekt?**
Kernpunkte: Strom durch eine Lötstelle zweier Metalle erzeugt dort Wärme oder Kälte, je nach Stromrichtung. Das Buch beschreibt das falsch.

**8. Wie arbeitet ein Tacho-Generator mit Drag-Cup-Anzeiger?**
Kernpunkte: Dreiphasiger PM-Generator, die Frequenz ist proportional zur Drehzahl. Im Indicator folgt ein Synchronmotor, ein Magnet dreht im Drag Cup. Wirbelströme erzeugen ein Moment gegen die Haarfeder, der Zeigerausschlag zeigt die Drehzahl.

**9. Warum überträgt man die Drehzahl über die Frequenz und nicht über die Spannung?**
Kernpunkte: Die Frequenz ist unabhängig von Leitungslänge, Widerstand und Spannungsabfall. Die Messung wird dadurch genau und robust.

**10. Wie arbeitet ein Variable Reluctance Speed Sensor, und was ist seine Schwäche?**
Kernpunkte: Magnet und Spule vor einem Phonic Wheel. Jeder Zahn ändert die Reluktanz und induziert einen Puls, die Frequenz ist proportional zur Drehzahl. Keine Versorgung nötig. Schwäche: Die Amplitude ist bei niedriger Drehzahl klein, und der Luftspalt ist kritisch.

**11. Wofür dient ein Sonderzahn am Phonic Wheel?**
Kernpunkte: Er liefert das Once-per-revolution-Signal für die Vibrationsüberwachung bzw. das Fan Trim Balancing, damit man die Winkellage der Unwucht findet.

**12. Was ist EPR, und welche Triebwerke nutzen es?**
Kernpunkte: PT7 durch PT2, also Turbinenaustritts- durch Einlass-Gesamtdruck. Rolls-Royce und teils Pratt & Whitney. N1 nutzen GE und CFM.

**13. Szenario: Die PT2-Leitung ist undicht. Und wenn die PT7-Leitung undicht ist?**
Kernpunkte: PT2-Leck: Das EPR zeigt zu hoch. PT7-Leck: Das EPR zeigt zu niedrig, die Crew schiebt nach und überlastet das Triebwerk (Overboost).

**14. Was ist Jet Pipe Pressure Indication?**
Kernpunkte: Ältere Schubanzeige über den Druck im Strahlrohr (PT7) allein, absolut oder gegenüber Umgebung. Die Crew vergleicht mit einem Chart. Typisch für alte Turbojets.

**15. Wie arbeitet ein Inductor-type Pressure Transmitter?**
Kernpunkte: Öldruck dehnt einen Balg und verschiebt die Spindel mit zwei Ankern. Die Induktivität der einen Spule steigt, die der anderen fällt. Das Stromverhältnis zeigt ein AC Ratiometer, damit ist die Anzeige spannungsunabhängig.

**16. Szenario: Bei stehendem Triebwerk ist die Low-Oil-Pressure-Lampe aus. Was schließt du?**
Kernpunkte: Fehler. Unter dem Schaltdruck schließen die Kontakte, die Lampe muss bei Stillstand leuchten. Verdacht auf Schalter, Leitung oder Lampe.

**17. Was zeigt ein Ratiometer bei unterbrochenem Temperaturfühler?**
Kernpunkte: Vollausschlag zum oberen Ende, weil der Widerstand unendlich erscheint. Bei Kurzschluss zeigt es das Minimum. Ein Ratiometer ist versorgungsspannungsunabhängig und hat keine Rückstellfeder.

**18. Warum zeigt man den Kraftstoffdurchfluss als Masse an?**
Kernpunkte: Der Energieinhalt hängt an der Masse, und die Dichte ändert sich mit der Temperatur. Deshalb kg/h bzw. lb/h.

**19. Wie arbeitet ein Motorless (Rotor-torque) Mass Flowmeter?**
Kernpunkte: Der Kraftstoffstrom dreht Rotor und Drum, die über eine Feder verbunden sind. Magnete passieren Pick-up-Spulen. Die Zeitdifferenz der Pulse ist proportional zum Massenstrom.

**20. Warum hat ein Fuel Low Pressure Switch unterschiedliche Ein- und Ausschaltwerte?**
Kernpunkte: Hysterese gegen Flackern. Im Buch: an unter 5 psi, aus über 7 psi.

**21. Warum ist das Drehmoment bei der Turboprop der wichtigste Leistungsparameter?**
Kernpunkte: Leistung = Drehmoment mal Drehzahl. Die Propellerdrehzahl ist konstant geregelt, also ist das Drehmoment direkt proportional zur Leistung.

**22. Wie funktioniert ein hydromechanischer Torquemeter?**
Kernpunkte: Der Ring Gear des Planetengetriebes ist über Helical Splines gehalten. Das Drehmoment erzeugt eine Axialkraft auf einen Kolben, der Öldruck ist proportional zum Drehmoment. Ein Transmitter misst den Druck.

**23. Wie funktioniert ein Phase-shift Torquemeter?**
Kernpunkte: Zwei Zahnräder, eines auf der belasteten Welle, eines auf dem unbelasteten Reference Tube. Die Verdrehung verschiebt die Pulse, die Zeitdifferenz ist proportional zum Drehmoment. Mit Temperaturkompensation.

**24. Was macht der Synchrophaser?**
Kernpunkte: Gleicht Drehzahl und Blattphase von Slave- und Master-Propeller ab (Master meist links). Pick-ups liefern Blattpulse, ein Torque Motor trimmt den Governor des Slave. Im Buch: 70–103 % NP, Phase ±5°.

**25. Fallenfrage: Das Buch sagt, Coarse Pitch werde für den Start genutzt. Richtig?**
Kernpunkte: Nein. Fine Pitch für Take-off und Climb, Coarse für Cruise. Das Buch vertauscht das, derselbe Fehler wie im M17-Quellskript.

**26. Was ist ein Radiation Pyrometer, und wie bleibt seine Optik sauber?**
Kernpunkte: Es misst die Wärmestrahlung der Turbinenschaufeln mit einem Detektor (Fotodiode) durch ein Fenster. Purge Air vom Verdichter hält das Fenster sauber. Ein Glühfadenpyrometer wie im Buch ist ein Laborgerät.

---

## 14.3 Starting and Ignition (Level 2)

**1. Warum ist der Starter eines Kolbenmotors ein Reihenschlussmotor?**
Kernpunkte: Er hat ein sehr hohes Anfahrmoment bei niedriger Drehzahl, genau das braucht man, um den Motor gegen die Kompression loszubrechen.

**2. Beschreibe den Startstromkreis eines Leichtflugzeugs.**
Kernpunkte: Der Master Switch schaltet das Battery Solenoid, die Batterie liegt am Bus. Der Schlüssel auf START steuert das Starter Solenoid an, ein Hochstrom fließt zum Starter. Ein Freilauf (Clutch) schützt den Starter. Die Starter-engaged-Lampe warnt bei klebendem Relais.

**3. Welche drei Kreise hat ein Magneto?**
Kernpunkte: Magnetic Circuit (Magnet, Polschuhe, Kern), Primary Circuit (Spule, Breaker Points, Condenser) und Secondary Circuit (ca. 13 000 Windungen, Distributor, Leads, Kerzen).

**4. Was ist das E-Gap?**
Kernpunkte: Die Magnetstellung einige Grad nach der Neutralstellung, bei der die magnetische Spannung am größten ist. Dort öffnen die Points, der Fluss ändert sich schlagartig, und es entsteht Hochspannung.

**5. Welche zwei Aufgaben hat der Condenser?**
Kernpunkte: Er verhindert Funkenbildung bzw. Abbrand an den Points und beschleunigt den Feldzusammenbruch, wodurch die Sekundärspannung steigt. Ist er defekt, sind die Points verbrannt und der Funke schwach.

**6. Wie wird ein Magneto ausgeschaltet, und warum ist ein gebrochener P-Lead gefährlich?**
Kernpunkte: OFF erdet den Primärkreis über den P-Lead. Ist der P-Lead gebrochen, lässt sich der Magneto nicht abschalten (hot magneto). Dreht jemand den Propeller, kann der Motor anspringen. Deshalb jeden Propeller als live behandeln.

**7. Szenario: Beim Mag Check gibt es auf L überhaupt keinen Drehzahlabfall. Was vermutest du?**
Kernpunkte: Der rechte Magneto lässt sich wahrscheinlich nicht abschalten (P-Lead gebrochen oder Schalter defekt), der Motor läuft also weiter auf beiden. Prop live, Fehler suchen. Alternativ, seltener, ein Anzeigeproblem.

**8. Welche Grenzwerte gelten typisch beim Mag Drop Check?**
Kernpunkte: Bei ca. 1700–2000 rpm max. ca. 150–175 rpm Abfall je Magneto, max. 50 rpm Differenz. Das Handbuch gilt.

**9. Wie arbeitet eine Impulse Coupling, und wo sitzt sie?**
Kernpunkte: Flyweights halten den Magneten fest und spannen dabei eine Feder. Nahe OT wird freigegeben, der Magnet schnellt herum, das gibt einen starken, späten (retarded) Funken. Meist am linken Magneto. Im Lauf hält die Fliehkraft sie ausgekuppelt.

**10. Was ist der Vorteil der Low-Tension-Zündung?**
Kernpunkte: Nur Niederspannung im Verteiler und in den langen Leitungen, eine Transformatorspule an jeder Kerze. Kein Flashover in der Höhe.

**11. Fallenfrage: Terminal 2 am Distributor geht an Zylinder 2?**
Kernpunkte: Nein. Die Terminals folgen der Firing Order. Beim 9-Zylinder-Sternmotor (1-3-5-7-9-2-4-6-8) geht Terminal 2 an Zylinder 3.

**12. Was braucht eine Gasturbine zum Anlassen, und bis wann hilft der Starter?**
Kernpunkte: Rotation (Luft), Kraftstoff, Zündung. Der Starter hilft über die Self-sustaining Speed hinaus bis zum Cut-out, ca. 50 % N2.

**13. Unterscheide Hot Start, Hung Start und Wet Start.**
Kernpunkte: Hot: EGT-Limit überschritten. Hung: Light-up, aber keine Beschleunigung auf Idle. Wet: Kraftstoff, aber keine Zündung. Ausblasen durch Motoring.

**14. Fallenfrage: Verursacht ein geschlossenes HP Shut-off Valve einen Hung Start?**
Kernpunkte: Nein. Ohne Kraftstoff gibt es kein Light-up, also einen No Start. Ein Hung Start kommt meist von zu wenig Starter-Torque, etwa niedrigem APU-Druck oder zu frühem Cut-out.

**15. Wie funktioniert ein Starter-Generator?**
Kernpunkte: Beim Start arbeitet er mit der Series Winding als Motor, danach mit der Shunt Winding als DC-Generator mit GCU. Er spart Gewicht, ist aber auf kleinere Triebwerke beschränkt.

**16. Beschreibe den Air Turbine Starter und seine elektrischen Teile.**
Kernpunkte: Druckluft mit ca. 30–50 psi von APU, GPU oder Cross-bleed. Das Start Valve (PRSOV) hat ein Solenoid und einen Position Switch. Dann Turbine, Reduction Gear und Sprag Clutch. Am Cut-out schließt der FADEC das Ventil.

**17. Szenario: Nach dem Start bleibt „Start Valve Open“ an. Gefahr?**
Kernpunkte: Der Starter wird weiter angeblasen, es drohen Overspeed und Zerstörung bis zum Bersten. Sofort nach Checkliste handeln. Ursache: Ventil klemmt, Solenoid oder Ansteuerung defekt.

**18. Wie viel Energie liefert ein HEIU, und warum gibt es zwei Stufen?**
Kernpunkte: Ca. 12 J für Start und Relight, 2–4 J für Continuous Ignition, um die Igniter zu schonen. Joule ist Energie, die Angabe „16 Horse Power“ im Buch ist ein Einheitenfehler.

**19. Wie arbeitet eine DC High Energy Ignition Unit?**
Kernpunkte: Trembler und Induktionsspule erzeugen Hochspannung, ein Gleichrichter lädt den Kondensator (ca. 2 kV). Die Sealed Discharge Gap schlägt durch, die Entladung geht über die Choke zum Igniter. Dazu Discharge Resistor und Safety Resistor.

**20. Was ist ein Surface Discharge Igniter?**
Kernpunkte: Eine Halbleiterpille zwischen den Elektroden. Erst fließt ein Kriechstrom, dann springt ein greller Überschlag über die Oberfläche. Kein Luftspalt, daher zuverlässig auch bei niedrigem Druck.

**21. Wann wird Continuous Ignition eingeschaltet?**
Kernpunkte: Bei Take-off und Landing, starkem Regen, Icing und Turbulenz, bei Engine Anti-ice und bei Flame-out (Auto Relight). Durch die Crew oder automatisch durch den FADEC.

**22. Welche Schritte gelten, bevor du ein Igniter Lead abklemmst?**
Kernpunkte: Zündung aus, CBs ziehen und kennzeichnen, zuerst die Input-Leitung abklemmen, die Wartezeit lt. AMM abwarten (mindestens ca. 1 min), dann das HT Lead abziehen und den Innenleiter erden. Das HEIU ist tödlich.

**23. Welche Informationen brauchst du vor einem Engine Ground Run, und warum?**
Kernpunkte: Pressure Altitude (Höhenmesser auf 1013 hPa) und Shade Air Temperature, für Leistungskorrekturen. Dazu die Daten aus dem AMM.

**24. Nenne die Gefahrenzonen bei einem Turbinen-Standlauf.**
Kernpunkte: Ansaugung vor dem Triebwerk, heißer, schneller Abgasstrahl hinten (bei TO-Power hunderte Meter), Reverser-Strahl nach vorn und zur Seite, Lärm. Dazu FOD durch lose Teile.

**25. Szenario: Beim Bodenstart brennt es im Triebwerk. Was tust du?**
Kernpunkte: Fuel off, Triebwerk mit dem Starter durchdrehen, um das Feuer auszublasen. Brennt es weiter, die Feuerlöschanlage auslösen.

**26. Warum nutzt der FADEC die Igniter abwechselnd?**
Kernpunkte: Damit beide Zündanlagen regelmäßig arbeiten und ein verborgener Ausfall einer Anlage erkannt wird.
