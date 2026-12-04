# Modul 14 – Propulsion · Lernskript nach EASA Part-66 Syllabus (Kategorie B2)

Grundlage ist das Quellbuch „Module 14 – Propulsion (Summary Book)“. Gegliedert ist das Skript nach EASA Part-66, Appendix I, Modul 14, mit den **Levels für B2**. Die Erklärungen sind auf Deutsch. **Englische Originalbegriffe stehen fett**, so wie sie in der Prüfung vorkommen.

> Modul 14 gibt es nur für B2 (B1 lernt Antrieb in Modul 15 bzw. 16). Lücken des Buches gegenüber dem Syllabus sind als **Ergänzung** markiert.

| Syllabus | Thema | Level B2 |
|---|---|---|
| 14.1 | Engines: turbine, APU, piston, electric and hybrid engines, engine control and fuel metering (FADEC) | 1 |
| 14.2 | Electric/electronic engine indication systems | 2 |
| 14.3 | Starting and ignition systems | 2 |

> Bitte die Levels mit der aktuell gültigen Fassung von Part-66 Appendix I abgleichen.
> - Level 1: Grundbegriffe kennen, einfach beschreiben, Fachwörter richtig verwenden.
> - Level 2: Theorie und Praxis allgemein verstehen, Systeme mit Beispielen beschreiben, Wissen in der Fehlersuche anwenden.

Zu jedem Submodul gibt es eine Vorlesung als MP3, auf Englisch (`vorlesung/mp3_en`) und auf Deutsch (`vorlesung/mp3_de`, rein deutsch).

---

## 14.1 Engines (Level 1)

**Syllabus:** **turbine engines** (constructional arrangement and operation of **turbojet, turbofan, turboshaft, turbopropeller** engines); **auxiliary power units (APU)**: purpose, operation, protective systems; **piston engines**; **electric and hybrid engines**; **engine control and fuel metering systems** including **electronic engine control (FADEC)**.

### Prinzip
- Schub durch **reaction** (Newton 3): **thrust = mass flow × change of velocity**.
- Große Masse wenig beschleunigen (Propeller, großer **fan**) ist effizienter als kleine Masse stark beschleunigen (**turbojet**). Grund: Die Verlustenergie im Strahl wächst mit dem Quadrat der **jet velocity**.
- **Ram jet** braucht Fahrt, **pulse jet** arbeitet stoßweise, **rocket** führt Sauerstoff mit. Nur die Gasturbine erzeugt auch im Stand Schub.
- Whittle: Patent 1930, Prüfstandlauf 1937. Von Ohain: erster Flug mit der He 178 im August 1939.

### Arbeitsprozess
- **Brayton cycle / constant pressure cycle**: stetig, in getrennten Bauteilen. Der Ottomotor arbeitet dagegen mit **constant volume** und unterbrochen.
- Verdichtung: p und T steigen, V sinkt. Verbrennung: T und V steigen, p bleibt nahezu konstant. Expansion: p und T fallen, V und c steigen.
- **Divergent duct**: bei Unterschall Geschwindigkeit ↓ und Druck ↑ (**diffuser**). **Convergent duct**: Geschwindigkeit ↑ und Druck ↓ (**nozzle**). Bei Überschall umgekehrt, deshalb die **convergent-divergent nozzle**.
- **Engine stations**:
  - 0 freie Luft, 1 Einlauf, 2 Verdichtereintritt.
  - **3 Verdichteraustritt: höchster Druck.**
  - **4 Brennkammeraustritt/Turbineneintritt: höchste Temperatur.**
  - 5 hinter der Turbine, 7 Strahlrohr, 8 **nozzle throat**.
  - Daraus kommen die Sensornamen: **P2/T2, P3, PT7 → EPR = PT7/PT2**.

### Baugruppen
- **Centrifugal compressor**: **impeller** und **diffuser**, Druckanstieg je etwa zur Hälfte. Robust und kurz, aber große Stirnfläche. Typisch für APU, Hubschrauber und kleine Turboprops.
- **Axial compressor**: Stufen aus **rotor blades** und **stator vanes**, je Stufe nur ca. 1,1–1,3:1. Gesamtdruckverhältnis heute 40:1 und mehr. Der **annulus** wird nach hinten enger, die Schaufeln sind verwunden.
- **IGV, variable stator vanes (VSV)** und **bleed valves** verhindern **stall/surge**. Ihre Stellungsgeber (**LVDT**) liest der FADEC.
- **Spools**:
  - Zweiwellentriebwerk: **N1** (LP), **N2** (HP).
  - Dreiwellentriebwerk (RB211, Trent): N1, N2, **N3**.
- **Surge**: Strömungsabriss im ganzen Verdichter. Anzeichen sind Knall, Flammen, steigende EGT und fallende Drehzahl. Ursachen: gestörte Anströmung, zu schnelle Hebelbewegung, Schaden, VSV-/Bleed-Fehler.
- **Combustion chamber**:
  - Luftaufteilung: ca. **20 % primary**, **20 % secondary**, **60 % dilution/cooling**.
  - Die Flamme hat ca. 2000 °C. Lokal ca. 15:1, über die ganze Kammer 45:1 bis 130:1.
  - Bauarten: **multiple/can** (mit **interconnectors**), **tubo-annular/can-annular**, **annular** (heute Standard) und **reverse flow annular** (PT6).
- **Turbine**:
  - **NGV** und Laufschaufeln arbeiten ca. 50 % **impulse** / 50 % **reaction**.
  - Hauptschaden ist **creep**, deshalb ist die EGT-Grenze so wichtig.
  - Werkstoff: Nickel-Superlegierung, **single crystal**, mit Filmkühlung und **thermal barrier coating**.
  - Befestigung mit **fir tree root**: Im Stand sitzt die Schaufel lose (normal), im Betrieb setzt die Fliehkraft sie fest. Dazu das **Tip shroud**.
- **Exhaust**:
  - Die EGT liegt ca. 500–850 °C.
  - Bei einer **choked nozzle** kommt zusätzlich **pressure thrust** dazu.
  - Hohe **BPR**-Triebwerke haben getrennte Düsen, manche Triebwerke einen **mixer**.

### Triebwerksarten
- **Turbojet**: Die ganze Luft geht durch den Kern. Laut und durstig, sinnvoll nur im hohen Überschall (Olympus 593, Concorde).
- **Turbofan**:
  - **Bypass ratio** = Bypass-Massenstrom / Kern-Massenstrom.
  - Einteilung: Low < 2, medium 2–4, high ab ca. 5. Heute sind **9–12:1** üblich (LEAP, Trent).
  - Der Fan liefert ≥ 80 % des Schubs.
  - **Geared turbofan**: PW1000G, früher ALF502. **RB211/Trent sind NICHT geared**, sondern Dreiwellentriebwerke.
- **Turboprop**:
  - Bauarten: **fixed shaft** (Dart, TPE331) oder **free power turbine** (PT6, PW100). Bei der freien Turbine werden zwei Drehzahlen angezeigt: **NG/NH** und **NP**.
  - Etwa 10 % des Schubs kommen aus dem Abgas.
  - Sinnvoll bis ca. 700 km/h.
- **Turboshaft**: meist **free power turbine**. Konstant sind die Drehzahl von **power turbine**/Rotor, nicht die des Gaserzeugers.

### APU
- **Zweck**: Bodenstrom und Druckluft für ECS und **engine start**, Unabhängigkeit vom Bodengerät. Teils auch im Flug nutzbar (ETOPS).
- **Aufbau**:
  - **Power section** (Radialverdichter, Brennkammer, Turbine).
  - **Load compressor**.
  - **Accessory gearbox** mit Generator und Pumpen.
  - **Die Turbine treibt alles an**, nicht der Load Compressor.
- **Constant speed**, ca. 100 %. Geregelt durch **ECB** (Boeing) bzw. **ECU** (Airbus).
- **Startsequenz**:
  1. MASTER SW, dann START.
  2. Selbsttest, **inlet door** öffnet.
  3. Starter.
  4. Bei ca. 10 % Zündung und Kraftstoff, Light-up über EGT erkannt.
  5. Bei ca. 50–60 % Starter-Cut-out, bei ca. 95 % Zündung aus.
- **Protective shutdown**:
  - Sofort, **ohne Cool-down**, bei: Overspeed, Underspeed, Overtemp, Low Oil Pressure, High Oil Temp, Signalverlust, **fire (on ground)**, Inlet Door nicht offen, Failed Start.
  - Der Grund wird gespeichert und über CMS/CFDS ausgelesen.
- **Normal Stop**: Bleed schließt, dann 1–2 min **cool-down**.
- **Emergency Shutdown**: **fire handle/pushbutton**, externer **APU shut-off switch** (Bugfahrwerk/Ext.-Power-Panel), am Boden teils automatisch mit Löschung.

### Kolbenmotor
- **Four stroke (Otto)**: intake, compression, power, exhaust. Zwei Kurbelwellenumdrehungen ergeben einen Arbeitstakt.
- **Valve timing**:
  - Das Einlassventil öffnet vor OT und schließt deutlich nach UT. Dazu kommt die **valve overlap**.
  - Zündung ca. 20–30° vor OT.
- **Compression ratio** = V(UT)/V(OT), typisch 7–9:1.
- **Detonation** ist das unkontrollierte Verbrennen nach der Zündung. **Pre-ignition** ist die Zündung vor dem Funken durch einen Hot Spot.
- Boxermotor, luftgekühlt, **dual magneto ignition**, zwei Kerzen pro Zylinder.
- **Manifold pressure**: absolut, in inHg. Bei stehendem Motor zeigt er den Umgebungsdruck, mit Turbolader kann er über dem Umgebungsdruck liegen.
- Weitere Bauarten: Zweitakt (UL), **Wankel** (Epitrochoide, nicht elliptisch) und Diesel mit Jet-A und **FADEC/single lever**.
- Leistung sinkt mit Höhe, Temperatur und **Feuchte**, weil feuchte Luft weniger dicht ist.

### Elektrische und hybride Antriebe
- Kette: **battery/fuel cell → inverter → permanent magnet synchronous motor**. Der Motor hat einen Wirkungsgrad von ≥ 95 %.
  - Beispiel: Siemens 260 kW bei 2500 rpm im direkten Propellerantrieb (Extra 330LE).
- Energiedichte: Li-Ion ca. 250 Wh/kg (Zelle), Kerosin ca. 12 000 Wh/kg. Deshalb heute nur kleine Flugzeuge (Pipistrel Velis Electro) und eVTOL.
- Hybridarten:
  - **Series hybrid**: Der Verbrennungsmotor treibt nur den Generator, der Vortrieb ist rein elektrisch.
  - **Parallel hybrid**: Verbrennungsmotor und E-Motor wirken auf dieselbe Welle.
  - **Turboelectric**: ohne Batterie.
- **DEP** (distributed electric propulsion), **BLI** (boundary layer ingestion).
- **More electric aircraft** (B787): ohne Bleed, mit elektrischem ECS, elektrischem Wing Anti-Ice und **starter-generators**. **More electric engine**: elektrische Aktuatoren.
- B2-Praxis: Hochvolt bis ca. 800 V DC, Freischalten, Isolationsüberwachung, **thermal runaway**.

### Engine Control und Fuel Metering
1. **Hydromechanical FCU**: Kurvenscheiben, Fliehgewichte, Bälge, **trimming** nötig.
2. **Supervisory control** (EEC/ECA): trimmt bzw. begrenzt die HMU. Die **HMU bleibt Backup** (RB211 an B747/757).
3. **FADEC**:
   - **Full authority**, **kein mechanischer Backup**. Die **FMU/HMU ist nur Stellglied**.
   - Zwei Kanäle **A und B**: einer **active**, einer **standby**, mit **cross channel data link (CCDL)**. Die Kanäle wechseln bei jedem Start.
   - Stromversorgung:
     - Beim Start kommt der Strom aus dem 28-V-DC-Bordnetz.
     - Danach übernimmt die eigene **PMA (permanent magnet alternator)** am Gearbox, typisch ab ca. 10–15 % N2. Dadurch ist der FADEC vom Bordnetz unabhängig.
   - Eingänge:
     - Vom Triebwerk: N1, N2, T2, T25, T3, EGT, P0, PS3, PT2 sowie die Stellungen von FMV und VSV.
     - Vom Flugzeug: **TLA**, Air Data, Discretes (WOW, Bleed, Anti-ice).
   - Funktionen:
     - Thrust Control über **N1** (GE/CFM) oder **EPR** (RR, teils PW).
     - **Ratings**: TO/GA, MCT, CLB, CRZ.
     - **Accel/decel schedules**, Over-speed- und Over-temp-Protection.
     - Steuerung von VSV/VBV, **ACC (active clearance control)**, Start-Sequenz und Reverser.
   - Kraftstoffzumessung:
     - Der **Fuel metering valve** wird per **torque motor** verstellt, Rückmeldung über **resolver/LVDT**.
     - Ein **Separater Δp-Regler (bypass valve)** hält den Druckabfall konstant.
     - Dazu ein **HP shut-off valve** (latching).
   - Vorteile: BITE, Fehlerspeicher (CMC), kein Trimmen. Häufigste Fehler: Kabelbaum, Stecker, Sensordrift.
- FADEC gibt es auch an Kolbenmotoren. Er ersetzt Magnetos, Mixture- und teils Prop-Hebel.

### Fehler im Quellskript (14.1)
1. „Gasturbine hat bessere Kraftstoffeffizienz als Kolbenmotor“: falsch. Die Vorteile der Gasturbine sind Leistungsgewicht, Laufruhe, Zuverlässigkeit und Hochgeschwindigkeit.
2. Brennkammer „20 % primär … restliche 60 %“: 20 % fehlen. Richtig ist 20/20/60.
3. „High bypass bis 5:1“: veraltet, heute 9–12:1.
4. RB211 und Trent als Geared Fans genannt: falsch, das sind Dreiwellentriebwerke. Geared sind ALF502 und PW1000G.
5. „Load Compressor treibt Accessory Gearbox“: falsch, die Power-Section-Turbine treibt alles.
6. „15 tons (30,000 psi)“: Gemeint sind 30 000 **pounds** Kraft. Der Spitzendruck im Zylinder liegt bei einigen hundert bis ca. 1000 psi.
7. FADEC-Kanäle „X und B“: richtig ist A und B.
8. FADEC „stellt eine HMU nach“: Das ist irreführend, denn bei FADEC ist die HMU reines Stellglied. Auch den konstanten Δp macht nicht der Metering Valve mit seinen Torque Motors, sondern das Bypass/Δp-Ventil.
9. Compressor Outlet Casing aus Aluminium: falsch. Am HPC-Austritt herrschen über 500 °C, deshalb Stahl oder Nickellegierung.
10. SOFC „geringerer Wirkungsgrad“: falsch, der Wirkungsgrad ist hoch. Die Nachteile sind hohe Temperatur und langsamer Start. Die Wirkungsgradzahlen im Buch sind zudem durcheinander.
11. Wankel „elliptisches Gehäuse, drei der vier Takte pro Umdrehung“: unpräzise. Das Gehäuse ist eine Epitrochoide. Pro Läuferumdrehung laufen an jeder der drei Flanken alle vier Takte ab, also drei vollständige Arbeitsspiele.

### Prüfungsfallen 14.1
- Höchster Druck an Station 3, höchste Temperatur an Station 4.
- BPR ist Bypass durch Kern, nicht umgekehrt.
- Bei der Free Turbine ist der Propeller mechanisch vom Gaserzeuger getrennt.
- APU-Protective-Shutdown erfolgt **ohne** Cool-down.
- FADEC hat keinen Backup, deshalb zwei Kanäle und eigene PMA.

### Diskussionsfragen
- Warum spart ein High-Bypass-Fan Kraftstoff, obwohl der Strahl langsamer ist?
- Welche FADEC-Eingänge sind doppelt vorhanden, und warum?
- Welche neuen Sicherheitsregeln bringt ein 800-V-Batterieantrieb für die Line Maintenance?

---

## 14.2 Electric/Electronic Engine Indication Systems (Level 2)

**Syllabus:** operation of: **exhaust gas temperature / interstage turbine temperature**; **engine speed**; **engine thrust indication: engine pressure ratio, engine turbine discharge pressure or jet pipe pressure systems**; **oil pressure and temperature**; **fuel pressure, temperature and flow**; **manifold pressure**; **engine torque**; **propeller speed**.

### Allgemein
- Anzeige über **EICAS** (Boeing) bzw. **ECAM** (Airbus). Sensoren gehen an FADEC/EIU, von dort per ARINC 429 an die Display-Rechner.
- Farben: grün/weiß = normal, amber = caution, rot = limit exceeded. Exceedances werden gespeichert.
- **Primary**: N1 bzw. EPR, EGT, N2, FF. **Secondary**: Oil P/T/Q, Vibration.

### EGT / ITT / TGT / TOT / TIT
- Gemessen wird hinter der Turbine (EGT) oder zwischen HPT und LPT (**ITT/TGT**). Daraus wird auf die TIT geschlossen.
- **Thermocouple**:
  - **Seebeck effect**: Die Spannung hängt von der **Temperaturdifferenz** zwischen **hot junction** und **cold (reference) junction** ab. Das Thermoelement braucht **keine Stromversorgung**.
  - **Chromel (+, NiCr) / Alumel (−, NiAl)** = Type K. Etwa 4 mV pro 100 °C, ca. 25 mV bei 600 °C Differenz, bis ca. 1100 °C dauerhaft.
  - **Iron/constantan** = Type J, für niedrigere Temperaturen wie CHT.
  - **Pt/PtRh**: ca. 1 mV pro 100 °C.
- **Peltier**: Strom durch die Lötstelle erzeugt Wärme oder Kälte. **Thomson**: dasselbe in einem einzelnen Leiter mit Temperaturgefälle.
- **Cold junction compensation**:
  - Beispiel aus dem Buch: Steigt die Cold Junction um 20 °C, zeigt die Anzeige ohne Kompensation 20 °C zu wenig.
  - Ausführung: Bimetall im Instrument oder elektronische **CJ reference circuit**.
  - Die Cold Junction sitzt dort, wo das Thermomaterial endet: Indicator, Signal Conditioner oder FADEC.
  - Bis dorthin braucht man **compensating/extension leads** aus Chromel/Alumel. **Nie mit Kupfer flicken.**
- **Harness**:
  - 6–18 Probes, **in parallel**. Das ergibt den Mittelwert und Redundanz.
  - Fällt ein Probe aus, ändert sich die Anzeige in Richtung des fehlenden Werts, also nicht zwingend nach unten.
  - Der Kreiswiderstand ist Teil der Kalibrierung: Leitungslänge bzw. **trim/ballast resistor**, z. B. 8 Ω.
  - Tests: Widerstand, Isolation und **thermocouple test set** (Heater Probes).
  - Fehlerbilder:
    - Unterbrechung: Die Anzeige bleibt auf Umgebungstemperatur stehen oder fällt ab.
    - Masseschluss: unruhige Anzeige.
    - Schluss Chromel–Alumel: Es entsteht eine neue Hot Junction, die Anzeige ist meist zu niedrig.
- **Indicator**:
  - Moving-Coil-Millivoltmeter mit Thermistor bzw. Swamp-Resistor gegen die Spulendrift.
  - **Servo indicator** mit CJ-Kompensation, Digital Counter, Overtemp Light (Comparator), **max pointer** und Warning Flag.
- Daten gehen an **FDR** und Engine Trend Monitoring (das Buch schreibt fälschlich „Aircraft Data Recorder“).
- **Optical/radiation pyrometer**: misst die Blattstrahlung mit Fotodiode. Durch ein Fenster mit **purge air** vom Verdichter.

### Engine Speed
- **N1, N2 (N3)** in %. Bei Free Turbine **NG** und **NP**. 100 % ist eine Bezugsdrehzahl und nicht unbedingt das Maximum. Beim Kolbenmotor wird in rpm angezeigt.
- **Tacho generator**:
  - Dreiphasig mit PM-Rotor. Die **Frequenz ∝ Drehzahl**, deshalb leitungsunabhängig.
  - Im Indicator sitzt ein **synchronous motor**, der einen **drag cup** (Wirbelstrom) gegen eine **hairspring** treibt.
  - Der „squirrel cage“ gehört zum Indicator-Motor, nicht zum Generator.
- **Variable reluctance speed sensor (magnetic pick-up)**:
  - Aufbau: Magnet, Polstück, Spule, dazu **phonic wheel** oder Fan-Blattspitzen (Frequenz geteilt durch Blattzahl).
  - **Keine Versorgung** nötig. Die Amplitude steigt mit der Drehzahl, daher ist das Signal bei Startbeginn schwach.
  - Ein Sonderzahn liefert das **1/rev**-Signal für **fan trim balance**.
  - Mehrere Spulen je Sensor, für FADEC A/B und das Vibration Monitoring.
  - Der **air gap** ist kritisch. Späne am Magnet erzeugen falsche Pulse.
  - Alternative ist der **Hall effect sensor**: Er braucht Versorgung, liefert aber eine konstante Amplitude.

### Thrust Indication
- **N1**: GE und CFM.
- **EPR = PT7/PT2**: RR und teils PW.
  - Messung: Pitot-Sonde im Einlauf (PT2), mehrere Sonden am Turbinenaustritt mit Manifold (PT7).
  - Werte: Leerlauf ca. 1,02, Start ca. 1,5–1,7 (Buch: 1,6).
  - **Integrated EPR**: Fan- und Kerndruck gewichtet kombiniert.
  - Fehlerbilder:
    - **Leck/Verstopfung PT2 → EPR zu hoch.**
    - **Leck PT7 → EPR zu niedrig → Gefahr des Overboost.**
    - PT2-Vereisung war Unfallursache.
  - **EPR transmitter** (alt): Bälge und Aneroid, LVDT, Servo und Potentiometer/Synchro. Heute sind die Drucksensoren (Vibrating Cylinder, piezoresistiv) im FADEC/EIU.
- **Ergänzung (fehlt im Buch): Turbine discharge pressure / jet pipe pressure**. Angezeigt wird nur PT7, absolut oder gegenüber Umgebung. Die Crew vergleicht mit einem Chart. Das ist ein altes Verfahren für Turbojets.

### Oil
- **Pressure**:
  - Gemessen nach Pumpe und Filter, oft als **differential** (minus Sumpfdruck).
  - Transmitter-Bauarten:
    - Bourdon Tube oder Capsule mit Potentiometer bzw. Synchro.
    - **Inductor-type transmitter**: Balg, zwei Anker, zwei Spulen, angezeigt per **AC ratiometer**. Damit ist die Anzeige spannungsunabhängig.
    - **Strain gauge/piezoresistive** mit Wheatstone-Brücke.
- **Low oil pressure switch**:
  - Unabhängig vom Transmitter.
  - **Unter dem Schaltdruck schließen die Kontakte und die Lampe leuchtet.** Deshalb leuchtet sie bei stehendem Triebwerk.
  - Bleibt sie bei stehendem Triebwerk dunkel, ist der Schalter oder die Leitung defekt.
  - Buchbeispiel: Limit 15 psi, Caution 15–25 psi.
- **Filter Δp switch** (warnt vor Bypass), **magnetic chip detector**.
- **Temperature**:
  - **Resistance bulb** (Ni/Pt, PTC) mit **ratiometer** (Kreuzspulinstrument), versorgungsspannungsunabhängig.
  - **Open bulb → Vollausschlag** nach oben. **Shorted bulb** → Minimum.
  - Ohne Strom steht der Ratiometer-Zeiger undefiniert, weil es keine Rückstellfeder gibt.
  - Messort je nach Triebwerk Scavenge- oder Pressure-Seite (das Buch ist widersprüchlich).
- **Quantity**: kapazitive Sonde oder Float mit Reed-Kontakten.

### Fuel
- **Pressure**: oft nur **low pressure switches** hinter jeder **boost pump**.
  - Buchbeispiel: an bei 5 psi, aus bei 7 psi. Die **Hysterese** verhindert Flackern.
  - Am Triebwerk: LP- bzw. Filter-Δp-Switch, Gefahr der Kavitation.
- **Temperature**:
  - Gründe: **Wax/freezing**, Jet A-1 gefriert bei −47 °C. Außerdem dient der Kraftstoff als Kühlmittel im FCOC.
  - Messung mit Resistance Bulb im Tank (Außenflügel, in einer Tauchhülse) und Ratiometer.
- **Flow**: **mass flow** (kg/h, lb/h), weil die Energie an die Masse gebunden ist und die Dichte mit T variiert.
  - **Motor-driven impeller/turbine**: Der Motor dreht das Impeller konstant. Der Drall lenkt die Turbine gegen eine Feder aus, der Winkel ist ∝ Massenstrom.
  - **Motorless (rotor torque) flowmeter**: Rotor und Drum mit Feder. Die **Zeitdifferenz** der Pulse ist ∝ Massenstrom. Typisch für moderne Fans.
  - **Vane type** und **helical vane/turbine**: volumetrisch, brauchen eine Dichtekorrektur.
  - **Fuel used** = Integral über die Zeit, mit Reset.

### Manifold Pressure (Ergänzung, fehlt im Buch als Indikation)
- Absolutdruck im Ansaugrohr hinter der Drossel bzw. dem Turbo, in **inHg**.
- Anzeige über **Aneroid** (evakuierte Dose), also absolut. **Bei stehendem Motor wird der Umgebungsdruck angezeigt** (ca. 30 inHg auf MSL), nicht null.
- Elektrisch: Transducer (Strain Gauge) und Engine Monitor.
- Fehlerbilder: Leck → im Leerlauf zu hoch. Verstopfung → Anzeige eingefroren. Ein **restrictor** dämpft die Pulsation.

### Torque
- **Power = torque × speed**. Bei konstantem NP gilt Torque = Leistung, deshalb ist Torque der Hauptparameter bei Turboprop und Hubschrauber.
- **Hydromechanical**: Der **Ring gear** ist mit **helical splines** gehalten. Der Kolben baut Öldruck auf, der Öldruck ist ∝ Torque, ein Transmitter misst ihn. Ältere Indikation per **Desynn** oder **Synchro (CX/CT)**.
- **Phase-shift torquemeter**: zwei **toothed wheels**, eines auf der Welle, eines auf dem unbelasteten **reference tube** („idler tube“).
  - Die Verdrehung ergibt eine Zeitdifferenz der Pulse, diese ist ∝ Torque.
  - Eine Temperaturkompensation gleicht die Steifigkeitsänderung aus.
- Selten: Strain Gauges mit Slip Rings.

### Propeller Speed
- **NP** über Tacho-Generator oder Mag. Pick-up. Bei Free Turbine ist die Anzeige unverzichtbar.
- **Synchrophaser**:
  - Left = **master**, right = **slave**.
  - Pick-ups liefern Blattpulse, ein **torque motor** am Governor bzw. an der PCU des Slave trimmt.
  - Buchbeispiel: 70–103 % NP, Phase ±5°.
- **ANVS** (Dash 8 Q400): aktive Geräusch- und Vibrationsunterdrückung.

### Fehler im Quellskript (14.2)
1. Peltier „reversible EMF changes due to temperature differences“: falsch. Peltier ist Wärme bzw. Kälte durch Strom an der Lötstelle.
2. „Fällt ein Thermoelement aus, sinkt die Anzeige“: nur, wenn der Probe heiß war. Allgemein gilt: Die Anzeige ändert sich in Richtung des fehlenden Werts.
3. Optisches Pyrometer per Glühfaden-Vergleich: Das ist Laborgerät. Am Triebwerk wird ein **radiation pyrometer** mit Detektor und Purge Air eingesetzt.
4. „Squirrel cage permanent magnet rotor“ als Generator: Generator und Indicator-Motor sind vermischt.
5. „Aircraft Data Recorder“: gemeint ist der **FDR** bzw. QAR.
6. **Blade positions vertauscht**: Das Buch nennt **coarse** für Take-off/Climb und **flight fine** für Cruise. **Richtig: fine pitch für Take-off/Climb, coarse für Cruise** (derselbe Fehler wie im M17-Quellskript). Außerdem ist „Alpha“ der governed Flight Range, nicht dasselbe wie Constant Speed. Beta ist die Ground Range.
7. **Manifold pressure** und **turbine discharge/jet pipe pressure** fehlen. Sie sind hier ergänzt.
8. Messort der Öltemperatur widersprüchlich: Das Buch sagt „wo Öl gleich verwendet wird“, im Beispiel sitzt der Fühler aber am Scavenge Filter.
9. Brushes „cleaned without solvents“ und zwei Sätze später „with appropriate solvents“: widersprüchlich, das AMM gilt.

### Prüfungsfallen 14.2
- Ein Thermocouple braucht keine Versorgung, aber eine CJ-Kompensation. Leitungen aus Chromel/Alumel, nie Kupfer.
- Der Tacho überträgt über die **Frequenz**.
- EPR: PT2-Leck → zu hoch, PT7-Leck → zu niedrig, mit Overboost-Gefahr.
- Ratiometer: Open Bulb → Vollausschlag.
- Manifold Pressure bei stehendem Motor = Umgebungsdruck.
- Low-Oil-Pressure-Lampe bei stehendem Triebwerk an = korrekt.

### Diskussionsfragen
- Ein Pilot meldet EGT 30 °C niedriger als am Schwestertriebwerk bei gleichem N1. Wie gehst du vor?
- Warum ist ein Massendurchflussmesser für den Triebwerksbetrieb sinnvoller als ein Volumenmesser?
- Wie unterscheidet sich ein Sensorfehler von einem echten Triebwerksproblem im Trend?

---

## 14.3 Starting and Ignition Systems (Level 2)

**Syllabus:** operation of **engine start systems and components**; **ignition systems and components**; **maintenance safety requirements**.

### Piston Starting
- **Direct cranking electric starter**: **series wound DC motor**, hohes Anfahrmoment, Eingriff über Ritzel bzw. Bendix-Trieb.
- Stromkreis:
  1. **Master switch** schaltet das **battery solenoid**, damit liegt die Batterie am Bus.
  2. Schlüssel auf START, dann zieht das **starter solenoid** an. Durch den Anlasser fließen 100–300 A und mehr.
  3. **Overrunning/sprag clutch**.
  4. Eine **Starter engaged light** warnt, wenn das Relais klebt.
- **Duty cycle**: z. B. 30 s an, 2 min Pause.
- Sicherheit: „Clear prop“, Bremsen, Bremsklötze, Steinschlag vermeiden. GPU mit **reverse polarity protection**.

### Piston Ignition: Magneto
- Ein eigener Generator, unabhängig vom Bordnetz. **Dual ignition**: zwei Magnetos, zwei Kerzen pro Zylinder. Der Drop bei Einzelbetrieb ist normal.
- **Magnetic circuit**:
  - Bauteile: rotierender Permanentmagnet, **pole shoes**, Weicheisenkern.
  - **Full register**: maximaler Fluss. **Neutral position**: Fluss 0.
  - Bei einem 4-Pol-Magneten kommt alle 90° eine Flussumkehr.
- **Primary circuit**:
  - Bauteile: Spule mit wenigen hundert Windungen, **breaker points** (Nocken), **condenser** parallel.
  - Bei geschlossenen Kontakten hält der Primärstrom den Fluss fest, dadurch entsteht **magnetic stress**.
  - Die Kontakte öffnen bei **E-gap** (einige Grad nach Neutral). Dann folgt ein sehr schneller Flusswechsel und Hochspannung.
- **Condenser**: verhindert Abbrand an den Kontakten und beschleunigt den Feldzusammenbruch, damit steigt die Spannung. Ist er defekt, sind die Kontakte verbrannt und der Funke schwach.
- **Secondary**: ca. **13 000 Windungen**, bis ca. **20 000 V**.
  - **Distributor** mit halber Kurbelwellendrehzahl (Viertakt).
  - Die Terminals sind nach der **firing order** nummeriert. Bei 9-Zyl. Sternmotor 1-3-5-7-9-2-4-6-8 geht Terminal 2 an Zylinder 3.
- **Timing**:
  - **Internal timing** (E-gap) und **magneto-to-engine timing** (z. B. 20–25° vor OT).
  - **Retarded**: weniger Leistung, EGT/CHT steigen. **Advanced**: CHT steigt, Detonationsgefahr.
- **Ignition switch / P-lead**:
  - **OFF = P-lead an Masse.** Ein gebrochener P-Lead ergibt einen **hot (live) magneto**, und der Propeller kann anspringen. **Jeden Propeller als live behandeln!**
  - Schalterstellungen: OFF, R, L, BOTH, START. Bei START ist nur der linke Magneto aktiv (der mit Starthilfe), der rechte ist geerdet.
- **Impulse coupling**:
  - Meist am linken Magneto. Flyweights halten den Magnet fest und spannen dabei eine Feder.
  - Die Freigabe nahe OT ergibt einen kräftigen, **retarded** Funken. Man hört es klicken.
- **Induction vibrator (shower of sparks)**: pulsierender DC auf die Primärspule, dazu **retard points**.
- **Low-tension system**: Niederspannung über einen **brush distributor**, eine Transformerspule an jeder Kerze. Das verhindert **flashover** in der Höhe.
- **Harness**: geschirmt gegen Funkstörungen, Schirm beidseitig an Masse.
- **Spark plugs**: Typische Fehler sind lead, carbon und oil fouling. Die Kerzen werden rotiert (oben/unten).
- **Run-up checks**:
  - **Live mag / „dead cut“ check** bei niedriger Drehzahl: beweist, dass jeder Magneto ausschaltbar ist.
  - **Mag drop check** bei 1700–2000 rpm: typisch max. ca. 150–175 rpm Drop, max. 50 rpm Differenz.
  - **Kein Drop ist verdächtig** und deutet auf einen gebrochenen P-Lead.
- Elektronische Zündung oder FADEC beim Kolbenmotor brauchen eine sichere Versorgung (Backup-Batterie).

### Gas Turbine Starting
- Ablauf:
  1. Der Starter bringt das Triebwerk auf Drehzahl, dann kommen Fuel und Ignition dazu.
  2. **Light-up**.
  3. **Self-sustaining speed**.
  4. Der Starter hilft weiter bis zum **cut-out** (ca. 50 % N2), dann läuft das Triebwerk allein bis Idle.
- Drei Voraussetzungen: **rotation (air), fuel, ignition**. Der Start muss schnell gehen, weil die EGT-Spitze bei niedriger Drehzahl entsteht.
- **Hot start**: EGT-Limit überschritten. Ursachen: zu viel Kraftstoff, zu wenig Luft, Rückenwind. Abhilfe: Abbruch, Fuel off, **dry motoring**.
- **Hung start**: Light-up erfolgt, aber das Triebwerk beschleunigt nicht, meist bei steigender EGT. Ursachen: zu wenig Starter-Torque (niedriger APU-Druck), zu früher Cut-out, FCU-Fehler.
- **Wet start / no light-up**: Kraftstoff ist da, aber keine Zündung. Vor dem nächsten Versuch per Motoring ausblasen, sonst drohen Hot Start oder **torching**.
- **FADEC auto start**: erkennt Hot Start, Hung Start und No Light-up und bricht am Boden selbst ab.
- **Starter-Typen**:
  - **Electric starter**: 28 V DC, Series Wound, für kleine Triebwerke. Zur Strombegrenzung dient ein **starting resistor**, der später überbrückt wird. Manche Systeme schalten die Batterien von parallel auf Serie.
  - **Starter-generator**: **series field** zum Starten, **shunt field** zum Generieren, mit GCU. Nur für kleinere Triebwerke (Kommutator). Die B787 hat **VFSG** (AC Starter-Generator).
  - **Air turbine starter (ATS)**: Druckluft mit 30–50 psi von APU, GPU oder **cross-bleed**.
    - **Start valve (PRSOV)** mit Solenoid und Position Switch (Anzeige „valve open“).
    - Aufbau: Turbine, Reduction Gear, **sprag/pawl clutch**.
    - Am Cut-out schließt das Ventil. Ein **Valve stuck open** führt zum Starter-Overspeed, deshalb gibt es eine Warnung.
    - Eigener Ölsumpf mit Chip Detector.
  - Weitere Starter: **gas turbine starter** (militärisch), **air impingement** (selten), **cartridge** (militärisch).
  - **Windmill relight** im Flug. Bei niedriger Fahrt ist ein **starter-assisted relight** nötig.

### Gas Turbine Ignition
- **High energy ignition unit (HEIU, exciter)**: Kondensatorentladung mit ca. **12 J** für Start und Relight, **2–4 J** für **continuous ignition** (schont die Kerzen).
  - Funkenrate: 1 Funke pro 1–2 s (älter) bis mehrere pro Sekunde.
  - **Zwei unabhängige Systeme** (Unit, HT Lead und Igniter).
- **DC unit**: **trembler** und Induktionsspule, Gleichrichter, Kondensator (ca. 2 kV), **sealed discharge gap**, **choke** (verlängert den Funken).
- **AC unit**: 115 V/400 Hz oder PMA-Wicklung, mit Transformator. Kein Trembler, deshalb zuverlässiger. Moderne Units sind solid state.
- **Discharge resistor** entlädt den Kondensator in ca. 1 min. Der **safety resistor** schützt, wenn kein Plug angeschlossen ist.
- **Igniter plug**: **surface discharge** mit Halbleiterpille. Es gibt keinen Luftspalt, daher zündet er auch bei niedrigem Druck. Alternative ist die **constrained air gap** (höhere Spannung). Verschleiß an der Spitze, Kohleablagerungen schließen kurz.
- **Ignition control**:
  - AUTO: an beim Start, aus bei festgelegter Drehzahl.
  - **Continuous ignition**: Take-off, Landing, starker Regen, Icing, Turbulenz, Engine Anti-ice.
  - **Auto relight** bei **flame-out**.
  - Die Systeme A und B werden abwechselnd genutzt.
- LP-Shaft-Rotation-Light (alt) vor dem Öffnen des HP Cock. Heute prüft der FADEC die N1-Rotation.

### Maintenance Safety
- **HEIU ist tödlich** (12 J bei ca. 2 kV):
  1. Ignition aus, CBs ziehen und kennzeichnen.
  2. **Input lead zuerst abklemmen**.
  3. **Wartezeit lt. AMM** (mindestens 1 min, oft bis 5 min).
  4. HT Lead abziehen und **den Innenleiter erden**.
  5. Nie mit ausgebauter, frei gehaltener Kerze zünden. Nie in Kraftstoffdampf zünden.
  6. Manche alten Igniter sind radioaktiv: richtig entsorgen.
- **Magneto**: Propeller immer als live behandeln. Schalter OFF, Schlüssel abziehen, nicht in den Propellerkreis treten, Magneto ggf. am Magneto erden.
- **Starter**: Duty Cycle einhalten. Den ATS nicht oberhalb der max. Engagement Speed einkuppeln. Nicht an Starter oder Ventil arbeiten, solange die Leitung unter Druck steht.
- **Ground run**:
  - Gründe: Triebwerkswechsel, Komponententausch, Fehlerbestätigung, Einstellungsnachweis, Systemcheck.
  - Daten: **Pressure altitude** (Altimeter auf 1013 hPa) und **shade air temperature** (heute elektronisch statt mit Quecksilberthermometer).
  - Vorbereitung: nur autorisiertes Personal. Flugzeug gegen den Wind, auf zugelassenem Platz, mit Bremsen und Chocks. Feuerwache und Beobachter mit Interphone.
  - **Danger zones**: **intake suction**, **exhaust** (bei TO-Power mehrere hundert Meter), **thrust reverser** (Strahl nach vorn bzw. zur Seite), **noise** (Gehörschutz). Die Zonengröße steht im AMM.
  - **FOD**: lose Teile entfernen.
  - **Fire on start**: Fuel off und motoren. Brennt es weiter, Löschanlage auslösen.

### Fehler im Quellskript (14.3)
1. **Hung start durch geschlossenes HP Shut-off Valve**: falsch. Ohne Kraftstoff gibt es kein Light-up, also einen No Start. Ein Hung Start hat Light-up, aber keine Beschleunigung.
2. **„12–13 Joules (about 16 Horse Power)“**: Einheitenfehler, Energie ≠ Leistung.
3. „DC Ignition Units bevorzugt“: Beide Typen kommen vor. Moderne Airliner haben meist AC Units (Bordnetz oder PMA).
4. „Dead cut check: RPM-Abfall zeigt, dass die Magnetos ein- und ausschalten“: unklar. Zweck ist der Nachweis, dass jeder Magneto beim Ausschalten **geerdet** ist (P-Lead intakt).
5. Distributor-Reihenfolge missverständlich: Terminal 2 geht an den zweiten Zylinder der Zündfolge, nicht an Zylinder 2.
6. Ground Start im Propellerstrahl eines anderen Flugzeugs: kein zugelassenes Verfahren.
7. „HEID“: richtig ist **HEIU** bzw. Exciter.
8. Sicherheit am HEIU nur knapp behandelt: Wartezeit und Erden des HT Leads sind hier ergänzt.
9. FADEC-Igniter: Das Buch nennt 4–7 Funken pro Sekunde (FADEC-Beispiel) und an anderer Stelle 1 Funken pro Sekunde. Beides kommt vor, die Werte sind typabhängig.

### Prüfungsfallen 14.3
- OFF = P-Lead geerdet. Gebrochener P-Lead = live Prop.
- Der Condenser parallel zu den Points erhöht die Sekundärspannung.
- E-Gap liegt einige Grad **nach** Neutral.
- Impulse Coupling: retarded und stark, meist am linken Magneto.
- Hot, Hung und Wet Start sauber unterscheiden.
- Der Starter hilft **über** die Self-sustaining Speed hinaus bis zum Cut-out.
- Igniter: Surface Discharge, Energie in **Joule**.
- HEIU: abklemmen, warten, erden.

### Diskussionsfragen
- Bei der Mag-Drop-Prüfung gibt es auf L keinen Drop. Was prüfst du?
- Ein ATS-Valve-Open-Hinweis bleibt nach dem Start an. Welche Folgen drohen, und welche elektrischen Ursachen gibt es?
- Warum alternieren FADEC-Systeme die Igniter bei jedem Start?

---

### Liste aller Buchfehler (Kurzform)
- 14.1: Gasturbine „sparsamer“; 20/–/60 % Brennkammerluft; BPR „bis 5:1“; RB211/Trent „geared“; APU-Load-Compressor treibt Gearbox; 30 000 „psi“; FADEC „X/B“ und „HMU nachstellen“; Δp am Metering Valve; Alu-Outlet-Casing; SOFC-Wirkungsgrad; Wankel-Beschreibung.
- 14.2: Peltier; Ausfall eines Thermoelements; Glühfaden-Pyrometer; Squirrel Cage; „Aircraft Data Recorder“; **fine/coarse vertauscht**; Manifold Pressure und Jet Pipe Pressure fehlen; Öltemperatur-Messort; Bürstenreinigung widersprüchlich.
- 14.3: Hung Start durch HPSOV; Joule = PS; DC bevorzugt; Dead-Cut-Zweck; Distributor-Reihenfolge; Fremd-Propellerstrahl; HEID; Sicherheit am HEIU unvollständig.
