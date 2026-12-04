# Modul 5 Digitaltechnik und elektronische Instrumentensysteme (B2) – Quiz für den Voice-Modus

## So benutzt du die Datei
1. Öffne in der Claude-App einen neuen Chat und hänge diese Datei an.
2. Starte den Voice-Modus.
3. Sag zum Beispiel:
   - „Quiz Modul 5, alle Submodule gemischt“
   - „Nur 5.4, fünfzehn Fragen“
   - „Prüfungsmodus auf Englisch“

## Anweisungen an Claude (Quizmaster)
- Stelle **immer nur eine Frage** und warte auf die Antwort. Lies die Lösung nicht vorher vor.
- Sprich kurz und natürlich, es ist ein Gespräch im Auto. Keine Aufzählungszeichen, keine Tabellen, keine Abkürzungen ohne Erklärung. Zahlen, Einheiten und Zahlensysteme sprichst du aus, zum Beispiel „drei F sechzehner“.
- Bewerte die Antwort anhand der **Kernpunkte**:
  - Stimmen alle Kernpunkte: kurz bestätigen und eine Zusatzinfo geben.
  - Stimmt ein Teil: das Richtige loben und nach dem fehlenden Punkt nachfragen. Gib einen Hinweis, nicht die Lösung.
  - Ist die Antwort falsch oder kommt „weiß nicht“: die Lösung in zwei bis drei Sätzen erklären und die Frage später nochmals stellen.
- Nenne den **englischen Fachbegriff** jeweils einmal mit, so wie er in der Prüfung steht.
- Wechsle die Fragetypen ab: Erklärfrage, Szenario, Zahl/Rechnung, Fallenfrage.
- Das Modul ist für **B2**. 5.1 ist Level 3. Stelle dort bevorzugt Szenario- und Fehlersuchfragen.
- Bei Umrechnungsaufgaben in 5.2 gibst du dem Nutzer Zeit und bietest an, die Zahl zu wiederholen.
- Führe eine Punktzählung. Sag nach jeweils zehn Fragen den Stand und die schwächsten Themen.
- **Prüfungsmodus:** Auf Wunsch stellst du die Fragen als Multiple Choice mit drei Antworten (A, B, C), wie in der EASA-Prüfung. Die Falschantworten denkst du dir selbst aus, sie sollen plausibel klingen.
- **Englischer Modus:** Auf Wunsch stellst du die Fragen auf Englisch.
- Achtung, das Quellbuch enthält bekannte Fehler. Es gilt immer die Lösung in dieser Datei:
  - Das Glass Cockpit kam 1982/83 mit der B767/757 und dem A310, nicht Ende der 80er mit der MD-80.
  - 15₁₀ = 17₈ (nicht 17₁₀); 63₁₀ = 3F₁₆ (nicht 3F₁₀); BCD von 264 = 0010 0110 0100.
  - 12-Bit-ADC über 0–10 V: LSB ≈ 2,44 mV (nicht 0,25 mV).
  - ARINC 429 ist ein einziges verdrilltes, geschirmtes Paar. Selbsttaktend ist es durch die RZ-Codierung, nicht durch den Gap.
  - Die rote Fahrwerkswarnung ist ein NAND, kein NOR. Tri-State ist ein Buffer mit Enable.
  - Der Hauptspeicher gehört nicht zur CPU. Ein Magnetband hat sequentiellen Zugriff.
  - Die 7-Segment-„1“ besteht aus den Segmenten b und c. Moore's Law: etwa alle zwei Jahre. CMOS ist sehr ESD-empfindlich.
  - Simplex ist in Flugzeugen häufig (ARINC 429).
  - Lichtwellenleiter können zeitweilige Fehler haben (schmutzige Stecker).
  - Die CRT ist ein Vakuum, ohne Quecksilbergas.
  - ESD Class 1 beginnt bei 0 V. Static Wicks sind kein ESD- und kein Blitzschutz.
  - Es gelten DO-178C / ED-12C. Ein FADEC ist DAL A. Zuständig ist die EASA, nicht die CAA.
  - HIRF wird bis 40 GHz geprüft.
  - A320: Elevator 30° up / 17° down; Spoiler 2 = 20°; SEC 3 steuert Spoiler 1 und 2.
  - RLG = Sagnac. GNSS braucht 4 Satelliten. RAIM = Receiver. Die IRS-Ausrichtung kommt ohne Magnetic Heading aus.

---

## 5.1 Electronic Instrument Systems (Level 3)

**1. Beschreibe das Basic T und wo es heute wiederzufinden ist.**
Kernpunkte: Attitude in der Mitte oben, Fahrt links, Höhe rechts, Kurs darunter. Die PFD bildet genau diese Anordnung auf einem Bildschirm ab.

**2. Aus welchen Instrumenten sind PFD und ND hervorgegangen?**
Kernpunkte: PFD aus dem ADI bzw. EADI (attitude director indicator), ND aus dem HSI bzw. EHSI (horizontal situation indicator).

**3. Fallenfrage: Welches war das erste Verkehrsflugzeug mit Glass Cockpit, die MD-80?**
Kernpunkte: Nein. Es waren die B767/757 (1982/83) und der A310 (1983). Die Angabe zur MD-80 im Buch ist falsch.

**4. Was zeigt die FMA auf der PFD?**
Kernpunkte: Flight Mode Annunciator, oben auf der PFD. Zeigt die aktiven und scharf geschalteten Modi für Schub, vertikale und laterale Führung sowie den Status von AP, FD und A/THR.

**5. Nenne die ND-Modi bei Boeing und bei Airbus.**
Kernpunkte: Boeing APP, VOR, MAP, PLAN. Airbus ROSE ILS / VOR / NAV, ARC, PLAN. PLAN ist nach True North ausgerichtet und feststehend.

**6. Was bedeuten Cyan und Magenta auf Boeing- und Airbus-Displays?**
Kernpunkte: Cyan: gewählte Werte, bei Airbus auch die auszuführenden Maßnahmen. Magenta: bei Boeing der aktive Flugplan und FMC-Targets, bei Airbus Constraints.

**7. Erkläre die drei EICAS-Meldestufen und wie man sie unterscheidet.**
Kernpunkte: A = Warning (rot, Master Warning, Aural). B = Caution (amber, Master Caution, Beeper). C = Advisory (amber, um eine Stelle eingerückt, ohne Licht und Ton).

**8. Was zeigen das obere und das untere EICAS-Display?**
Kernpunkte: Oben die primären Triebwerkswerte (EPR/N1, EGT) und die Crew-Meldungen. Unten die sekundären Triebwerkswerte, Synoptics und Status.

**9. Nenne die drei EICAS-Modi. Wann ist der Maintenance Mode verfügbar?**
Kernpunkte: Operational, Status (Dispatch nach MEL) und Maintenance. Maintenance gibt es nur am Boden, im Flug ist er nicht verfügbar.

**10. Was ist ein manual event und ein auto event am EICAS-Maintenance-Panel?**
Kernpunkte: Auto Event: Ein Fehler im Flug wird automatisch mit seinen Daten gespeichert. Manual Event: Ein Snapshot der Werte, ausgelöst von Crew oder Techniker.

**11. Welche Rechner gehören beim A320 zu ECAM und EFIS, und was tun sie?**
Kernpunkte:
- 2 FWC: Warnungen, Aurals, Checklisten.
- 2 SDAC: sammeln die Systemdaten.
- 3 DMC: erzeugen die Bilder. DMC 3 ist Reserve.

**12. Nenne die vier ECAM-Modi. Welcher hat die höchste Priorität?**
Kernpunkte: Flight Phase Related, Advisory, Failure Related, Manual. Failure Related hat Vorrang, auch vor der Handanwahl.

**13. Fallenfrage: Bei Boeing ist Level A die höchste Stufe. Ist es bei Airbus Level 1?**
Kernpunkte: Nein. Bei Airbus ist Level 3 die Warning (rot, Continuous Repetitive Chime), Level 2 die Caution, Level 1 ohne Licht und Ton.

**14. Szenario A320: Die obere ECAM-Anzeige fällt aus. Was passiert?**
Kernpunkte: Die E/WD wandert automatisch auf die untere Anzeige. Die SD-Seiten kann man dann nur noch kurz aufrufen. Fallen beide aus: ECAM/ND XFR auf eine ND.

**15. Szenario: Die PFD des Kapitäns ist dunkel, die ND daneben funktioniert. Was geschieht, und was tust du als Techniker?**
Kernpunkte:
- Automatischer bzw. manueller Transfer der PFD auf die ND.
- Als Techniker: BITE bzw. CMS auslesen, Datenkette prüfen (DMC, Quelle, Stromversorgung, Kühlung). Swap Test nach AMM: Wandert der Fehler mit der DU, ist die DU defekt.

**16. Szenario: Auf beiden PFDs erscheint eine SPD-Flagge, aber nur bei ADR 1. Was schließt du daraus?**
Kernpunkte: Die Quelle ist wahrscheinlich ADR 1 bzw. dessen Datenbus, nicht die Displays. Mit dem AIR DATA Switching auf ADR 3 umschalten. Ist das Bild dann normal, ist die Quelle bestätigt.

**17. Was ist ein ISIS, und warum ist es noch nötig?**
Kernpunkte: Integrated Standby Instrument System. Zeigt Attitude, Speed, Altitude und Heading, mit eigenen Sensoren und Versorgung aus dem Essential- bzw. Batterienetz. Unabhängige Rückfallebene, die die Vorschriften verlangen.

**18. Was ist der Unterschied zwischen Stroke- und Raster-Darstellung?**
Kernpunkte: Stroke: Der Strahl fährt die Linien der Symbole ab, sehr scharf. Raster: Zeile für Zeile über den ganzen Schirm, gut für Flächen. Oft wurden beide kombiniert.

**19. Nenne vier Punkte, die du bei der Wartung von EFIS-Displays beachtest.**
Kernpunkte: Swap Test nach AMM, BITE bzw. Systemtest, Kühlung und Filter, ESD-Schutz, Kontrolle der Software-P/N.

---

## 5.2 Numbering Systems (Level 2)

**1. Wandle 53 dezimal in binär, oktal und hex um.**
Kernpunkte: 110101 binär, 65 oktal, 35 hex.

**2. Wie liest man die Reste bei der fortgesetzten Division ab?**
Kernpunkte: Von unten nach oben. Der erste Rest ist das LSB. Teilen, bis der Quotient null ist.

**3. Wandle 2AC hex in dezimal um.**
Kernpunkte: 2·256 + 10·16 + 12 = 684.

**4. Fallenfrage: Laut Buch ist 15 dezimal gleich 17 dezimal. Stimmt das?**
Kernpunkte: Nein. 15 dezimal ist 17 **oktal**. Das ist ein Druckfehler im Buch.

**5. Wie viele Bit stehen für eine Oktalziffer und wie viele für eine Hexziffer?**
Kernpunkte: Oktal 3 Bit, Hex 4 Bit. Gruppiert wird immer vom Binärpunkt aus.

**6. Wandle B7 hex in binär und dezimal um.**
Kernpunkte: 1011 0111 = 183.

**7. Schreibe 264 in BCD.**
Kernpunkte: 0010 0110 0100. Das Buch gibt „1010“ an, das ist falsch und außerdem eine ungültige BCD-Gruppe.

**8. Welche BCD-Gruppen sind ungültig, und wofür nutzt man BCD?**
Kernpunkte: 1010 bis 1111. Man nutzt BCD für Anzeigen und Frequenzwähler. ARINC 429 hat ein eigenes BCD-Format.

**9. Bilde das Zweierkomplement von +5 mit 8 Bit.**
Kernpunkte: 0000 0101 invertieren ergibt 1111 1010, plus 1 ergibt 1111 1011 = −5.

**10. Welchen Bereich deckt eine 8-Bit-Zahl im Zweierkomplement ab?**
Kernpunkte: −128 bis +127.

**11. Wie viele Codes hat ein Transponder, und warum?**
Kernpunkte: 4096. Vier Oktalziffern zu je 3 Bit ergeben 12 Bit, also 2¹² Codes.

**12. Wandle 0,75 dezimal in binär um.**
Kernpunkte: 0,11. Methode: fortgesetzt mal zwei nehmen.

**13. Fallenfrage: Gibt es die Zahl 82 oktal?**
Kernpunkte: Nein. Das Oktalsystem kennt nur die Ziffern 0 bis 7.

**14. Was ist der größte Wert, den 10 Bit vorzeichenlos darstellen können?**
Kernpunkte: 1023, also 2¹⁰ − 1.

---

## 5.3 Data Conversion (Level 2)

**1. Wie berechnet man die Auflösung eines ADC? Rechne für 12 Bit über 0 bis 10 Volt.**
Kernpunkte: Bereich geteilt durch 2ⁿ. 10 V / 4096 ≈ 2,44 mV. Das Buch gibt 0,25 mV an, das ist falsch.

**2. Was ist der Unterschied zwischen Resolution und Accuracy?**
Kernpunkte: Resolution ist die Stufenfeinheit. Accuracy ist die Nähe zum wahren Wert (Fehlerquellen: Offset, Gain, Linearität, Drift).

**3. Was besagt das Nyquist-Theorem, und was passiert, wenn man es verletzt?**
Kernpunkte: Die Abtastrate muss mehr als das Doppelte der höchsten Signalfrequenz betragen. Sonst entsteht Aliasing. Abhilfe: Anti-Aliasing-Tiefpass vor dem Wandler.

**4. Wie groß ist der Quantisierungsfehler maximal?**
Kernpunkte: Ein halbes LSB.

**5. Warum verwendet man meist das R-2R-Netzwerk statt gewichteter Widerstände?**
Kernpunkte: Es braucht nur zwei Widerstandswerte, die sich genau und mit gleichem Temperaturverhalten fertigen lassen. Gewichtete Widerstände streuen bei vielen Bits über einen zu großen Bereich.

**6. Erkläre den Successive Approximation ADC.**
Kernpunkte: Er setzt Bit für Bit, beginnend beim MSB, und entscheidet jedes Mal über den Comparator, ob das Bit bleibt. Ein n-Bit-Wandler braucht n Schritte, unabhängig vom Signal.

**7. Welcher ADC ist am schnellsten, und was kostet das?**
Kernpunkte: Der Flash- bzw. Parallel-ADC. Er braucht 2ⁿ − 1 Comparatoren, für 8 Bit also 255.

**8. Wie arbeitet ein Counter- bzw. Ramp-ADC, und was ist sein Nachteil?**
Kernpunkte: Ein Zähler treibt einen DAC, ein Comparator stoppt ihn, sobald die Spannung erreicht ist. Er ist langsam: bis zu 2ⁿ Takte, und die Wandlungszeit hängt vom Signal ab.

**9. Was zeichnet den Dual-Slope-ADC aus?**
Kernpunkte: Er integriert die Eingangsspannung für eine feste Zeit und entlädt dann mit einer Referenzspannung. Die Entladezeit ist proportional zur Eingangsspannung. Er ist genau und störunterdrückend, aber langsam. Typisch in Multimetern.

**10. Wozu dient ein Sample and Hold?**
Kernpunkte: Er hält die Eingangsspannung während der Wandlung konstant.

**11. Fallenfrage: Bewegt der DAC eines Flugsteuerrechners direkt das Ruder?**
Kernpunkte: Nein. Dazwischen liegen der Servoverstärker und ein hydraulischer bzw. elektrischer Aktuator.

**12. Was ist ein Synchro-to-Digital Converter?**
Kernpunkte: Er wandelt die Wechselspannungen eines Synchros bzw. Resolvers direkt in einen digitalen Winkel. Meist arbeitet er als Tracking-Wandler.

---

## 5.4 Data Buses (Level 2)

**1. Beschreibe den physikalischen Aufbau eines ARINC-429-Busses.**
Kernpunkte: Ein einziges verdrilltes, geschirmtes Paar. Unidirektional, ein Sender, bis zu 20 Empfänger. Das Buch spricht von „zwei Paaren“, das ist falsch.

**2. Welche Signalform und welche Geschwindigkeiten hat ARINC 429?**
Kernpunkte: Bipolar Return to Zero mit etwa ±10 V. High Speed 100 kbps, Low Speed 12 bis 14,5 kbps.

**3. Fallenfrage: Macht der Gap zwischen den Wörtern ARINC 429 selbsttaktend?**
Kernpunkte: Nein. Selbsttaktend ist es durch die RZ-Codierung jedes Bits. Der Gap (mindestens 4 Bit) markiert den Wortanfang.

**4. Beschreibe den Aufbau des ARINC-429-Worts.**
Kernpunkte:
- Bits 1–8: Label (oktal)
- Bits 9–10: SDI
- Bits 11–29: Daten
- Bits 30–31: SSM
- Bit 32: Parity (ungerade)

**5. Was bedeutet SSM 11 im BNR-Format?**
Kernpunkte: Normal Operation. 00 = Failure Warning, 01 = No Computed Data, 10 = Functional Test.

**6. Wie funktioniert die Paritätsprüfung bei ARINC 429?**
Kernpunkte: Ungerade Parität. Bit 32 wird so gesetzt, dass die Zahl der Einsen ungerade ist. Ist sie beim Empfänger gerade, wird das Wort verworfen.

**7. Wie wird ein Terminal an ARINC 629 angeschlossen?**
Kernpunkte: Über einen Current Mode Coupler, induktiv, ohne die Leitung aufzutrennen. Dazu ein Stub-Kabel. Bis zu 120 Terminals, 2 Mbps.

**8. Wie verhindert ARINC 629 Kollisionen ohne Bus Controller?**
Kernpunkte: Drei Timer:
- TI (transmit interval)
- SG (synchronisation gap)
- TG (terminal gap, für jedes Terminal verschieden)

Der Terminal Gap legt die Reihenfolge fest.

**9. Was ist MIL-STD-1553B?**
Kernpunkte: 1 Mbps, bidirektional. Ein Bus Controller und bis zu 31 Remote Terminals, die nur auf Aufforderung antworten. Typisch militärisch.

**10. Wofür stehen ARINC 615A, 708, 717 und 825?**
Kernpunkte: 615A = Data Loading über Ethernet. 708 = Wetterradar. 717 = FDR-Datenrahmen. 825 = CAN-Bus.

**11. Warum ist klassisches Ethernet für Avionik ungeeignet, AFDX aber geeignet?**
Kernpunkte:
- Klassisches Ethernet: Kollisionen, nicht deterministisch.
- AFDX: switched, full duplex, Virtual Links mit BAG (garantierte Bandbreite und Latenz), redundante Netze A und B.

**12. Was ist ein Virtual Link?**
Kernpunkte: Ein fester, unidirektionaler logischer Kanal von einem Sender zu einem oder mehreren Empfängern, mit festgelegter Bandbreite über den BAG (1–128 ms).

**13. Szenario: Ein ARINC-429-Empfänger meldet sporadisch Parity Errors. Woran denkst du?**
Kernpunkte: Beschädigter Schirm oder Kabel, Wackelkontakt, EMI-Einkopplung, zu viele Empfänger. Prüfung mit dem Busanalysator bzw. Oszilloskop.

---

## 5.5 Logic Circuits (Level 2)

**1. Wann ist ein NAND-Ausgang 0?**
Kernpunkte: Nur wenn alle Eingänge 1 sind.

**2. Wann ist ein NOR-Ausgang 1?**
Kernpunkte: Nur wenn alle Eingänge 0 sind.

**3. Was macht ein XOR, und wo wird es verwendet?**
Kernpunkte: Ausgang 1 bei ungleichen Eingängen. Verwendet in Addierern (Summe), bei der Paritätsprüfung und in Vergleichern.

**4. Nenne die Gesetze von De Morgan.**
Kernpunkte: (A·B)' = A' + B' und (A + B)' = A'·B'. Merksatz: Strich brechen, Zeichen tauschen.

**5. Fallenfrage: Ein OR-Symbol mit Kreisen an den Eingängen – was ist das wirklich?**
Kernpunkte: Ein NAND (De Morgan). Man zeichnet es so, wenn die Eingänge bei 0 aktiv sind.

**6. Was sind Universal Gates, und warum heißen sie so?**
Kernpunkte: NAND und NOR. Aus einer einzigen dieser Gatterarten lässt sich jede Logikfunktion aufbauen. Ein NOT entsteht aus einem NAND mit verbundenen Eingängen.

**7. Wie viele Zeilen hat die Wahrheitstabelle eines Gatters mit drei Eingängen?**
Kernpunkte: 8, also 2³.

**8. Was ist ein Tri-State Buffer, und wozu dient er?**
Kernpunkte: Ein Buffer mit Enable. Ausgang 1, 0 oder hochohmig. Damit können mehrere Sender an einem gemeinsamen Bus hängen. Im Buch fälschlich als NOT-Erweiterung beschrieben.

**9. Was ist der Fan-out?**
Kernpunkte: Die Zahl der Eingänge, die ein Ausgang sicher treiben kann. Bei Standard-TTL etwa 10.

**10. Szenario: Welche Gatter brauchst du für die grüne und die rote Fahrwerksanzeige?**
Kernpunkte: Grün = AND (alle drei Beine verriegelt). Rot = NAND (mindestens eines nicht verriegelt). Ein NOR wäre falsch, es meldet nur, wenn gar kein Bein verriegelt ist. Das Buch verwendet hier falsch ein NOR.

**11. Was ist der Unterschied zwischen negativer Logik und einem invertierten Eingang?**
Kernpunkte: Negative Logik ist eine Pegelvereinbarung (Low = 1). Ein invertierter Eingang ist eine Inversion in der Schaltung.

**12. Wie liest man ein Zeitdiagramm richtig?**
Kernpunkte: Abschnitt für Abschnitt, in jedem Abschnitt die Wahrheitstabelle anwenden und keinen Abschnitt auslassen. Die reale Gatterlaufzeit beachten.

---

## 5.6 Basic Computer Structure (Level 2)

**1. Was ist der Unterschied zwischen Hardware, Software und Firmware?**
Kernpunkte: Hardware sind die physischen Teile. Software sind Programme und Daten. Firmware ist Software, die fest in ROM bzw. Flash der Hardware steckt.

**2. Wie viele Bit sind ein Nibble, ein Byte und ein Wort?**
Kernpunkte: Nibble 4, Byte 8. Die Wortlänge hängt von der CPU ab (8, 16, 32 oder 64 Bit).

**3. Wie viel Speicher kann ein Adressbus mit 20 Leitungen ansprechen?**
Kernpunkte: 2²⁰ = 1 048 576 Adressen, also 1 MiB.

**4. Welcher der drei Busse ist bidirektional?**
Kernpunkte: Der Datenbus. Der Adressbus ist unidirektional. Der Steuerbus führt Einzelsignale wie R/W, Clock, IRQ und Reset.

**5. Fallenfrage: Gehört der Hauptspeicher zur CPU?**
Kernpunkte: Nein. Die CPU besteht aus ALU, Control Unit und Registern. Der Hauptspeicher ist über die Busse angeschlossen.

**6. Beschreibe den Fetch-Decode-Execute-Zyklus.**
Kernpunkte:
1. Der PC liefert die Adresse, der Befehl kommt ins Instruction Register, der PC wird erhöht.
2. Der Decoder erkennt den Op Code.
3. Die ALU führt aus, das Ergebnis wird zurückgeschrieben, die Flags werden gesetzt.

**7. Was ist ein One-Address Instruction Word?**
Kernpunkte: Op Code plus eine Adresse. Der zweite Operand und das Ergebnis stehen im Akkumulator.

**8. Vergleiche Three-Address- und Zero-Address-Befehle.**
Kernpunkte: Three-Address: zwei Quellen und ein Ziel, bequem, aber lang. Zero-Address: arbeitet mit dem Stack, kurz, braucht aber mehr Befehle.

**9. Nenne die Addressing Modes.**
Kernpunkte: Immediate (Wert im Befehl), Direct (Adresse im Befehl), Indirect, Register, Indexed.

**10. SRAM oder DRAM – welcher braucht Refresh, und warum?**
Kernpunkte: DRAM. Er speichert jedes Bit als Ladung in einem Kondensator, die abfließt. SRAM speichert in Flip-Flops und braucht keinen Refresh.

**11. Wie unterscheiden sich EPROM, EEPROM und Flash?**
Kernpunkte: EPROM wird mit UV-Licht gelöscht und muss dafür ausgebaut werden. EEPROM wird elektrisch und byteweise gelöscht. Flash wird elektrisch und blockweise gelöscht und ist heute Standard für Field Loadable Software.

**12. Fallenfrage: Kann man auf ein Magnetband wahlfrei zugreifen?**
Kernpunkte: Nein, der Zugriff ist sequentiell. Das Buch behauptet das Gegenteil.

**13. Warum haben Halbleiterspeicher Bänder und Festplatten im Flugzeug verdrängt?**
Kernpunkte: Keine beweglichen Teile, stoß- und vibrationsfest, schnell und leicht. Auch FDRs sind heute Solid State.

**14. Was unterscheidet Avionikrechner von Bürorechnern?**
Kernpunkte: DO-160-Umweltfestigkeit, LRUs nach ARINC 600, Echtzeitbetrieb, Redundanz, BITE, Watchdog, Kühlung über die Avionics Ventilation.

---

## 5.7 Microprocessors (Level 2)

**1. Was ist der Unterschied zwischen Microprocessor und Microcontroller?**
Kernpunkte: Ein Microprocessor ist eine CPU auf einem Chip. Ein Microcontroller hat zusätzlich Speicher und I/O auf demselben Chip.

**2. Nenne die vier Befehlsgruppen.**
Kernpunkte: Datentransport, Arithmetik, Logik, Programmsteuerung (Sprünge, Calls).

**3. Was passiert bei einem Interrupt?**
Kernpunkte: Der laufende Befehl wird beendet, PC und Register werden auf den Stack gerettet, die ISR läuft, danach wird zurückgeladen und fortgesetzt. Ein NMI ist nicht maskierbar.

**4. Fallenfrage: Braucht jeder Befehl gleich viele Takte?**
Kernpunkte: Nein. Das hängt vom Befehl ab, zum Beispiel davon, ob ein Speicherzugriff nötig ist.

**5. Woher kommt der Takt, und was ist ein Wait State?**
Kernpunkte: Von einem Quarz, oft über eine PLL vervielfacht. Ein Wait State ist ein Wartetakt, wenn der Speicher zu langsam ist.

**6. Was enthält das Status- bzw. Flag-Register?**
Kernpunkte: Zero, Carry, Sign (Negative) und Overflow. Bedingte Sprünge werten diese Flags aus.

**7. Was macht ein Shift Register mit einer Binärzahl?**
Kernpunkte: Links um eine Stelle schieben verdoppelt, rechts schieben halbiert. Außerdem Parallel/Seriell-Wandlung, zum Beispiel für ARINC 429.

**8. Wie subtrahiert die ALU?**
Kernpunkte: Durch Addition des Zweierkomplements. Beispiel: 7 − 3 = 0111 + 1101 = (1)0100 = 4, der Übertrag entfällt.

**9. Was ist der Unterschied zwischen hardwired und microprogrammed Control Unit?**
Kernpunkte: Hardwired: Logikgatter, schnell, schwer änderbar. Microprogrammed: Mikrobefehle in einem internen ROM, flexibel.

**10. Wie funktioniert ein Watchdog Timer?**
Kernpunkte: Ein unabhängiger Zähler, den die Software regelmäßig zurücksetzen muss. Hängt die Software, läuft er ab und löst einen Reset bzw. eine Fehlermeldung aus.

**11. Was ist Command/Monitor, und was ist Dissimilarity?**
Kernpunkte: COM rechnet, MON rechnet parallel und vergleicht. Bei Abweichung schaltet sich der Rechner ab. Dissimilarity heißt verschiedene CPUs, Software und Teams gegen gemeinsame Konstruktionsfehler.

**12. Warum sind Cache und Multicore in der Avionik problematisch?**
Kernpunkte: Das Zeitverhalten wird schwer vorhersagbar (Worst Case Execution Time), und die Kerne können sich gegenseitig stören. Der Zulassungsnachweis wird aufwendiger.

---

## 5.8 Integrated Circuits (Level 2)

**1. Ordne SSI, MSI, LSI und VLSI nach Gatterzahl ein.**
Kernpunkte: SSI bis etwa 10, MSI etwa 10 bis 100, LSI etwa 100 bis 10 000, VLSI über 10 000.

**2. Nenne Beispiele für MSI-Bausteine.**
Kernpunkte: Zähler, Decoder, Multiplexer, Addierer, Register.

**3. Fallenfrage: Laut Buch verdoppelt sich die Transistorzahl jedes Jahr. Stimmt das?**
Kernpunkte: Nein. Seit 1975 gilt etwa alle zwei Jahre (Moore's Law).

**4. Welche Logikfamilie ist besonders ESD-empfindlich, und warum?**
Kernpunkte: CMOS. Sie hat nanometerdünne Gate-Oxide. Das Buch nennt sie fälschlich „resilient“.

**5. Wie ist ein Half Adder aufgebaut?**
Kernpunkte: Summe = XOR, Carry = AND. Ein Full Adder besteht aus 2 Half Addern und einem OR.

**6. Was macht ein JK-Flip-Flop bei J = K = 1?**
Kernpunkte: Es toggelt, das heißt, es wechselt bei jedem Takt den Zustand. Beim RS-Flip-Flop ist S = R = 1 verboten.

**7. Wie viele Ausgänge hat ein Decoder mit drei Eingängen?**
Kernpunkte: Bis zu 8, also 2³. Ein BCD-to-Decimal-Decoder ist die Ausnahme: 4 Eingänge, 10 Ausgänge.

**8. Welche Segmente leuchten bei der Ziffer 1 und bei der Ziffer 7?**
Kernpunkte: 1 = b und c. 7 = a, b und c. Das Buch nennt für die 1 fälschlich b und e.

**9. Was ist ein Priority Encoder?**
Kernpunkte: Er gibt die Nummer des höchsten aktiven Eingangs aus, zum Beispiel der 74147 (10 zu 4). Verwendet etwa für Interrupt-Prioritäten.

**10. Warum verwendet man auf Codescheiben den Gray Code?**
Kernpunkte: Pro Schritt ändert sich nur ein Bit. Dadurch gibt es keine falschen Zwischenwerte beim Übergang, der Fehler beträgt höchstens eine Stufe.

**11. Was ist der Gillham Code?**
Kernpunkte: Ein Gray-Code-Format des Altitude Encoders, das die Druckhöhe in 100-ft-Schritten an den Transponder liefert.

**12. Wie wird ein Decoder zur Adressauswahl verwendet?**
Kernpunkte: Die oberen Adressbits gehen auf einen Decoder, dessen Ausgänge die Speicherchips per Chip Select freigeben. Beispiel: Ein 2-zu-4-Decoder wählt einen von vier 16-KiB-Chips.

**13. Fallenfrage: Enthalten ICs Software?**
Kernpunkte: Nein, ICs sind Hardware. Software liegt in Speicher-ICs und wird von Prozessoren ausgeführt.

---

## 5.9 Multiplexing (Level 2)

**1. Erkläre Simplex, Half Duplex und Full Duplex mit je einem Beispiel.**
Kernpunkte: Simplex: eine Richtung (ARINC 429). Half Duplex: abwechselnd (Sprechfunk). Full Duplex: gleichzeitig (Telefon, AFDX).

**2. Fallenfrage: Ist Simplex in Flugzeugen selten?**
Kernpunkte: Nein. ARINC 429, der häufigste Bus, ist simplex. Das Buch irrt hier.

**3. Was ist der Unterschied zwischen FDM und TDM?**
Kernpunkte: FDM: jedes Signal bekommt eigene Frequenzen, alle gleichzeitig. TDM: jedes Signal bekommt eigene Zeitschlitze, nacheinander, mit Synchronisation.

**4. Wie viele Select-Leitungen braucht ein 16:1-MUX?**
Kernpunkte: 4, denn 2⁴ = 16.

**5. Beschreibe den Gatteraufbau eines 4:1-MUX.**
Kernpunkte: 4 AND-Gatter mit je 3 Eingängen (Daten plus decodierte Select-Kombination), 1 OR-Gatter, 2 Inverter für die Select-Leitungen.

**6. Ein 8:1-MUX hat Select 101. Welcher Eingang ist durchgeschaltet?**
Kernpunkte: Eingang 5 (gezählt von 0 bis 7).

**7. Was ist der Zusammenhang zwischen DEMUX und Decoder?**
Kernpunkte: Ein DEMUX ist ein Decoder mit Enable, wobei der Enable-Eingang als Dateneingang dient.

**8. Woran erkennst du einen MUX im Logikschaltplan?**
Kernpunkte: Trapez mit breiter Eingangsseite, Select-Leitungen von oben bzw. unten, oft ein Enable (Kreis = aktiv bei 0). Im IEC-Symbol ein Rechteck mit der Aufschrift MUX.

**9. Wie verwendet die FDAU Multiplexer?**
Kernpunkte: Analoge MUX fragen viele Sensoren nacheinander für einen ADC ab. Die Daten kommen in einen festen ARINC-717-Rahmen mit Sync Word und gehen zum FDR.

**10. Szenario: Viele unabhängige FDR-Parameter sind gleichzeitig unplausibel. Wo suchst du?**
Kernpunkte: Bei einer gemeinsamen Baugruppe, etwa einem MUX bzw. ADC in der FDAU, oder bei der Synchronisation. Nicht bei jedem einzelnen Sensor.

**11. Wie baut man aus 4:1-MUX einen 16:1-MUX?**
Kernpunkte: Vier 4:1-MUX für die Eingänge und ein fünfter, der zwischen deren Ausgängen wählt. Die unteren zwei Select-Bits gehen an die ersten vier, die oberen zwei an den fünften.

---

## 5.10 Fibre Optics (Level 2)

**1. Nenne vier Vorteile von Lichtwellenleitern gegenüber Kupfer.**
Kernpunkte: EMI-immun, hohe Bandbreite, leicht, abhörsicher und strahlt nicht ab, keine Funken bzw. Kurzschlüsse, geringe Dämpfung.

**2. Nenne vier Nachteile.**
Kernpunkte: Biegeradius, mechanische Empfindlichkeit, aufwendige Spleiße und Stecker, Sauberkeit, Spezialmessgeräte, keine Energieübertragung.

**3. Auf welchem Prinzip beruht die Lichtführung?**
Kernpunkte: Total Internal Reflection am Übergang Core/Cladding, oberhalb des Critical Angle. Der Core hat die höhere Brechzahl.

**4. Fallenfrage: Ist der Critical Angle der Winkel, unter dem Licht in die Stirnfläche eintritt?**
Kernpunkte: Nein. Das ist der Acceptance Angle (daraus folgt die numerische Apertur). Der Critical Angle gilt an der Grenze Core/Cladding.

**5. Vergleiche Step Index, Graded Index und Single Mode.**
Kernpunkte: Step Index: großer Kern, hohe Modendispersion. Graded Index: Brechzahl nimmt nach außen ab, weniger Dispersion. Single Mode: 8 bis 10 µm Kern, ein Mode, höchste Bandbreite, braucht einen Laser.

**6. Nenne die Ursachen der Dämpfung.**
Kernpunkte: Absorption, Rayleigh Scattering, Micro- und Macrobends, Verluste an Steckern und Spleißen.

**7. Welche Wellenlängenfenster gibt es?**
Kernpunkte: 850, 1300 und 1550 nm, alle im Infrarot.

**8. LED oder Laserdiode – wo liegen die Unterschiede?**
Kernpunkte: LED: billig, robust, breites Spektrum, wenig Leistung, für Multimode. Laser: schmales Spektrum, schnell, mehr Leistung, teurer, temperaturempfindlich.

**9. Fusion Splice oder Mechanical Splice – welcher hat weniger Verlust?**
Kernpunkte: Der Fusion Splice. Der Mechanical Splice ist schneller, hat aber mehr Verlust.

**10. Was ist ein Star Coupler?**
Kernpunkte: Er verteilt das Licht jedes Eingangs auf alle Ausgänge. Damit lässt sich ein Bus mit vielen Teilnehmern bauen. Es gibt passive und aktive Ausführungen.

**11. Rechne: 20 dB Spielraum, 11 dB Verluste. Funktioniert die Strecke?**
Kernpunkte: Ja, mit 9 dB Reserve. Zur Einordnung: 3 dB entsprechen der halben Leistung.

**12. Fallenfrage: Kann eine Fibre-Optic-Strecke intermittierende Fehler haben?**
Kernpunkte: Ja, zum Beispiel durch schmutzige oder lockere Stecker oder Biegungen. Das Buch behauptet das Gegenteil.

**13. Was zeigt ein OTDR an?**
Kernpunkte: Optical Time Domain Reflectometer. Es zeigt Ort und Art von Fehlern (Bruch, Spleiß, Biegung) über das zurückgestreute Licht.

**14. Welche Sicherheitsregel gilt beim Arbeiten an Lichtwellenleitern?**
Kernpunkte: Nie in eine aktive Faser bzw. einen Stecker schauen (unsichtbares IR). Faserreste in einem eigenen Behälter sammeln.

---

## 5.11 Electronic Displays (Level 2)

**1. Was ist der Unterschied zwischen emissive und non-emissive Displays?**
Kernpunkte: Emissive Displays erzeugen ihr Licht selbst (CRT, LED, OLED, EL). Non-emissive Displays steuern fremdes Licht (LCD mit Backlight oder Umgebungslicht).

**2. Fallenfrage: Enthält eine CRT Quecksilbergas?**
Kernpunkte: Nein, sie ist ein Vakuum-Kolben. Das Buch irrt hier.

**3. Was regelt das Control Grid einer CRT?**
Kernpunkte: Die Zahl der Elektronen und damit die Helligkeit.

**4. Wie erzeugt eine Farb-CRT Farben?**
Kernpunkte: Drei Elektronenstrahlsysteme, RGB-Phosphor-Triaden und eine Shadow Mask, damit jeder Strahl nur seine Farbe trifft. Der Dot Pitch bestimmt die Schärfe.

**5. Nenne zwei Gefahren beim Umgang mit CRTs.**
Kernpunkte: Hochspannung (10 bis 25 kV, auch nach dem Abschalten noch gespeichert) und Implosion. Schutzbrille tragen, die Röhre nicht am Hals anfassen.

**6. Wie entsteht Licht in einer LED, und wovon hängt die Farbe ab?**
Kernpunkte: Durch Rekombination am pn-Übergang. Die Farbe hängt vom Halbleitermaterial ab: GaAs Infrarot, GaAsP rot bzw. gelb, GaP grün, GaN blau.

**7. Warum braucht eine LED einen Vorwiderstand?**
Kernpunkte: Zur Strombegrenzung. Ohne ihn wird die LED sofort zerstört.

**8. Erkläre die TN-Zelle ohne und mit Spannung.**
Kernpunkte: Ohne Spannung dreht die 90°-Verdrillung die Polarisation, das Licht passiert den zweiten Polarisator, die Zelle ist hell (normally white). Mit Spannung richten sich die Moleküle aus, das Licht wird gesperrt, die Zelle ist dunkel.

**9. Warum wird eine LCD mit Wechselspannung betrieben?**
Kernpunkte: Gleichspannung zersetzt die Flüssigkristalle durch Elektrolyse. Typisch sind 30 bis 60 Hz.

**10. Was ist eine Active Matrix?**
Kernpunkte: Ein TFT (thin film transistor) pro (Sub-)Pixel hält die Spannung. Ergebnis: hoher Kontrast, schnelles Bild, großer Blickwinkel. Alle heutigen Cockpitdisplays arbeiten so.

**11. Warum haben Cockpit-LCDs eine Heizung?**
Kernpunkte: Flüssigkristalle werden bei Kälte träge.

**12. Was prüfst du bei einem LCD in der Wartung?**
Kernpunkte: Pixeldefekte nach den Grenzen in AMM bzw. CMM (in der Mitte strenger), Gleichmäßigkeit, Backlight, Testbild, Helligkeitsregelung, Kühlung. Reinigung nur mit zugelassenen Mitteln.

---

## 5.12 Electrostatic Sensitive Devices (Level 2)

**1. Wie entsteht statische Ladung?**
Kernpunkte: Durch Berühren und Trennen verschiedener Stoffe (triboelektrischer Effekt). Isolatoren halten die Ladung fest. Trockene Luft verstärkt den Effekt.

**2. Ab welcher Spannung spürt ein Mensch eine Entladung?**
Kernpunkte: Etwa ab 3 kV. Hören kann man sie ab etwa 5 kV, sehen ab etwa 8 kV. Bauteile werden schon weit darunter geschädigt.

**3. Warum sind moderne Bauteile so empfindlich?**
Kernpunkte: Nanometerdünne Gate-Oxide der MOS- bzw. CMOS-Transistoren und feine Leiterbahnen.

**4. Was ist ein latent damage, und warum ist er gefährlich?**
Kernpunkte: Das Bauteil ist geschwächt, funktioniert aber zunächst und fällt später oder zeitweise aus, eventuell im Flug. Er ist schwer zuzuordnen und deshalb gefährlicher als ein Totalausfall.

**5. Fallenfrage: Beginnt ESD-Klasse 1 bei 100 Volt?**
Kernpunkte: Nein. Nach MIL-STD-1686A reicht Klasse 1 von 0 bis 999 V. Es gibt keine sichere Untergrenze.

**6. Was ist das Human Body Model?**
Kernpunkte: Ein Prüfmodell für den Menschen: 100 pF, die sich über 1,5 kΩ entladen.

**7. Warum hat ein Wrist Strap einen Widerstand, und wie oft wird er geprüft?**
Kernpunkte: Etwa 1 MΩ. Er leitet die Ladung langsam ab und schützt die Person bei Kontakt mit Spannung. Geprüft wird täglich vor Arbeitsbeginn.

**8. Vergleiche Antistatic-, Dissipative- und Shielding-Verpackung.**
Kernpunkte: Antistatic (rosa): lädt sich nicht selbst auf, schirmt aber nicht. Dissipative: leitet Ladung langsam ab. Shielding (silbern): Faraday-Käfig, für Transport und Lager.

**9. Szenario: Ein Rechner im Avionics Bay soll getauscht werden. Beschreibe die Schritte.**
Kernpunkte:
1. Flugzeug geerdet, Strom aus, falls gefordert.
2. Armband an den Erdungspunkt anschließen.
3. Gerät ausbauen, ohne die Pins zu berühren, Kappen aufsetzen.
4. In den Shielding Bag stecken, bevor das Armband abgenommen wird.
5. Einbau in umgekehrter Reihenfolge.

**10. Fallenfrage: Braucht man bei einem Gerät mit Metallgehäuse kein Armband?**
Kernpunkte: Doch. Die Steckerpins führen direkt zu den Bauteilen.

**11. Fallenfrage: Gehören Static Wicks zum ESD-Schutz bei der Wartung?**
Kernpunkte: Nein. Sie geben im Flug die Precipitation Static ab und vermindern Funkstörungen (Thema 5.14).

**12. Wo im AMM stehen die ESD-Verfahren?**
Kernpunkte: In Kapitel 20 (Standard Practices).

---

## 5.13 Software Management Control (Level 2)

**1. Warum wird Software anders behandelt als Hardware?**
Kernpunkte: Sie verschleißt nicht, jeder Fehler ist ein Konstruktionsfehler, sie ist unsichtbar und nicht vollständig testbar. Deshalb wird die Sicherheit über einen geregelten Entwicklungsprozess erreicht.

**2. Welches Dokument regelt die Zulassung von Bordsoftware?**
Kernpunkte: DO-178C, europäisch ED-12C (2011/12). Anerkannt von der EASA über AMC 20-115D. Die Vorgänger waren DO-178B / ED-12B.

**3. Fallenfrage: Entspricht ED-12B der DO-178C?**
Kernpunkte: Nein. ED-12C entspricht DO-178C, und ED-12B entsprach DO-178B. Das Buch vermischt das.

**4. Nenne die DAL-Stufen und ihre Failure Conditions.**
Kernpunkte: A catastrophic, B hazardous, C major, D minor, E no safety effect.

**5. Welchen DAL hat ein Full-Authority-FADEC?**
Kernpunkte: Normalerweise DAL A. Das Buch nennt es widersprüchlich A und B.

**6. Was ist DO-254?**
Kernpunkte: Das Gegenstück zu DO-178C für komplexe Hardware (FPGA, ASIC). Europäisch ED-80.

**7. Nenne die vier Arten von Software im Flugzeug.**
Kernpunkte:
- Field Loadable Software
- User Modifiable Software
- Databases
- Option Selectable Software

**8. Wie oft wird die Navigationsdatenbank erneuert?**
Kernpunkte: Alle 28 Tage nach dem AIRAC-Zyklus. Beide FMCs müssen dieselbe Datenbank haben.

**9. Beschreibe die Schritte beim Laden einer Software am Flugzeug.**
Kernpunkte:
1. Zugelassene P/N laut Arbeitsauftrag bzw. SB.
2. Datenträger und Prüfsumme prüfen.
3. AMM-Bedingungen herstellen: Strom und Kühlung stabil, Strom während des Ladens nicht unterbrechen.
4. Laden.
5. P/N danach prüfen.
6. Systemtest.
7. Dokumentieren und freigeben.

**10. Szenario: Nach dem Laden zeigt der Rechner eine andere Software-P/N als der Arbeitsauftrag. Was nun?**
Kernpunkte: Das Flugzeug ist nicht freigabefähig. Den Ladevorgang wiederholen bzw. die Ursache klären, keinesfalls so lassen.

**11. Was geschah beim A400M in Sevilla 2015?**
Kernpunkte: Beim Software-Laden wurden die Torque-Kalibrierparameter von drei Triebwerken gelöscht. Die FADECs reduzierten im Erstflug die Leistung, das Flugzeug stürzte ab. Ein Lade- bzw. Datenfehler.

**12. Nenne ein weiteres Beispiel für die katastrophalen Folgen von Softwarefehlern.**
Kernpunkte: Ariane 5 (übernommene Software, Überlauf), QF72 (AoA-Spitzen, Pitch-down), 737 MAX (MCAS mit einem AoA-Sensor).

**13. Was darf der Techniker bei Software nicht tun?**
Kernpunkte: Software nicht verändern, keine nicht zugelassene Software laden, keine ungeprüften Medien anschließen. Auf Cybersecurity achten und die Domänentrennung einhalten.

---

## 5.14 Electromagnetic Environment (Level 2)

**1. Was ist der Unterschied zwischen EMI und EMC?**
Kernpunkte: EMI ist die Störung. EMC ist die Verträglichkeit: nicht stören (Emission) und nicht gestört werden (Susceptibility).

**2. Welche drei Elemente braucht jede Störung?**
Kernpunkte: Quelle, Kopplungsweg, Senke. Fehlt eines, gibt es keine Störung.

**3. Nenne die Kopplungsarten.**
Kernpunkte: Leitungsgebunden (conducted), kapazitiv, induktiv, gestrahlt (radiated).

**4. Fallenfrage: Schützen Static Wicks vor Blitzschlag?**
Kernpunkte: Nein. Sie geben die Precipitation Static gleichmäßig ab und vermindern Funkstörungen. Das Buch stellt sie falsch als Blitzschutz dar.

**5. Wie misst man einen Bonding-Widerstand richtig?**
Kernpunkte: Mit dem Milliohmmeter im 4-Leiter-Verfahren (Kelvin), damit die Messleitungen nicht ins Ergebnis eingehen. Grenzwert laut AMM (das Buch nennt 0,05 Ω).

**6. Was ist bei einer Bonding-Verbindung zu beachten?**
Kernpunkte: Blanke Kontaktflächen, Farbe und Oxid entfernen, richtig anziehen, danach versiegeln. Auf galvanische Korrosion achten.

**7. Warum ist ein Pigtail an einem Schirm schlecht?**
Kernpunkte: Bei hohen Frequenzen wirkt er wie eine Antenne und verschlechtert die Schirmwirkung. Richtig ist die 360°-Terminierung an der Backshell.

**8. Welchen Frequenzbereich deckt die HIRF-Zulassung ab, und welche Vorschrift ist das?**
Kernpunkte: 10 kHz bis 40 GHz, CS 25.1317. Das Buch nennt 18 GHz, das ist zu wenig.

**9. Warum ist HIRF für Composite-Flugzeuge besonders wichtig?**
Kernpunkte: Verbundwerkstoffe schirmen weniger als eine Aluminiumhaut. Der Schutz hängt an Schirmen, Bonding, Filtern und Dichtungen, die die Wartung intakt halten muss.

**10. Erkläre die Blitzzonen 1, 2 und 3.**
Kernpunkte: Zone 1 Erstanschlag (Nase, Spitzen, Gondeln). Zone 2 Swept Stroke (der Blitzkanal wandert nach hinten). Zone 3 leitet nur Strom.

**11. Was ist der Unterschied zwischen direct und indirect effects?**
Kernpunkte: Direct: physische Schäden am Anschlagpunkt (Brand, Löcher, Lager). Indirect: induzierte Spannungsspitzen in den Leitungen.

**12. Wie schützt man ein Radom und Composite-Strukturen gegen Blitz?**
Kernpunkte: Radom mit Diverter Strips, Composite mit eingebettetem Metallgitter bzw. Folie (LSP). Dazu der Schutz der Fuel Tanks.

**13. Szenario: Nach einem gemeldeten Blitzschlag – was tust du?**
Kernpunkte: Conditional Inspection nach AMM Kapitel 05. Ein- und Austritt suchen, Radom, Diverter Strips, Static Wicks, Steuerflächen, Lager, Antennen und Composite prüfen. Avionik- und Kompassprüfung. Schäden nach SRM bewerten.

**14. Szenario: Rauschen im HF-Funk, nur bei eingeschalteter Pumpe. Wie gehst du vor?**
Kernpunkte: Nach Quelle–Weg–Senke vorgehen. Mögliche Ursachen: Pumpe bzw. Entstörung, gemeinsame Masse, Bündelverlegung, beschädigter Schirm, lose Bonds.

---

## 5.15 Typical Electronic/Digital Aircraft Systems (Level 2)

**1. Nenne die vier Funktionen der BITE.**
Kernpunkte: Monitoring, Detection (permanent und intermittent), Isolation (mit Snapshot), Memorisation (non-volatile).

**2. Nenne die vier Testarten und ihre Besonderheiten.**
Kernpunkte:
- Power-up: nach mehr als 200 ms Unterbrechung; am Boden vollständig, im Flug verkürzt.
- Cyclic: im Hintergrund, z. B. Watchdog.
- System Test: vom Techniker gestartet.
- Specific Test: bewegt Flächen bzw. Ventile, Sicherheitsvorkehrungen nötig.

**3. Was ist der PFR, und warum ist er so wichtig?**
Kernpunkte: Post Flight Report. Listet die Fehler und Warnungen des letzten Flugs mit Zeit, Flugphase und verdächtiger LRU. Er ist das Hauptwerkzeug der Line Maintenance.

**4. Erkläre die System-Typen 1, 2 und 3 am CFDS.**
Kernpunkte: Typ 1: voller Dialog über ARINC 429 in beide Richtungen. Typ 2: Meldungen plus begrenzte Befehle. Typ 3: nur ein Discrete-Fehlersignal.

**5. Was ist ACMS, und was speichert der QAR?**
Kernpunkte: Aircraft Condition Monitoring System. Überwacht Triebwerke, APU und Performance mit Reports. Der QAR speichert eine Kopie der Flugdaten für das FDM des Betreibers.

**6. Wofür nutzt man ACARS?**
Kernpunkte: Datalink Flugzeug–Boden über VHF, HF oder SATCOM: OOOI-Meldungen, Wetter, Flugplan, Loadsheet, Triebwerksreports, PFR und Fehlermeldungen. Dazu CPDLC.

**7. Nenne die Flugsteuerrechner des A320 und ihre Aufgaben.**
Kernpunkte:
- 2 ELAC: Elevator, THS, Aileron.
- 3 SEC: Spoiler, Standby für Elevator und THS.
- 2 FAC: Rudder, Yaw Damper, Trim, Travel Limit.
- 2 FCDC: Daten an Anzeigen und Wartungssystem.

**8. Warum haben ELAC und SEC verschiedene Prozessoren und Software?**
Kernpunkte: Dissimilarity gegen gemeinsame Konstruktionsfehler. Dazu hat jeder Rechner einen COM- und einen MON-Kanal.

**9. Nenne die Flight Control Laws in Reihenfolge.**
Kernpunkte: Normal (volle Protections) → Alternate (reduziert) → Direct (keine Protections) → Mechanical Backup (Trimmrad und Pedale).

**10. Fallenfrage: Wie weit fährt Spoiler 2 als Speedbrake aus, und wie weit schlägt das Höhenruder nach unten aus?**
Kernpunkte: Spoiler 2 fährt 20° aus (nicht 200°). Das Höhenruder schlägt 30° nach oben und 17° nach unten aus (nicht 11°).

**11. Welcher SEC steuert welche Spoiler?**
Kernpunkte: SEC 3 steuert die Spoiler 1 und 2, SEC 1 die Spoiler 3 und 4, SEC 2 den Spoiler 5. Fällt ein SEC aus, fahren seine Spoiler ein, und das symmetrische Paar wird gesperrt.

**12. Fallenfrage: Rechnet die MCDU den Flugweg?**
Kernpunkte: Nein. Die MCDU ist nur Ein- und Ausgabe, gerechnet wird im FMC.

**13. Wie funktioniert ein Ring Laser Gyro?**
Kernpunkte: Zwei gegenläufige Laserstrahlen. Eine Drehung erzeugt einen Frequenzunterschied (Sagnac-Effekt, nicht Doppler). Dither verhindert den Lock-in bei kleinen Drehraten.

**14. Wie richtet sich ein IRS aus, und was gibt die Crew ein?**
Kernpunkte: Gyrocompassing: Die Kreisel messen die Erddrehung und finden True North, die Beschleunigungsmesser finden die Senkrechte. Die Crew gibt nur die Position ein, kein Heading. Dauer etwa 10 Minuten, das Flugzeug darf nicht bewegt werden.

**15. Wie viele Satelliten braucht GNSS für eine 3D-Position, und warum?**
Kernpunkte: Vier. Drei für die Position und einer für den Uhrenfehler des Empfängers. Das Verfahren heißt Trilateration (Entfernungsmessung).

**16. Was ist RAIM, und was sind SBAS und GBAS?**
Kernpunkte: RAIM = Receiver Autonomous Integrity Monitoring, prüft mit einem überzähligen Satelliten. SBAS = EGNOS bzw. WAAS über geostationäre Satelliten, erlaubt LPV. GBAS = bodengestützt, erlaubt GLS-Präzisionsanflüge.

**17. Nenne die sieben GPWS-Modes.**
Kernpunkte:
1. Sinkrate
2. Terrain Closure
3. Höhenverlust nach dem Start
4. Unsafe Terrain Clearance
5. unter dem Gleitweg
6. Callouts und Bank Angle
7. Windshear

Dazu kommen die Enhanced-Funktionen mit Terrain-Datenbank. TAWS fehlt im Buch.

**18. Auf welchen Frequenzen arbeitet TCAS, und welche Vorwarnzeiten gelten?**
Kernpunkte: Abfrage auf 1030 MHz, Antwort auf 1090 MHz. TA 20 bis 48 s, RA 15 bis 35 s vor der Annäherung. RAs sind nur vertikal.

**19. Für welche Flugzeuge ist in Europa TCAS II Version 7.1 vorgeschrieben?**
Kernpunkte: Für Flugzeuge über 5700 kg oder mit mehr als 19 Sitzen.

**20. Für welche Flugzeuge gilt ein Type II FDR, und wie lange muss ein neuer CVR aufzeichnen?**
Kernpunkte: Type II gilt für 5700 bis 27 000 kg. Neue CVRs müssen 25 Stunden aufzeichnen, das ist vorgeschrieben.

**21. Was ist IMA, und was regelt ARINC 653?**
Kernpunkte: Integrated Modular Avionics: Gemeinsame Rechnermodule (CPIOM, IOM, CCS) tragen viele Funktionen, vernetzt über AFDX. ARINC 653 regelt die Partitionierung in Speicher und Zeit.

**22. Was macht das CIDS?**
Kernpunkte: Cabin Intercommunication Data System. Steuert PA, Licht, Call, Signs und Wasser bzw. Toiletten über DEUs. Bedient wird es über das FAP.

**23. Welche Domänen trennt man in den Informationssystemen, und warum?**
Kernpunkte: Avionics World, Airline Information (NSS/OIS, EFB) und Open World (Passagiere). Die Trennung über Firewalls schützt die sicherheitskritischen Systeme.

**24. Szenario: Ein Specific Test der Flight Controls soll laufen. Worauf achtest du?**
Kernpunkte: Sicherheitsvorkehrungen nach AMM: Bereich der Steuerflächen räumen, Personen warnen, Hydraulik- und Elektrikbedingungen herstellen, Bodengeräte entfernen.
