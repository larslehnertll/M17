# Modul 5 – Digital Techniques / Electronic Instrument Systems · Lernskript nach EASA Part-66 Syllabus (Kategorie B2)

Grundlage ist das Quellbuch „Module 5B2 – Digital Techniques / Electronic Instrument Systems (Summary updated)“. Gegliedert ist es nach EASA Part-66, Appendix I, Modul 5, **Level für B2**. Die Erklärungen sind auf Deutsch. **Englische Originalbegriffe stehen fett**, so wie sie in der Prüfung vorkommen.

> Achtung: Dieses Modul ist für die **B2-Lizenz** aufgebaut. Für B1 gelten andere Levels, und 5.7, 5.8 und 5.9 entfallen dort.

| Syllabus | Thema | Level B2 |
|---|---|---|
| 5.1 | Electronic Instrument Systems | **3** |
| 5.2 | Numbering Systems | 2 |
| 5.3 | Data Conversion | 2 |
| 5.4 | Data Buses | 2 |
| 5.5 | Logic Circuits | 2 |
| 5.6 | Basic Computer Structure | 2 |
| 5.7 | Microprocessors | 2 |
| 5.8 | Integrated Circuits | 2 |
| 5.9 | Multiplexing | 2 |
| 5.10 | Fibre Optics | 2 |
| 5.11 | Electronic Displays | 2 |
| 5.12 | Electrostatic Sensitive Devices | 2 |
| 5.13 | Software Management Control | 2 |
| 5.14 | Electromagnetic Environment | 2 |
| 5.15 | Typical Electronic/Digital Aircraft Systems | 2 |

> Bitte die Levels mit der aktuell gültigen Fassung von Part-66 Appendix I abgleichen.
> - Level 2: Theorie verstehen, mit Beispielen beschreiben, einfache Rechnungen und Umwandlungen selbst ausführen.
> - Level 3: vertiefte Kenntnis; Wissen verknüpfen, Ergebnisse deuten und Abhilfe ableiten.

Zu jedem Submodul gibt es Vorlesungen als MP3, auf Englisch (`vorlesung/mp3_en`) und auf Deutsch (`vorlesung/mp3_de`, rein deutsch).

---

## 5.1 Electronic Instrument Systems (Level 3)

**Syllabus:** typical systems arrangements and cockpit layout of electronic instrument systems.

### Vom Basic T zum Glass Cockpit
- **Basic T**: In der Mitte oben der **attitude indicator**, links der **airspeed indicator**, rechts der **altimeter**, unten das **heading**-Instrument (später **HSI**). Die **PFD** übernimmt genau diese Anordnung.
- **ADI** (mit Flight-Director-Command-Bars) und **HSI** waren elektromechanisch. Daraus wurden **EADI** und **EHSI**, aus diesen wiederum **PFD** und **ND**.
- Erste Glass Cockpits: **B767/B757** (1982/83) und **A310** (1983). Eine **EFIS**-Vollausstattung hat sechs Bildschirme. Beim A320 sind alle sechs **DUs** baugleich.

### PFD und ND
- **PFD**: Attitude Sphere, **speed tape** links (Trend, Speed Limits), **altitude tape** und **vertical speed** rechts, **heading** unten, **FMA** (flight mode annunciator) oben. Dazu ILS-Deviation, Radio Altitude, Minimums und Marker.
- **ND**-Modi:
  - Boeing: **APP, VOR, MAP, PLAN**.
  - Airbus: **ROSE ILS / ROSE VOR / ROSE NAV, ARC, PLAN**.
  - PLAN ist nach True North ausgerichtet und feststehend.
- Overlays: **WXR** (Wetterradar), **TERR** (EGPWS), **TCAS**, **PWS** (Predictive Windshear).

### Farben (Bedeutung lernen, nicht die Anzahl)
| Farbe | Bedeutung |
|---|---|
| Rot | **Warning**, sofortiges Handeln, Grenzwerte |
| Amber/Gelb | **Caution**, Aufmerksamkeit |
| Grün | Normal, aktive Modi |
| Weiß | Skalen, aktuelle Werte, Labels |
| Cyan | gewählte Werte, Airbus-Maßnahmen |
| Magenta | Boeing: aktiver Flugplan und FMC-Targets; Airbus: Constraints |

### EICAS (Boeing)
- **Upper display**: primäre Triebwerkswerte (EPR/N1, EGT) und die Crew-Meldungen. **Lower display**: sekundäre Triebwerkswerte, Synoptics und Status.
- Klassisch zwei Rechner: einer aktiv, einer im Standby.
- Modi: **operational**, **status** (Dispatch nach MEL) und **maintenance** (nur am Boden).
- Levels:
  - **A = Warning**: rot, Master Warning, Aural.
  - **B = Caution**: amber, Master Caution, Beeper.
  - **C = Advisory**: amber und eingerückt, ohne Licht und Ton.
- **Cancel/Recall**: Warnings lassen sich nicht canceln.
- **Maintenance panel**: **auto event** (automatisch gespeichert) und **manual event** (Snapshot).

### ECAM (Airbus)
- A320: Oben die **E/WD** (Engine/Warning Display), unten die **SD** (System Display).
- Rechner:
  - **2 FWC** (flight warning computer): Warnungen, Aurals, Checklisten.
  - **2 SDAC** (system data acquisition concentrator): sammeln die Systemdaten.
  - **3 DMC** (display management computer): DMC 3 ist Reserve.
- Modi:
  - **flight phase related** (automatisch)
  - **advisory** (Wert blinkt)
  - **failure related** (höchste Priorität)
  - **manual**
- Levels: **3 = Warning** (rot, Continuous Repetitive Chime), **2 = Caution** (amber, Single Chime), **1** (amber, ohne Licht und Ton).
- **STATUS**-Seite auf der SD, wenn alle Ausfälle abgearbeitet sind.

### Architektur, Rekonfiguration, Wartung
- Symbolgeneratoren (757/767: links, Mitte, rechts; Mitte als Reserve, Umschaltung per Relais). Später **DMC**/**DEU**, heute **IMA** mit Grafik in der DU.
- Zeichenverfahren der CRT: **stroke** (Vektor) und **raster**.
- Datenquellen: **IRS/ADIRU**, **ADC**, **FMC**, ILS/VOR/DME/RA, FCC, FADEC, WXR, TCAS, EGPWS – über ARINC 429/629/AFDX.
- Rekonfiguration:
  - A320: PFD fällt aus → automatischer Transfer auf die ND (**PFD/ND XFR**).
  - E/WD fällt aus → Anzeige wandert auf die SD.
  - Beide ECAM-DUs fallen aus → **ECAM/ND XFR**.
  - DMC fällt aus → DMC 3 wählen.
- Standby: **ISIS** (integrated standby instrument system) mit eigenen Sensoren, versorgt aus dem Essential- bzw. Batterienetz.
- Wartung:
  - **swap test** nach AMM
  - BITE-/Systemtest
  - Kühlung (Avionics Ventilation)
  - **ESD**-Schutz
  - Software-P/N-Kontrolle
  - Datenkette logisch verfolgen

### Fehler im Quellbuch (5.1)
1. „Glass Cockpit Ende der 80er mit der MD-80“: **falsch**. Es kam 1982/83 mit B767/757 und A310.
2. PWS als „Turbulenz“-Warnung: **falsch**. PWS erkennt **windshear**.
3. ECAM = 2 DUs + Panel + 2 Rechner (aktiv/standby): Das gilt nur für das klassische EICAS. ECAM hat FWC, SDAC und DMC.
4. Status „auf der linken Einheit“: Das war der A310 (nebeneinander). Ab A320 liegt sie auf der unteren SD.
5. Sechs bzw. sieben Farben: widersprüchlich. Lerne die Bedeutung.
6. „A350 ohne eigene Standby-Instrumente“: irreführend. Ein **ISIS** ist vorhanden.

### Prüfungsfallen
- PFD kommt vom EADI, ND kommt vom EHSI.
- Boeing Level A ist am dringendsten, Airbus Level 3 ist am dringendsten.
- Ein Advisory ist eingerückt und hat weder Licht noch Ton.
- Der failure related Mode hat Vorrang vor manual.
- Eine fehlende Anzeige ist nicht automatisch eine defekte DU. Folge der Datenkette.

### Diskussionsfragen
- Die PFD des Kapitäns zeigt eine ATT-Flagge, die des Ersten Offiziers ist normal. Was prüfst du, und in welcher Reihenfolge?
- Warum darf EICAS die Maintenance-Seiten im Flug nicht zeigen?

---

## 5.2 Numbering Systems (Level 2)

**Syllabus:** binary, octal, hexadecimal; demonstration of conversions between decimal, binary, octal and hexadecimal and vice versa.

- Stellenwertsysteme. **Base/radix**:
  - binär 2 (0–1)
  - oktal 8 (0–7)
  - dezimal 10
  - hexadezimal 16 (0–9, A–F)
- **LSB** (least significant bit) und **MSB** (most significant bit).
- Ins Dezimalsystem: Ziffer mal Stellenwert, dann aufsummieren.
- Aus dem Dezimalsystem: fortgesetzt durch die Basis teilen, **Reste von unten nach oben** lesen. Der erste Rest ist das LSB. Teilen, bis der Quotient 0 ist.
- Binär ↔ Oktal: Dreiergruppen. Binär ↔ Hex: Vierergruppen. Immer **vom Binärpunkt aus** gruppieren und außen mit Nullen auffüllen.
- **Nibble** = 4 Bit = eine Hex-Ziffer. **Byte** = 8 Bit = zwei Hex-Ziffern (00–FF).
- Nachkommastellen: 2⁻¹, 2⁻², … Umwandlung durch wiederholtes ×2. Viele Dezimalbrüche (z. B. 0,1) sind binär periodisch, das führt zu Rundungsfehlern.
- **BCD** (binary coded decimal): jede Dezimalziffer als 4 Bit. 1010–1111 sind ungültig.
  - Beispiel: 264 = 0010 0110 0100 (BCD). Reines Binär: 100001000.
- Negative Zahlen:
  - **sign-magnitude** hat zwei Nullen.
  - **one's complement**: alle Bits invertieren.
  - **two's complement**: invertieren und +1. Mit 8 Bit reicht der Bereich von −128 bis +127.
- Luftfahrtbezug: ARINC-429-Labels und der Transpondercode sind oktal (4 Ziffern = 12 Bit = 4096 Codes). Die Mode-S-Adresse hat 24 Bit und wird hex geschrieben.

| Beispiel | Ergebnis |
|---|---|
| 53₁₀ | 110101₂ = 65₈ = 35₁₆ |
| 15₁₀ | 17₈ |
| 63₁₀ | 3F₁₆ |
| 684₁₀ | 2AC₁₆ |
| 180₁₀ | 10110100₂ = 264₈ = B4₁₆ |
| −12 (8 Bit, 2er-K.) | 11110100 |

### Fehler im Quellbuch (5.2)
1. „15₁₀ = 17₁₀“: richtig ist **17₈**.
2. „63₁₀ = 3F₁₀“: richtig ist **3F₁₆**. Im Dezimalsystem gibt es die Ziffer F nicht.
3. BCD von 264 als „1010“: **falsch**, und die Gruppe ist auch noch ungültig. Richtig ist 0010 0110 0100.
4. Verlorene Exponenten („2 4“, „2 3“): gemeint sind 2⁴ und 2³.
5. „Teilen, bis der Quotient kleiner als der Divisor ist“: umständlich. Teile, bis der Quotient 0 ist.

### Prüfungsfallen
- Oktal hat 3 Bit pro Ziffer, Hex hat 4 Bit pro Ziffer.
- Die Ziffern 8 und 9 gibt es im Oktalsystem nicht.
- n Bit ergeben 2ⁿ Werte, der Maximalwert ist 2ⁿ − 1.
- Nur invertieren ergibt das Einerkomplement, nicht das Zweierkomplement.

---

## 5.3 Data Conversion (Level 2)

**Syllabus:** analogue data, digital data; operation and application of **ADC** and **DAC**, inputs and outputs, limitations of various types.

- **Analog**: stetig. **Digital**: gestuft und abgetastet (**sampled**).
- Vorteile digital: rauschfest, verlustfrei speicherbar, multiplexbar, Fehlererkennung möglich.
- Kenngrößen:
  - **Resolution**: 2ⁿ Stufen, **LSB** = Messbereich / 2ⁿ. Jedes zusätzliche Bit halbiert den LSB.
  - **Quantisation error**: höchstens ½ LSB.
  - **Accuracy** ≠ Resolution. Fehlerquellen sind Offset, Gain, Nichtlinearität und Drift.
  - **Sampling rate**: nach **Nyquist** mehr als 2 × die höchste Signalfrequenz. Sonst entsteht **aliasing**, deshalb kommt ein **anti-aliasing filter** davor.
  - **Conversion time**: bestimmt die Latenz.
- Rechenbeispiele:
  - 12 Bit über 0–10 V: LSB ≈ **2,44 mV**.
  - 12 Bit über 0–100 mV: LSB ≈ 0,024 mV.
  - 10 Bit über 0–5 V: LSB ≈ 4,9 mV.
- **DAC**:
  - **binary weighted resistor** (R, 2R, 4R …): braucht sehr unterschiedliche Widerstände.
  - **R-2R ladder**: nur zwei Widerstandswerte, das ist der Standard.
  - Ausgang ist eine Treppe, dahinter ein Tiefpass.
- **ADC**: davor sitzt ein **sample and hold**.

| Typ | Prinzip | Pro | Contra |
|---|---|---|---|
| **Counter/ramp** | Zähler + DAC + Comparator | einfach | langsam, bis zu 2ⁿ Takte, Zeit hängt vom Signal ab |
| **Tracking** | Up/Down-Zähler | schnell bei langsamen Signalen | – |
| **Successive approximation (SAR)** | Bit für Bit, MSB zuerst | n Schritte, guter Kompromiss | – |
| **Flash/parallel** | 2ⁿ − 1 Comparatoren | schnellster Typ | aufwendig, wenige Bits |
| **Dual slope** (integrating) | Integrierer, Auf- und Entladezeit | genau, störfest | langsam |
| **Sigma-Delta** | 1 Bit, schnell, digitaler Filter | hohe Auflösung | – |

- **Synchro/resolver-to-digital converter**: Winkel von Synchros und Resolvern direkt in einen Digitalwert.

### Fehler im Quellbuch (5.3)
1. 12 Bit über 0–10 V = 0,25 mV: **falsch**, richtig ist ≈ 2,44 mV.
2. Der Wandler, der als „integrating ADC“ beschrieben wird, ist in Wahrheit ein Counter/Ramp-ADC.
3. Das Rauschen im alten ATC-Funk wird ADCs zugeschrieben: **falsch**. Der VHF-AM-Funk ist analog.
4. „DACs bewegen Steuerflächen“: Dazwischen liegen immer der Servoverstärker und der Aktuator.

---

## 5.4 Data Buses (Level 2)

**Syllabus:** operation of data buses in aircraft systems, including knowledge of ARINC and other specifications; aircraft network/ethernet.

### ARINC 429
- Ein **twisted shielded pair**, **unidirectional**. Ein Sender, bis zu **20 Receiver**.
- **Bipolar RZ** mit ±10 V. Die RZ-Codierung macht das Signal **self-clocking**. Zwischen den Wörtern liegt ein **gap von mindestens 4 Bit**, daran erkennt der Empfänger den Wortanfang.
- **High speed 100 kbps**, **low speed 12–14,5 kbps**. Auf einem Bus gibt es nur eine Rate.
- 32-Bit-Wort:

| Bits | Inhalt |
|---|---|
| 1–8 | **Label** (oktal, MSB zuerst gesendet) |
| 9–10 | **SDI** (source/destination identifier) |
| 11–29 | Daten (**BNR** im Zweierkomplement, **BCD**, Discretes) |
| 30–31 | **SSM**. BNR: 11 = normal operation, 00 = failure warning, 01 = no computed data, 10 = functional test. BCD: Vorzeichen bzw. Richtung |
| 32 | **Parity, odd** |

### ARINC 629
- Bidirektional, ein Kabel. **2 Mbps**, bis **120 Terminals**.
- **Current mode coupler**: induktiv, die Leitung wird nicht aufgetrennt. **Stub**-Kabel zum Gerät, Abschlusswiderstände ≈ 130 Ω.
- Zugriff ohne Bus-Controller über drei Timer:
  - **TI** (transmit interval)
  - **SG** (synchronisation gap)
  - **TG** (terminal gap, für jedes Terminal verschieden)
- Erstmals bei der **B777**. Wort: 20 Bit (Sync, 16 Datenbits, Parity).

### MIL-STD-1553B
- 1 Mbps, bidirektional. **Bus controller** + bis zu **31 remote terminals** + Bus Monitor. Meist redundant ausgeführt. Typisch militärisch.

### Weitere Spezifikationen
- **ARINC 615/615A**: Data Loading (615A über Ethernet).
- **ARINC 708**: Wetterradar.
- **ARINC 717**: FDR-Datenrahmen.
- **ARINC 825**: CAN-Bus in der Luftfahrt.
- RS-422/485.

### Ethernet / AFDX
- Klassisches Ethernet (10 Mbps, Shared Medium, Kollisionen) ist **nicht deterministisch**.
- **AFDX** (ARINC 664 Part 7):
  - switched, **full duplex**, 100 Mbps
  - **virtual links** mit **BAG** (bandwidth allocation gap, 1–128 ms), dadurch deterministisch
  - **redundante Netze A und B**; der Empfänger nimmt die erste gültige Kopie
  - Switches überwachen die Bandbreite (Policing)
  - eingesetzt in A380, A350 und (ähnlich) B787

### Fehler im Quellbuch (5.4)
1. ARINC 429 „two twisted pairs“: **falsch**. Es ist ein einziges Paar pro Bus.
2. Self-Clocking „durch den Gap“: **falsch**. Es kommt durch die RZ-Codierung. Der Gap dient der Wortsynchronisation.
3. ARINC 629 mit 131 bzw. 120 Terminals: widersprüchlich. Üblich sind 120.
4. „sync“ statt „sink“ (Empfänger): Wortverwechslung.
5. Ob das 629-Kabel geschirmt ist, wird widersprüchlich angegeben. Es gilt das AMM.
6. „Ethernet von 2 auf 100 Mbps“: Das klassische Ethernet hatte 10 Mbps.

---

## 5.5 Logic Circuits (Level 2)

**Syllabus:** identification of common logic gate symbols, tables and equivalent circuits; applications used for aircraft systems, schematic diagrams.

| Gate | Ausgang = 1, wenn … |
|---|---|
| **Buffer** | Eingang 1 |
| **NOT/Inverter** | Eingang 0 |
| **AND** | alle Eingänge 1 |
| **OR** | mindestens ein Eingang 1 |
| **NAND** | mindestens ein Eingang 0 |
| **NOR** | alle Eingänge 0 |
| **XOR** | Eingänge ungleich |
| **XNOR** | Eingänge gleich |

- Eine Truth Table mit n Eingängen hat 2ⁿ Zeilen.
- **Positive logic**: High = 1. **Negative logic**: Low = 1. Das ist eine Pegelvereinbarung und hat nichts mit Inverter-Kreisen zu tun.
- **De Morgan**: (A·B)' = A' + B' und (A + B)' = A'·B'. Merksatz: „Strich brechen, Zeichen tauschen.“ Ein OR mit Kreisen an den Eingängen ist ein NAND.
- **Universal gates**: NAND und NOR. Ein NOT entsteht aus einem NAND mit verbundenen Eingängen.
- **Tri-state buffer**: Ausgänge 1, 0 oder hochohmig (High-Z), gesteuert über einen Enable-Eingang. Grundform ist ein (nicht invertierender) **Buffer** für gemeinsame Busse.
- **Fan-out**: bei Standard-TTL etwa 10. Open Collector ergibt ein Wired-AND.
- Zeitdiagramme Abschnitt für Abschnitt lesen. Dabei gibt es eine Gatterlaufzeit (propagation delay).
- Beispiele:
  - Fahrwerk grün (alle unten und verriegelt) = **AND**.
  - Fahrwerk rot (mindestens eines nicht verriegelt) = **NAND**. Ein NOR wäre falsch, weil es nur meldet, wenn kein Bein verriegelt ist.
  - Triebwerkswarnung: W = T̄ · (P̄ + R).
  - Air/Ground-Logik über OR oder AND, je nach System.

### Fehler im Quellbuch (5.5)
1. NOR für die rote Fahrwerkswarnung: **falsch**, richtig ist NAND.
2. Der AND-Hinweis bei der Triebwerkswarnung („wenn eine Bedingung erfüllt ist“): AND braucht alle Bedingungen.
3. Tri-State als „Erweiterung des NOT“: Die Grundform ist ein Buffer mit Enable.
4. Negative Logik wird mit invertierten Eingängen verwechselt.
5. Im Zeitdiagramm fehlt der Abschnitt T3.
6. „Carbonations“ ist ein Druckfehler für „combinations“.

---

## 5.6 Basic Computer Structure (Level 2)

**Syllabus a:**
- computer terminology (bit, byte, software, hardware, CPU, IC, memory devices: RAM, ROM, PROM)
- for B2 additionally:
  - operation, layout and interface of the major components in a micro computer, including associated bus systems
  - information contained in single and multi-address instruction words
  - memory associated terms
  - operation of typical memory devices
  - operation, advantages and disadvantages of the various data storage systems

**Syllabus b:** computer technology as applied in aircraft systems.

- **Hardware**, **software**, **firmware** (Software in ROM bzw. Flash).
- **Bit**, **nibble** (4), **byte** (8), **word** (je nach CPU 8/16/32/64 Bit).
- KB:
  - SI: 1 kB = 1000 Byte.
  - Traditionell: 1 KB = 1024 Byte. Heute heißt das **KiB**.
- Mikrocomputer:
  - **CPU** mit ALU, Control Unit und Registern
  - **main memory**: nicht Teil der CPU
  - **I/O**
  - Busse:
    - **Address bus**: unidirektional. n Leitungen adressieren 2ⁿ Zellen (16 → 64 KiB, 20 → 1 MiB, 32 → 4 GiB).
    - **Data bus**: bidirektional.
    - **Control bus**: R/W, Clock, IRQ, Reset.
- Register:
  - **program counter (PC)**
  - **instruction register**
  - **accumulator**
  - **status/flag register**
  - **stack pointer**
  - **MAR/MDR**
- Zyklus: **fetch – decode – execute**.
- **Instruction word** = **op code** + Adressteil(e):
  - **three-address**: A + B → C. Lang, aber bequem.
  - **two-address**: A + B → A.
  - **one-address**: arbeitet mit dem Akkumulator.
  - **zero-address**: arbeitet mit dem Stack.
  - **Addressing modes**: immediate, direct, indirect, register, indexed.
- Speicherbegriffe:
  - **capacity**, **access time**
  - **volatile** / **non-volatile**
  - **random** / **sequential access**
  - **static** / **dynamic**
- Speicherbausteine:
  - **SRAM**: Flip-Flop pro Bit, schnell, kein Refresh, teuer → Cache.
  - **DRAM**: Kondensator pro Bit, braucht **Refresh**, dicht → Hauptspeicher.
  - **ROM** (Maske), **PROM** (einmal programmierbar, Fuses).
  - **EPROM** (Löschen mit UV, muss ausgebaut werden).
  - **EEPROM** (elektrisch, byteweise), **Flash** (blockweise; heute Standard für FLS).
- Datenspeichersysteme:

| System | Zugriff | Pro | Contra |
|---|---|---|---|
| Magnetband | sequentiell | billig, viel Kapazität | langsam, mechanisch |
| Diskette | random | handlich | klein, empfindlich |
| HDD | random | groß, schnell | stoß- und vibrationsempfindlich |
| Optisch (CD/DVD) | random | robust gegen Magnetfelder | mechanisch |
| Halbleiter (SSD, Flash-Karten) | random | schnell, stoßfest, leicht | begrenzte Schreibzyklen |

- Avioniktechnik:
  - LRUs nach **ARINC 600** (MCU-Größen), Umwelt nach **DO-160**
  - echtzeitfähig, redundant, mit BITE und Watchdog
  - gekühlt durch die Avionics Ventilation
  - Trend zu **IMA**

### Fehler im Quellbuch (5.6)
1. KB nur als 1000 definiert: unvollständig, siehe KiB.
2. 16 Adress- und 8 Datenleitungen als allgemeine Tatsache: Das galt nur für alte 8-Bit-Systeme.
3. „CPU enthält den Hauptspeicher“: **falsch**.
4. Magnetband mit „Zugriff an beliebiger Stelle“: **falsch**, der Zugriff ist sequentiell.
5. HDD mit „1000 Spuren“: veraltet.
6. Die genannten Wortlängen sind veraltet.
7. Single/Multi-Address Instruction Words fehlen, obwohl sie für B2 im Syllabus stehen.

---

## 5.7 Microprocessors (Level 2, nur B2)

**Syllabus:** functions performed and overall operation of a microprocessor; basic operation of each microprocessor element: control and processing unit, clock, register, arithmetic logic unit.

- **Microprocessor** = CPU auf einem Chip. **Microcontroller** = CPU + Speicher + I/O auf einem Chip.
- Befehlsgruppen: Datentransport, Arithmetik, Logik und Programmsteuerung (Sprünge, Calls).
- **Fetch – decode – execute**. Ein Befehl braucht je nach Typ unterschiedlich viele Takte. Beispiel: ADD direct ≈ 6 Takte, ein Registerbefehl ≈ 3 Takte.
- **Interrupts**:
  - Ablauf: Befehl beenden → PC und Register auf den Stack retten → ISR (interrupt service routine) ausführen → zurück.
  - Es gibt Prioritäten. Der **NMI** (non-maskable interrupt) lässt sich nicht maskieren.
- **Control unit**: **hardwired** oder **microprogrammed**.
- **Clock**:
  - Quarz, über eine **PLL** vervielfacht.
  - **Wait states** bei langsamem Speicher.
  - Avionik nutzt bewusst bewährte, kühle CPUs.
- **Register** bestehen aus Flip-Flops.
  - **Flags**: Zero, Carry, Sign, Overflow.
  - **Stack** arbeitet nach dem LIFO-Prinzip.
  - **Shift register**: 1 Stelle nach links = ×2, nach rechts = ÷2. Es dient auch zur Parallel/Seriell-Wandlung, z. B. für ARINC 429.
- **ALU**:
  - Volladdierer. Subtraktion durch Addition des **two's complement**.
  - Multiplikation und Division über Shift + Add bzw. Shift + Subtract. Für Gleitkomma gibt es die **FPU**.
- **Pipeline**, **Cache**, **Multicore**: erhöhen die Leistung, erschweren aber den Nachweis des Zeitverhaltens.
- Sicherheit:
  - **watchdog timer**
  - **command/monitor** channel
  - **dissimilarity**: verschiedene CPUs, Software und Teams

### Fehler im Quellbuch (5.7)
1. „Millionen Transistoren“: Heute sind es Milliarden.
2. „Feste Taktzahl pro Befehl“: **falsch**.
3. Hauptspeicher in der CPU: **falsch**.
4. Die Laptop-Aussage ist irreführend. Jeder Laptop hat einen Mikroprozessor.
5. Ein eigener „save“-Schritt im Zyklus: Das Zurückschreiben gehört zu execute.

---

## 5.8 Integrated Circuits (Level 2, nur B2)

**Syllabus:** operation and use of encoders and decoders; function of encoder types; uses of medium, large and very large scale integration.

- Herstellung:
  - Wafer, Fotolithografie, Dotierung, Dicing, Bonding, Gehäuse.
  - Gehäuse: DIP, SMD, BGA.
  - Pin 1 ist durch Kerbe oder Punkt markiert. Gezählt wird gegen den Uhrzeigersinn, von oben gesehen.
- Integrationsgrade:

| Grad | Gatter | Beispiele |
|---|---|---|
| **SSI** | bis ≈ 10 | einzelne Gatter |
| **MSI** | ≈ 10–100 | Zähler, Decoder, MUX, Addierer, Register |
| **LSI** | ≈ 100–10 000 | frühe CPUs, Speicher |
| **VLSI** | > 10 000 | moderne CPUs, große Speicher |

- **Moore's law**: Seit 1975 verdoppelt sich die Transistorzahl etwa alle **2 Jahre**. Die ursprüngliche Aussage von 1965 lautete „jährlich“.
- **ASIC** vs. **FPGA**. Für komplexe Hardware gilt **DO-254 / ED-80**.
- Logikfamilien:
  - **TTL**: 5 V, robust, stromhungrig.
  - **CMOS**: sehr sparsam, aber **sehr ESD-empfindlich**.
  - **ECL**: sehr schnell.
- Schaltungen:
  - **Half adder**: Summe = XOR, Carry = AND. **Full adder** = 2 Half Adder + OR.
  - Flip-Flops:
    - **RS**: S = R = 1 ist verboten.
    - **D**: übernimmt den Eingang bei der Taktflanke.
    - **JK**: J = K = 1 → toggelt.
    - **T**: teilt durch 2.
  - **Counter**: asynchron (ripple) oder synchron. **Register** und **shift register**.
- **Decoder**:
  - n Eingänge ergeben bis zu **2ⁿ** Ausgänge, z. B. 2-zu-4 oder 3-zu-8.
  - **BCD-to-decimal** ist 4-zu-10.
  - Anwendung: Adressdecodierung (Chip Select).
- **7-segment decoder**: Segmente a–g. Die „1“ besteht aus **b und c**, die „7“ aus a, b und c, die „8“ aus allen sieben.
- **Encoder**:
  - z. B. 8-zu-3, Dezimal-zu-BCD.
  - **Priority encoder** (z. B. **74147**, 10-zu-4) gibt den höchsten aktiven Eingang aus.
  - **Incremental/rotary encoder**: Drehknöpfe im Cockpit, Richtung über zwei Spuren.
  - **Absolute encoder** mit Codescheibe und **Gray code**: pro Schritt ändert sich nur ein Bit.
  - **Altitude encoder** mit **Gillham code** in Schritten von 100 ft für den Transponder.
- **Digital comparator**: XNOR pro Bitpaar, dann ein AND über alle.
- Praxis:
  - Austausch auf LRU-Ebene.
  - Gefälschte Bauteile.
  - Obsoleszenz: mehrere austauschbare P/Ns.

### Fehler im Quellbuch (5.8)
1. 7-Segment-„1“ = b und e: **falsch**, richtig ist **b und c**.
2. „20nd“: gemeint ist 2ⁿ.
3. Moore's Law „jedes Jahr“: Seit 1975 gilt etwa alle 2 Jahre.
4. „ICs enthalten Software“: **falsch**. ICs sind Hardware.
5. „CMOS ist resilient“: Gegen ESD ist CMOS im Gegenteil sehr empfindlich.
6. Die Angaben zur Chipgröße sind veraltet.
7. Die Encoder-Typen fehlen, obwohl sie im Syllabus stehen.

---

## 5.9 Multiplexing (Level 2, nur B2)

**Syllabus:** operation, application and identification in logic diagrams of multiplexers and demultiplexers.

- Übertragungsarten:
  - **Simplex**: eine Richtung, z. B. ARINC 429. In Flugzeugen sehr häufig.
  - **Half duplex**: abwechselnd, z. B. Sprechfunk.
  - **Full duplex**: gleichzeitig, z. B. AFDX.
- **FDM** (frequency division) und **TDM** (time division). Bei TDM müssen Sender und Empfänger synchron laufen. Ein Datenbus ist eine Form von TDM.
- **Multiplexer (data selector)**:
  - n Select-Leitungen wählen zwischen **2ⁿ** Eingängen.
  - 4:1 besteht aus 4 AND (mit je 3 Eingängen) + 1 OR + 2 Invertern. Der Select-Teil ist ein Decoder.
  - Meist mit **Enable**-Eingang.
  - Symbol: **Trapez**. IEC-Symbol: Rechteck mit der Aufschrift MUX.
  - Anwendungen: Parallel/Seriell-Wandlung, analoger MUX vor dem ADC.
- **Demultiplexer (data distributor)**: ein Eingang auf 1 von 2ⁿ Ausgängen. Ein DEMUX ist ein **Decoder mit Enable** (der Enable-Eingang dient als Dateneingang).
- 16:1 lässt sich aus 5 × 4:1 aufbauen.
- Anwendungen im Flugzeug:
  - **FDAU/FDIU** mit **ARINC 717**-Rahmen und Sync Word
  - **IFE** (in-flight entertainment)
  - **CIDS** (Airbus)
  - rechnerinterne Busse
- Fehlerbild: Fallen viele unabhängige Parameter gleichzeitig aus, liegt die Ursache wahrscheinlich in einem gemeinsamen MUX oder ADC.

### Fehler im Quellbuch (5.9)
1. „Simplex selten genutzt“: **falsch**. ARINC 429 ist simplex.
2. Der Gatteraufbau des MUX fehlt.
3. „Address bus labels“ statt Select-Eingängen.
4. Das IFE-Beispiel ist veraltet.

---

## 5.10 Fibre Optics (Level 2)

**Syllabus:**
- advantages and disadvantages of fibre optic data transmission over electrical wire propagation
- fibre optic data bus
- fibre optic related terms
- terminations, couplers, control terminals, remote terminals
- application of fibre optics in aircraft systems

- Vorteile: hohe Bandbreite, **EMI-immun**, keine Abstrahlung und abhörsicher, keine Funken und kein Kurzschluss, leicht, geringe Dämpfung.
- Nachteile: mechanisch empfindlich (Biegeradius), aufwendige Verbindungen, Sauberkeit nötig, Spezialmessgeräte, Sender und Empfänger nötig, keine Energieübertragung.
- Aufbau:
  - **core**: höhere Brechzahl n, darum **cladding**, **buffer/coating**, **jacket**.
  - **Total internal reflection** ab dem **critical angle** (an der Grenze Core/Cladding).
  - **Acceptance angle** an der Stirnfläche. **Numerical aperture (NA)** = sin des halben Akzeptanzwinkels.
- Fasertypen:
  - **Step-index multimode**: großer Kern, hohe Modendispersion.
  - **Graded-index multimode**: geringere Dispersion.
  - **Single mode**: 8–10 µm Kern, höchste Bandbreite, braucht einen Laser.
  - Im Flugzeug überwiegt Multimode. POF (Kunststoff) wird in der Kabine eingesetzt.
- **Attenuation** (dB/km):
  - Absorption (OH⁻)
  - **Rayleigh scattering**
  - **microbends** und **macrobends** (Biegeradius zu klein)
  - Verluste an Steckern und Spleißen
- **Windows**: 850, 1300 und 1550 nm (Infrarot).
- **Dispersion**: modal und chromatisch. Sie begrenzt die Datenrate.
- Quellen: **LED** (billig, breites Spektrum) und **laser diode** (schmales Spektrum, schnell). Detektoren: **PIN** und **APD** (avalanche photodiode, empfindlicher, braucht Hochspannung).
- Verbindungen:
  - **Fusion splice**: geringster Verlust. **Mechanical splice**: schneller, höherer Verlust.
  - Stecker: **butt joint** und **expanded beam** (unempfindlicher gegen Schmutz).
  - Verluste entstehen durch Versatz, Winkel, Spalt, Schmutz und unterschiedliche Kerndurchmesser.
- **Couplers**: **Y**, **X**, **tree** und **star**. Passiv oder aktiv.
- Fibre-Optic-Bus: **MIL-STD-1773** (optisches 1553 mit Control und Remote Terminals). **ARINC 636** für zivile Netze.
- **Power budget**, Beispiel:
  - Sender −10 dBm, Empfänger −30 dBm → 20 dB Spielraum.
  - Verluste ≈ 11 dB → Reserve ≈ 9 dB.
  - 3 dB = halbe Leistung.
- Wartung:
  - **Nie in eine aktive Faser schauen.**
  - Faserreste sammeln.
  - Reinigen und mit dem Mikroskop prüfen, Schutzkappen aufsetzen.
  - Biegeradius einhalten.
  - **Power meter**, **OTDR** (zeigt Ort und Art eines Fehlers).

### Fehler im Quellbuch (5.10)
1. Eintrittswinkel mit Critical Angle verwechselt.
2. Macrobends unzureichend erklärt.
3. „Single mode in Flight Controls“: Im Flugzeug überwiegt Multimode, und die FBW-Systeme heutiger Verkehrsflugzeuge sind elektrisch.
4. „Keine Intermittents“: **falsch**. Schmutzige oder lockere Stecker verursachen sie.
5. „Vier Indexprofile“: Üblich sind Step und Graded, jeweils Multi- oder Single Mode.
6. Die Bandbreite wird nur mit der Lichtfrequenz begründet. Dämpfung und Dispersion zählen auch.

---

## 5.11 Electronic Displays (Level 2)

**Syllabus:** principles of operation of common types of displays used in modern aircraft, including CRT, LED and LCD.

- **Emissive** (CRT, LED, OLED, EL, Plasma) vs. **non-emissive** (LCD, braucht Backlight oder Umgebungslicht).
- **CRT**:
  - **Vakuum**-Kolben (kein Gas)
  - beheizte **Oxidkathode** + Heizer, **control grid** (Wehnelt), **anodes**
  - **electrostatic** (Oszilloskop) oder **magnetic deflection** (Display)
  - **phosphor** mit Nachleuchten (persistence)
  - Farbe: 3 Guns, RGB-**triads**, **shadow mask**, **dot pitch**
  - Sicherheit: 10–25 kV Restspannung, **implosion**, Röhre nicht am Hals anfassen
  - im Cockpit Standard etwa von 1982 bis 2000
- **LED**:
  - **Rekombination** am pn-Übergang. Die Farbe hängt vom Material ab: GaAs = IR, GaAsP = rot/gelb, GaP = grün, (In)GaN = blau/weiß.
  - Braucht immer einen **Vorwiderstand**. Etwa 1,8–3,5 V und 10–20 mA.
  - Anzeigeformen: 7/14/16-Segment, **dot matrix** 5×7, **common anode/cathode**, **Multiplexing** der Stellen.
- **LCD**:
  - **TN-Zelle**: 90° Verdrillung, zwei gekreuzte **Polarisatoren**. Ohne Spannung hell (**normally white**), mit Spannung dunkel.
  - **AC-Ansteuerung** mit 30–60 Hz. DC zersetzt die Kristalle.
  - **reflective** vs. **transmissive** (Backlight). **STN**.
  - **Passive matrix** vs. **active matrix TFT** (ein Transistor pro Pixel).
  - Farbe über RGB-Subpixel, Millionen davon.
  - **Heizung** bei Kälte.
- Weitere Anzeigen: **OLED**, **electroluminescent**, **plasma**, **HUD** (auf unendlich kollimiert).
- Wartung:
  - Pixel-Defektgrenzen nach AMM/CMM
  - Testbilder, Helligkeitsregelung (Fotosensor), NVG-Kompatibilität
  - Reinigung nur mit zugelassenen Mitteln (Beschichtung)
  - Kühlung

### Fehler im Quellbuch (5.11)
1. „Mercury gas“ in der CRT: **falsch**, die Röhre ist ein Vakuum.
2. Farb-CRTs seien „kurz“ verwendet worden: Sie waren rund 20 Jahre Standard.
3. Wolframkathode: Üblich sind Oxidkathoden.
4. LED-Material nur GaAsP: Es gibt viele Materialien.
5. „Active display“ im Sinne von selbstleuchtend verwechselt mit **active matrix**.
6. „Tausende LCDs“: Es sind Millionen Subpixel.
7. Nur TN beschrieben.

---

## 5.12 Electrostatic Sensitive Devices (Level 2)

**Syllabus:** special handling of components sensitive to electrostatic discharges; awareness of risks and possible damage, component and personnel anti-static protection devices.

- **Triboelectric charging**, triboelektrische Reihe. Nichtleiter halten die Ladung fest.
- Typische Spannungen: Teppich 15–35 kV, Vinylboden einige kV, Arbeitsplatz einige 100 V. Trockene Luft verschlimmert alles.
- Wahrnehmungsschwellen: **fühlen ≈ 3 kV**, hören ≈ 5 kV, sehen ≈ 8 kV.
- Ursache der Empfindlichkeit: nm-dünne Gate-Oxide bei MOS/CMOS und feine Leiterbahnen.
- Schäden:
  - **catastrophic failure**: sofort, wird erkannt.
  - **latent damage**: geschwächt, fällt später oder zeitweise aus. Das ist **gefährlicher**.
- Klassen:
  - **HBM** (human body model) mit 100 pF / 1,5 kΩ.
  - **MIL-STD-1686A**:
    - Class 1: **0–999 V**
    - Class 2: 1000–3999 V
    - Class 3: 4000–15999 V
  - Spätere Revisionen und ANSI/ESDA teilen feiner ein. Programm nach **ANSI/ESD S20.20**.
- Kennzeichnung: gelbes Dreieck mit durchgestrichener Hand (ESDS) bzw. Hand mit Bogen (geschützter Bereich). Verfahren in **ATA 20** des AMM.
- Verpackung:
  - **antistatic** (rosa): lädt sich nicht selbst auf, schirmt aber nicht.
  - **dissipative**
  - **static shielding** (silbern, Faraday-Käfig): für Transport und Lager.
  - leitfähiger Schaum.
- Arbeitsplatz:
  - geerdete, ableitende Matte
  - **wrist strap** mit **≈ 1 MΩ** (Schutz für Bauteil und Person), **täglich prüfen**
  - Fersenbänder, ESD-Kleidung, **ionizer**
  - relative Feuchte 40–60 %
  - keine Isolatoren am Platz
- Am Flugzeug:
  1. Flugzeug erden.
  2. Strom aus, falls gefordert.
  3. Armband an den Erdungspunkt anschließen.
  4. Gerät ausbauen, ohne die Pins zu berühren, und sofort Kappen aufsetzen.
  5. In Shielding-Bag verpacken, bevor das Armband abgenommen wird.
  6. Einbau in umgekehrter Reihenfolge.
  - Auch Geräte mit Metallgehäuse brauchen das Armband.
- Auch defekte Teile ESD-gerecht versenden. Leiterplatten nur an den Kanten anfassen.

### Fehler im Quellbuch (5.12)
1. Class 1 „ab 100 V“: **falsch**. Sie beginnt bei 0 V.
2. „Isolierschicht verhindert Ladung“: Das Gegenteil stimmt.
3. Die Ursache der Empfindlichkeit wird unzureichend erklärt.
4. **Static wicks** werden unter ESD behandelt: Sie haben mit dem Bauteilschutz nichts zu tun (siehe 5.14).
5. „Metallgehäuse, kein Armband nötig“: **falsch**.
6. Der latente Schaden wird nicht erklärt.

---

## 5.13 Software Management Control (Level 2)

**Syllabus:** awareness of restrictions, airworthiness requirements and possible catastrophic effects of unapproved changes to software programmes.

- Software verschleißt nicht. Jeder Fehler ist ein **Konstruktionsfehler**. Software ist unsichtbar und nicht vollständig testbar, deshalb wird die Sicherheit über einen geregelten Prozess erreicht.
- **DO-178C / ED-12C** (2011/12) ersetzen DO-178B / ED-12B (1992).
  - Supplements: **DO-330** (Tool Qualification), **DO-331** (Model Based), **DO-332** (OO), **DO-333** (Formal Methods).
  - EASA-Anerkennung über **AMC 20-115D**.
  - Hardware: **DO-254 / ED-80**.
- **DAL** (design assurance level):

| DAL | Failure Condition | Beispiel |
|---|---|---|
| A | catastrophic | Flight Control, FADEC |
| B | hazardous | – |
| C | major | – |
| D | minor | – |
| E | no safety effect | IFE (teilweise) |

- **Configuration management**:
  - Software-P/N, zugelassene HW/SW-Kombinationen.
  - Am Projektanfang der **PSAC** (plan for software aspects of certification), am Ende der **SAS** (software accomplishment summary).
- Änderungen nach der Zulassung: genehmigt nach Part-21, eingeführt per SB oder AD.
- Softwarearten:
  - **field loadable software (FLS)**: ARINC 615/615A, Portable Data Loader, Netzwerk
  - **user modifiable software (UMS)**: z. B. ACMS-Reports, ACARS-Formate
  - **databases**: NavDB im **AIRAC-Zyklus von 28 Tagen**, Terrain- und Performance-Datenbanken
  - **option selectable software**: Pin Programming
- Ladegrundsätze:
  1. nur zugelassene Software
  2. Herkunft und Integrität prüfen (CRC, Signatur)
  3. AMM-Verfahren einhalten (Strom und Kühlung stabil)
  4. **P/N danach prüfen**
  5. Test durchführen
  6. dokumentieren, CRS ausstellen
  - Auf Kompatibilität zwischen den Rechnern achten. Beide FMCs brauchen dieselbe NavDB.
- Unfälle:
  - **A400M Sevilla 2015**: Beim Laden wurden die Torque-Kalibrierparameter von drei Triebwerken gelöscht. Absturz.
  - **Ariane 5 (1996)**: übernommene Software, Überlauf bei der Konvertierung.
  - **QF72 (2008)**: fehlerhafte AoA-Spitzen einer ADIRU, zwei Pitch-down-Ereignisse.
  - **737 MAX (2018/19)**: MCAS mit nur einem AoA-Sensor.
- Einschränkungen: Der Techniker ändert keine Software, steckt keine ungeprüften Medien an und schützt sich vor Malware. Domänentrennung avionics / open world. EASA verlangt Informationssicherheit (Part-IS).

### Fehler im Quellbuch (5.13)
1. Die CAA wird als zuständige Behörde genannt: In den EU-Staaten ist das die **EASA**.
2. DO-178B: veraltet, heute gilt **DO-178C**.
3. „ED-128“ und die Vermischung von ED-12B mit DO-178C: richtig ist DO-178C = ED-12C.
4. FADEC einmal Level A, einmal Level B: Ein Full-Authority-FADEC ist normalerweise **DAL A**.
5. „Gleicher Prozess wie Hardware“: **falsch**.
6. Es fehlen praktische Inhalte zum Software-Laden.

---

## 5.14 Electromagnetic Environment (Level 2)

**Syllabus:** influence of the following phenomena on maintenance practices for electronic systems: EMC, EMI, HIRF, lightning/lightning protection.

- **EMI** (Störung) und **EMC** (Verträglichkeit = **emission** + **susceptibility**).
  - Jede Störung braucht Quelle, Kopplungsweg und Senke.
  - Kopplungsarten: **conducted**, kapazitiv, induktiv, **radiated**.
- Prüfnorm: **DO-160 / ED-14**. Gestrahlte Prüfungen finden in der **anechoic chamber** statt, die **TEM cell** ist eine andere Prüfeinrichtung.
- **P-static** (precipitation static): Korona-Entladungen erzeugen Rauschen, vor allem bei HF und LF.
  - **Static wicks/dischargers** geben die Ladung gleichmäßig und weit weg von den Antennen ab. Sie sind **kein Blitzschutz**.
  - Fehlende Wicks regelt die MEL.
- **Bonding**:
  - Strom- und Blitzpfade, Rückleitung, Antennenmasse.
  - **Bonding jumper** über Gelenke.
  - Messung mit dem **milliohmmeter** im **4-wire**-Verfahren (Kelvin).
  - Das Buch nennt 0,05 Ω. **Es gilt der Wert im AMM.**
  - Kontaktflächen blank machen, danach versiegeln. Auf galvanische Korrosion achten.
- **Shielding**:
  - E-Feld, H-Feld, HF.
  - **360°-Termination** an der Backshell.
  - Ein **pigtail** wirkt bei HF als Antenne.
  - Beidseitige Erdung hilft bei HF, kann aber bei NF eine Ground Loop bilden.
  - **Conductive gaskets**. Öffnungen dürfen umso kleiner sein, je höher die Frequenz ist.
- Weitere Maßnahmen: **Filter**, **wire separation** nach Kategorien, **twisting**.
- **HIRF** (high intensity radiated fields):
  - Quellen: Rundfunk, Radar, Militär, auch Schiffe und andere Flugzeuge.
  - Besonders kritisch bei Composite-Flugzeugen.
  - **CS 25.1317**, Prüfbereich **10 kHz – 40 GHz**.
  - Der Schutz hängt an der Wartung: Schirme, Bonding, Filter und Dichtungen müssen intakt sein.
- **Lightning**:
  - etwa 1 Treffer pro Flugzeug und Jahr
  - Ströme über 200 kA für Mikrosekunden
  - **swept stroke** (der Blitzkanal wandert über die Oberfläche)
  - **Zones**: 1 = Erstanschlag, 2 = Swept Stroke, 3 = leitet nur Strom
  - **direct effects** (Brand, Löcher, Lager) und **indirect effects** (induzierte Spannungsspitzen)
  - Schutz:
    - Alu-Haut als Faraday-Käfig
    - **LSP** (lightning strike protection mesh/foil) in Composite
    - **diverter strips** auf dem Radom
    - Schutz der Fuel Tanks (Cap Seals, Bonding)
    - TVS-Dioden
  - Nach einem Blitzschlag: **AMM Chapter 05** (Conditional Inspection), dann Strukturbewertung nach **SRM**.
- Fehlersuche nach Quelle–Weg–Senke. Häufige Ursachen:
  - lose oder korrodierte Bonds
  - gebrochene Schirme, falsch terminierte Schirme
  - falsch verlegte Kabel
  - fehlende Static Wicks
  - **PEDs** (portable electronic devices)
  - Modifikationen ohne EMC-Test

### Fehler im Quellbuch (5.14)
1. Static Wicks als Blitzschutz: **falsch**.
2. HIRF „bis 18 GHz“: Geprüft wird bis 40 GHz.
3. HIRF „nur von Bodenanlagen“: **falsch**.
4. Anechoic Chamber und TEM Cell vermischt.
5. Batterien als Störquelle: Ursache sind Schaltvorgänge, nicht die DC-Batterie.
6. Composites „nur in Verkleidungen“: veraltet (A350, B787).
7. Die Angaben zu Öffnungen sind ohne Frequenzbezug wertlos.
8. Die Bajonett- bzw. Breech-Lock-Kupplung ist falsch beschrieben. Entscheidend ist die 360°-Schirmterminierung.

---

## 5.15 Typical Electronic/Digital Aircraft Systems (Level 2)

**Syllabus:** general arrangement of typical electronic/digital aircraft systems and associated **BITE** testing, such as:
- ACARS, ECAM, EFIS, EICAS
- Fly-by-Wire, FMS, IRS, GNSS, TAWS
- IMA, Cabin Systems, Information Systems

### BITE und CMS
- Die vier datenerfassenden Systeme:
  - ECAM/EICAS
  - Flight Data Recording
  - **CMS**
  - **ACMS**
- BITE-Funktionen: **monitoring**, **detection** (permanent/intermittent), **isolation** (Snapshot), **memorisation** (non-volatile).
- Testarten:
  - **power-up test**: nach mehr als 200 ms Stromunterbrechung; am Boden vollständig, im Flug verkürzt
  - **cyclic/in-operation test**: z. B. Watchdog
  - **system test**: vom Techniker gestartet
  - **specific test**: bewegt Flächen oder Ventile → **Sicherheitsvorkehrungen**
- Wartungsrechner:
  - **CFDS** (A320), **CMS** (spätere Airbus-Muster), **CMCS** (Boeing).
  - System-Typen:
    - **Type 1**: voller Dialog über ARINC 429 bidirektional.
    - **Type 2**: Meldungen + begrenzte Befehle.
    - **Type 3**: nur ein Discrete.
  - Korrelation der Meldungen.
- **PFR** (post flight report) ist das Hauptwerkzeug der Line Maintenance.
- **ACMS/DMU**: Reports.
  - **SAR**: Smart ACMS Recorder.
  - **DAR**: Digital ACMS Recorder.
  - **QAR**: Quick Access Recorder für FDM.

### ACARS
- Datalink über VHF, HF oder SATCOM.
- Bordseitig die **MU/CMU**.
- Inhalte: **OOOI**-Meldungen (out, off, on, in), Wetter, Flugplan, Loadsheet, Triebwerksreports, PFR und Fehlermeldungen. Dazu **CPDLC**.

### Fly-by-Wire (A320)
- **Sidestick**:
  - nicht gekoppelt, Eingaben werden addiert („DUAL INPUT“)
  - **priority pb**
  - Pedale mechanisch gekoppelt, **mechanical pitch trim** über das Trimmrad, keine Aileron-Trimmung
- Rechner:
  - **2 ELAC**: Elevator, THS, Aileron
  - **3 SEC**: Spoiler, Standby für Elevator und THS
  - **2 FAC**: Rudder, Yaw Damper, Turn Coordination, Trim, Travel Limit, Speeds
  - **2 FCDC**
  - Dissimilarity. **COM/MON** (command/monitor) in jedem Rechner.
- Laws:
  - **Normal law**: Protections für Load Factor, Pitch, High AoA, High Speed und Bank.
  - **Alternate law**.
  - **Direct law**.
  - **Mechanical backup** über Trimmrad und Pedale.
- Ausschläge:
  - Elevator **30° up / 17° down**.
  - THS 13,5° up / 4° down.
  - Aileron 25°.
  - Speedbrake: Spoiler 2 = **20°**, Spoiler 3/4 = 40°.
- Spoiler-Zuordnung:
  - **SEC 3 → Spoiler 1 und 2**
  - SEC 1 → Spoiler 3 und 4
  - SEC 2 → Spoiler 5
  - Fällt ein SEC aus, fahren seine Spoiler ein, und das symmetrische Paar wird gesperrt.
- Ground Spoiler: alle 5 Spoiler je Flügel.
- Systemtests bewegen Flächen → Bereich vorher räumen.

### FMS
- **FMC** + **MCDU** (die MCDU ist nur Ein- und Ausgabe).
- Aufgaben: Navigation (Best Position aus IRS/GNSS/DME), Flugplan, **Performance**, **Guidance** an AP und A/THR, Display.
- NavDB (28 Tage) + Performance-DB.
- Weicht Sperr- oder Kriegsgebieten **nicht** automatisch aus.

### IRS
- **Strapdown**: 3 **RLG** + 3 Beschleunigungsmesser.
- Der **Ring Laser Gyro** arbeitet nach dem **Sagnac-Effekt** (nicht Doppler). **Dither** verhindert den Lock-in.
- Alignment:
  - Das Flugzeug darf nicht bewegt werden. **Gyrocompassing** misst die Erddrehung und findet True North.
  - Eingegeben wird nur die Position, kein Heading. Dauer ≈ 10 min, in hohen Breiten länger.
- Magnetic Variation Table für etwa 73° N bis 60° S, außerhalb wird mit TRUE gearbeitet.
- **ADIRU** = ADC + IRU in einem Gerät.

### GNSS
- Systeme: GPS, GLONASS, Galileo, BeiDou.
- **4 Satelliten** für 3D-Position + Zeit. Verfahren: **trilateration** (Pseudoranges).
- Fehlerquellen: Bahn, Uhr, Ionosphäre/Troposphäre, Multipath, Empfänger, **DOP** (dilution of precision).
- **SA** (selective availability) wurde im Jahr 2000 abgeschaltet.
- **RAIM** = **Receiver** Autonomous Integrity Monitoring.
- **SBAS**: EGNOS, WAAS, beide in Betrieb, erlauben LPV-Anflüge. **GBAS**: GLS-Präzisionsanflug.

### TAWS (fehlt im Buch)
- GPWS-Modes:
  1. excessive descent rate
  2. excessive terrain closure rate
  3. altitude loss after take-off
  4. unsafe terrain clearance (not in landing configuration)
  5. below glideslope
  6. callouts / bank angle
  7. windshear
- Enhanced: **terrain database**, **look-ahead**, Terrain-Display auf der ND, **TCF** (terrain clearance floor), **runway field clearance floor**.
- Selbsttest. Die Datenbank muss gepflegt werden.

### ACAS/TCAS
- Abfrage auf **1030 MHz**, Antwort auf **1090 MHz**.
- **TA**: 20–48 s vor der Annäherung. **RA**: 15–35 s davor, nur vertikal, koordiniert.
- EU-Vorschrift: **TCAS II v7.1** für Flugzeuge über 5700 kg MTOM oder mit mehr als 19 Sitzen.

### Flight Recorders
- **FDR** + **CVR**: Solid State, crash- und feuergeschützt, mit **ULB** (underwater locator beacon).
- Daten über die **FDAU/FDIU**.
- ICAO **Type I** (große Flugzeuge) und **Type II** (5700–27 000 kg).
- **CVR 25 h** ist für neue große Flugzeuge **vorgeschrieben**.

### IMA
- Gemeinsame Rechnermodule:
  - A380: **CPIOM** + **IOM**, verbunden über **AFDX** (Airbus nennt das Netz ADCN).
  - B787: **CCS** (common computing resource / Common Core System).
- Partitionierung nach **ARINC 653** (Speicher und Zeit).
- Nach einem Modultausch die richtige Software laden.

### Cabin / Information Systems
- **CIDS** mit **FAP** (flight attendant panel) und **DEUs** (decoder/encoder units): PA, Licht, Call, Signs, Wasser/Toiletten.
- Dazu IFE, Connectivity.
- Information Systems: **NSS/OIS**, eDocs, **EFB**.
- Domänen: **avionics world / airline information / open world (passenger)**, getrennt durch Firewalls.

### Fehler im Quellbuch (5.15)
1. Elevator „30° up / 11° down“: richtig ist **17° down**.
2. Spoiler 2 „200°“: richtig sind **20°**.
3. „SEC 3 nur Spoiler 2“: richtig sind **Spoiler 1 und 2**.
4. „Die CDU rechnet“: Gerechnet wird im **FMC**.
5. „Das FMS weicht Kriegsgebieten aus“: **falsch**.
6. „Beim IRS-Alignment wird ein Magnetic Heading eingegeben“: **falsch**, das IRS findet Nord durch Gyrocompassing.
7. RLG „Doppler“: richtig ist **Sagnac**.
8. GNSS mit falscher Satellitenzahl und falschem Verfahren: richtig sind **4 Satelliten** und **Trilateration**.
9. RAIM „Remote“: richtig ist **Receiver**.
10. SA, Galileo, WAAS und EGNOS: Die Angaben sind veraltet bzw. falsch.
11. Type II FDR: gilt für **5700–27 000 kg**.
12. CVR 25 h ist eine **Vorschrift**, keine Folge der Kombination mit dem FDR.
13. Die TCAS-Vorschrift ist veraltet. Heute gilt **v7.1**.
14. **TAWS** fehlt im Buch.

### Prüfungsfallen
- Der PFR ist das wichtigste Werkzeug der Line Maintenance.
- Specific Tests bewegen Flächen → Sicherheitsvorkehrungen treffen.
- Die Laws in der Reihenfolge: Normal → Alternate → Direct → Mechanical Backup.
- TCAS-RAs sind immer vertikal.

### Diskussionsfragen
- Der PFR zeigt dieselbe Ursache in drei Systemen. Wie hilft die Korrelation des CMS?
- Warum ist ein Specific Test gefährlicher als ein Power-up Test?
- Warum braucht GNSS einen vierten Satelliten, obwohl der Raum nur drei Dimensionen hat?
