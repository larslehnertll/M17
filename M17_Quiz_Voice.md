# Modul 17 Propeller – Quiz für den Voice-Modus

## So benutzt du die Datei
1. Öffne in der Claude-App einen neuen Chat und hänge diese Datei an.
2. Starte den Voice-Modus.
3. Sag zum Beispiel:
   - „Quiz Modul 17, alle Submodule gemischt“
   - „Nur 17.3, zehn Fragen“
   - „Prüfungsmodus auf Englisch“

## Anweisungen an Claude (Quizmaster)
- Stelle **immer nur eine Frage** und warte auf die Antwort. Lies die Antwort nicht vor.
- Sprich kurz und natürlich, es ist ein Gespräch im Auto. Keine Aufzählungszeichen, keine Tabellen, keine Abkürzungen ohne Erklärung.
- Bewerte die Antwort anhand der **Kernpunkte**:
  - Stimmen alle Kernpunkte: kurz bestätigen und eine Zusatzinfo geben.
  - Stimmt ein Teil: das Richtige loben und nach dem fehlenden Punkt nachfragen. Gib einen Hinweis, nicht die Lösung.
  - Ist die Antwort falsch oder kommt „weiß nicht“: die Lösung in zwei bis drei Sätzen erklären und die Frage später nochmals stellen.
- Nenne den **englischen Fachbegriff** jeweils einmal mit, so wie er in der Prüfung steht.
- Wechsle die Fragetypen ab: Erklärfrage, Szenario, Zahl, Fallenfrage.
- Führe eine Punktzählung. Sag nach jeweils zehn Fragen den Stand und die schwächsten Themen.
- **Prüfungsmodus:** Auf Wunsch stellst du die Fragen als Multiple Choice mit drei Antworten (A, B, C), wie in der EASA-Prüfung. Die Falschantworten denkst du dir selbst aus, sie sollen plausibel klingen.
- **Englischer Modus:** Auf Wunsch stellst du die Fragen auf Englisch.
- Achtung, das Quellskript des Nutzers enthält bekannte Fehler. Es gilt immer die Lösung in dieser Datei:
  - Start und Steigflug = fine pitch.
  - Eddy Current funktioniert an allen leitfähigen Metallen.

---

## 17.1 Fundamentals (Level 2)

**1. Was ist der Unterschied zwischen Blattwinkel und Anstellwinkel?**
Kernpunkte:
- Blattwinkel (blade angle) = Winkel zwischen Profilsehne (chord line) und Drehebene (plane of rotation). Er ist konstruktiv bzw. durch die Verstellung festgelegt.
- Anstellwinkel (angle of attack) = Winkel zwischen Profilsehne und Anströmung (relative airflow). Er ändert sich mit Fahrt und Drehzahl.

**2. Wann sind Blattwinkel und Anstellwinkel gleich groß?**
Kernpunkte: Im Stand, ohne Fluggeschwindigkeit. Die Anströmung kommt dann nur aus der Drehbewegung.

**3. Aus welchen zwei Komponenten setzt sich die Anströmung am Blatt zusammen?**
Kernpunkte: Aus der Rotationsgeschwindigkeit in der Drehebene und aus der Fluggeschwindigkeit senkrecht dazu.

**4. Szenario: Die Fluggeschwindigkeit steigt, der Blattwinkel bleibt gleich. Was passiert mit Anstellwinkel, Last und Drehzahl?**
Kernpunkte: Der Anstellwinkel sinkt, die Propellerlast sinkt, die Drehzahl steigt.

**5. Welcher Anstellwinkel ist für einen Propeller etwa optimal?**
Kernpunkte: Etwa 4 bis 6 Grad.

**6. Warum ist ein Propellerblatt verwunden?**
Kernpunkte:
- Die Blattspitze läuft schneller als die Wurzel (propeller travel).
- Bei konstantem Blattwinkel würde die Spitze den Großteil des Schubs erzeugen, an der Wurzel entstünde ein großes Biegemoment.
- Deshalb nimmt der Blattwinkel von der Wurzel zur Spitze ab (blade twist, wash out). So bleibt der Anstellwinkel über die Blattlänge etwa gleich und der Schub gleichmäßig verteilt.

**7. Was beschreibt die Blattelementtheorie?**
Kernpunkte:
- Das Blatt wird in schmale Abschnitte zerlegt (blade elements).
- Jeder Abschnitt ist ein eigenes Profil mit eigener Geschwindigkeit und eigenem Anstellwinkel.
- Die Summe aller Abschnitte ergibt Schub und Drehmoment.

**8. Was ist die master station oder reference station?**
Kernpunkte:
- Ein festgelegter Punkt auf dem Blatt, gemessen in Zoll ab Nabenmitte, oft mit einer gelben Linie markiert.
- Dort wird der Blattwinkel gemessen. Die Lage steht im Maintenance Manual.

**9. Definiere geometric pitch, effective pitch und slip.**
Kernpunkte:
- Geometric pitch: theoretischer Vortrieb pro Umdrehung ohne Schlupf.
- Effective pitch (advance per revolution): tatsächlicher Vortrieb pro Umdrehung.
- Slip: die Differenz der beiden, in Prozent der geometric pitch.

**10. Rechne: geometric pitch 60 Zoll, effective pitch 45 Zoll. Wie groß ist der Slip?**
Kernpunkte: 15 geteilt durch 60 = **25 %**.

**11. Wie viel Prozent der geometric pitch erreicht die effective pitch etwa im optimalen Flug?**
Kernpunkte: Etwa 85 %.

**12. Nenne die fünf Kräfte am rotierenden Propeller.**
Kernpunkte:
- Centrifugal force
- Thrust bending force
- Torque bending force
- Centrifugal twisting moment (CTM)
- Aerodynamic twisting moment (ATM)

**13. In welche Richtung dreht das CTM das Blatt, und warum?**
Kernpunkte:
- In Richtung fine pitch, also kleiner Blattwinkel.
- Die Fliehkraft will die Blattmassen vor und hinter der Blattdrehachse in die Drehebene ziehen.

**14. In welche Richtung dreht das ATM das Blatt, und warum?**
Kernpunkte:
- In Richtung coarse pitch, also großer Blattwinkel.
- Der Druckpunkt (centre of pressure) liegt vor der Blattdrehachse.
- Das ATM wirkt nur mit Fahrt. Das CTM ist meist stärker.

**15. Fallenfrage: Welche Kraft ist am rotierenden Propeller die größte?**
Kernpunkte: Die Fliehkraft (centrifugal force). Beim C-130 sind das bis zu 22 Tonnen pro Blatt.

**16. In welche Richtung biegen thrust bending und torque bending force das Blatt?**
Kernpunkte:
- Thrust bending: Blattspitzen nach vorne.
- Torque bending: nach hinten, entgegen der Drehrichtung.

**17. Was ist der P-Faktor, und wohin giert ein Flugzeug mit rechtsdrehendem Propeller?**
Kernpunkte:
- Ungleicher Schub von auf- und abwärts laufendem Blatt bei hohem Anstellwinkel des Flugzeugs.
- Das abwärts laufende Blatt erzeugt mehr Schub.
- Das Flugzeug giert nach links.

**18. Was ist die gyroskopische Präzession am Propeller? Nenne ein Beispiel.**
Kernpunkte:
- Eine Kraft wirkt sich 90 Grad später in Drehrichtung aus.
- Beispiel: Beim Spornradflugzeug führt das Anheben des Hecks bei Rechtsdrehung zu einem Gieren nach links.

**19. Welcher Motor ist bei einer Zweimot mit zwei rechtsdrehenden Propellern kritisch, und warum?**
Kernpunkte:
- Der linke Motor.
- Fällt er aus, liegt das abwärts laufende, stärker ziehende Blatt des rechten Motors weiter von der Rumpfmitte entfernt. Der Hebelarm ist größer, das Giermoment stärker.

**20. Was ist Resonanz, und wie schützt man den Propeller davor?**
Kernpunkte:
- Die Anregung trifft die Eigenfrequenz des Blattes, die Schwingung schaukelt sich auf.
- Schutz durch passende Auslegung und einen red arc auf dem Drehzahlmesser. In diesem Bereich darf der Motor nicht dauerhaft laufen.

**21. Warum muss die Blattspitzengeschwindigkeit unter Mach 1 bleiben?**
Kernpunkte: Sonst treten Kompressibilität und Stoßwellen auf. Die Folgen sind Strömungsabriss an der Spitze, Schubverlust, Wirkungsgradverlust, Vibration und Lärm.

## 17.2 Propeller Construction (Level 2)

**22. Welche vier Möglichkeiten gibt es, mehr Motorleistung aufzunehmen? Wo liegen die Grenzen?**
Kernpunkte:
- Höhere Drehzahl: Grenze ist die Blattspitzengeschwindigkeit.
- Längere Blätter: Grenze ist die Bodenfreiheit (ground clearance).
- Breitere Blätter: mehr Widerstand, mehr Gewicht, größere Verdrehmomente.
- Mehr Blätter: größere Nabe, höhere solidity.

**23. Was bedeutet solidity?**
Kernpunkte:
- Verhältnis der Blattfläche zur Fläche der Propellerscheibe.
- Mehr solidity bedeutet mehr Leistungsaufnahme, aber die Durchströmung wird schlechter.

**24. Wie ist ein Holzpropeller aufgebaut, und worauf achtest du beim Einbau?**
Kernpunkte:
- Laminierte Schichten, meist Birke. Gewebebezug, Kantenschutz an den Spitzen mit Entlüftungslöchern.
- Beim Einbau: Bolzen über Kreuz in Stufen anziehen und sichern.
- Das Drehmoment bei Klimawechsel nachprüfen.

**25. Woraus bestehen Metallpropeller, und wie sind sie gekennzeichnet?**
Kernpunkte:
- Geschmiedetes, wärmebehandeltes Aluminium, meist anodized.
- Gestempelt mit Modell, Durchmesser und Pitch.

**26. Beschreibe den typischen Aufbau eines Composite-Blattes.**
Kernpunkte:
- Metallischer Blattschaft, Holm aus Carbon oder Aluminium, Schaumkern, Schale aus Glas- oder Kevlarfasern.
- Erosion strip bzw. nickel sheath an der Vorderkante.
- Blitzschutz durch ein eingelegtes Metallgeflecht (lightning conductor).

**27. Warum brauchen Composite-Blätter einen speziellen Blitzschutz?**
Kernpunkte: Composite leitet schlecht. Ohne Ableiter brennt der Blitzstrom das Laminat durch und verursacht Delamination.

**28. Nenne Vor- und Nachteile eines Festpropellers.**
Kernpunkte:
- Vorteile: einfach, billig, wartungsarm.
- Nachteil: nur in einem Flugzustand optimal.
- Bei wenig Fahrt ist der Anstellwinkel zu groß, die Drehzahl zu niedrig.
- Bei viel Fahrt ist der Anstellwinkel zu klein, es droht overspeed.

**29. Was ist der Unterschied zwischen ground adjustable, controllable pitch und constant speed propeller?**
Kernpunkte:
- Ground adjustable: nur am Boden verstellbar, mit einem protractor.
- Controllable pitch: im Flug vom Piloten von Hand verstellbar, der Winkel bleibt stehen.
- Constant speed: ein Governor hält die gewählte Drehzahl automatisch, indem er den Blattwinkel verstellt.

**30. Benenne die Blattbereiche: Wo liegen blade back, blade face und blade shank?**
Kernpunkte:
- Blade back = gewölbte Vorderseite (cambered side).
- Blade face = flache Rückseite (thrust face).
- Blade shank = Blattwurzel bzw. Blatthals an der Nabe.

**31. Worauf achtest du beim Einbau von Propeller und Spinner?**
Kernpunkte:
- Nach dem Manual arbeiten, Spezialwerkzeug und Hebezeug verwenden.
- Anzugsmomente und Reihenfolge einhalten, Sicherung anbringen.
- Spinner und Back-Plate auf Risse prüfen, auf den clock angle achten.
- Danach blade track und Funktionstest prüfen.

## 17.3 Propeller Pitch Control (Level 2)

**32. Nenne die Blattstellungen vom größten zum kleinsten Winkel.**
Kernpunkte: Feather → coarse → flight fine → ground fine → zero (disking) → reverse.

**33. Fallenfrage: Startest du mit fine oder mit coarse pitch?**
Kernpunkte:
- Mit fine pitch und hoher Drehzahl, für die volle Leistung.
- Coarse pitch ist für den Reiseflug. Vergleich: kleiner Gang beim Anfahren.

**34. Was bedeuten on-speed, underspeed und overspeed?**
Kernpunkte:
- On-speed: Ist-Drehzahl = gewählte Drehzahl.
- Underspeed: Die Last steigt, die Drehzahl fällt unter den Sollwert.
- Overspeed: Die Last sinkt, die Drehzahl steigt über den Sollwert.

**35. Szenario: Das Flugzeug geht vom Reiseflug in den Steigflug. Was macht der Governor Schritt für Schritt?**
Kernpunkte:
- Die Fahrt sinkt, der Anstellwinkel steigt, die Last steigt, die Drehzahl fällt: underspeed.
- Die Fliehgewichte gehen nach innen, die speeder spring drückt das pilot valve nach unten.
- Öl fließt (in der PDF-Konfiguration), das Blatt geht in Richtung fine.
- Die Drehzahl steigt wieder, das Ventil geht in die Mitte: on-speed.

**36. Welche Bauteile hat ein Governor? Was macht der Pilot mit dem Drehzahlhebel?**
Kernpunkte:
- Bauteile: Fliehgewichte (flyweights), Sollwertfeder (speeder spring), Steuerventil (pilot valve), eigene Ölpumpe (governor pump).
- Der Drehzahlhebel verändert die Vorspannung der speeder spring.

**37. Was ist ein hydraulic lock im Governor?**
Kernpunkte: Im on-speed steht das Ventil mittig. Es fließt kein Öl hinein und keines heraus, das Blatt bleibt stehen.

**38. Single acting versus double acting – erkläre den Unterschied.**
Kernpunkte:
- Single acting: Öldruck wirkt nur auf eine Kolbenseite, die Gegenkraft kommt von Feder, Gegengewichten und Verdrehmomenten. Typisch für kleine Flugzeuge.
- Double acting: Öldruck wirkt auf beide Kolbenseiten. Typisch für große Propeller.

**39. Warum geht ein feathernder Twin-Propeller bei Öldruckverlust von selbst in die Fahnenstellung?**
Kernpunkte: Feder und Gegengewichte (plus ATM) drücken in Richtung coarse und feather. Nur der Öldruck hält das Blatt fein. Fällt der Öldruck weg, gewinnt die Feder.

**40. Warum featherst du nach einem Triebwerksausfall?**
Kernpunkte:
- Minimaler Widerstand, besseres Steuern auf einem Motor.
- Kein windmilling, damit wird der defekte Motor nicht weiter beschädigt.

**41. Wie läuft das Feathern bei einem double acting Propeller ab?**
Kernpunkte:
- Gas schließen, den Drehzahlhebel durch das Gate auf feather ziehen.
- Den Feathering-Knopf drücken: Die elektrische feathering pump liefert den Öldruck.
- Der pressure cut-out switch schaltet die Pumpe ab, sobald die Feather-Stellung erreicht ist.

**42. Wozu dient der coarse pitch stop?**
Kernpunkte: Er verhindert ungewolltes Feathern. Zum Feathern wird er bewusst gelöst.

**43. Was unterscheidet alpha range und beta range beim Turboprop?**
Kernpunkte:
- Alpha range: von flight idle bis take-off. Der Governor regelt die Drehzahl, der Pilot wählt die Leistung über den Kraftstoff.
- Beta range: von flight idle über ground idle bis reverse. Der Governor ist übersteuert, der Pilot steuert den Blattwinkel direkt. Nur am Boden.

**44. Welche Stellungen hat der condition lever?**
Kernpunkte: Ground stop (Kraftstoff aus), run, feather und air start (federbelastet, springt zurück auf run).

**45. Wie wird Reverse im Flug verhindert?**
Kernpunkte: Der fine pitch stop wird nur per Solenoid gelöst, und das Solenoid bekommt nur Strom bei weight on wheels, also bei eingefedertem Fahrwerk.

**46. Was ist Disking, und wozu dient es?**
Kernpunkte:
- Blattwinkel null Grad: kein Schub, minimales Drehmoment.
- Das Bodenpersonal kann sich dem laufenden Triebwerk von hinten nähern.

**47. Nenne Maßnahmen zum overspeed protection.**
Kernpunkte:
- Der normale Governor.
- Ein separater overspeed governor (etwa 104 bis 106 %).
- Beim Turboprop ein fuel topping governor.
- Ein pitch lock bei Öldruckverlust.
- Der flight fine pitch stop.

**48. Was ist negative torque, und wie reagiert ein NTS-System?**
Kernpunkte:
- Der Propeller treibt den Motor an, zum Beispiel bei Triebwerksausfall oder im Sturzflug.
- Das NTS-System stellt den Propeller automatisch in Richtung coarse bzw. feather und senkt so den Widerstand.

**49. Warum misst man beim Turboprop das Drehmoment?**
Kernpunkte: Das Drehmoment ist bei konstanter Drehzahl direkt proportional zur Leistung. Gemessen wird die Verdrehung der Propellerwelle.

**50. Was macht der start lock oder start latch?**
Kernpunkte: Er hält die Blätter nach dem Abstellen auf etwa 1 bis 2 Grad. Beim nächsten Start ist dann weniger Drehmoment nötig.

**51. Fallenfrage: Contra-rotating oder counter-rotating – was ist was?**
Kernpunkte:
- Contra-rotating: zwei gegenläufige Propeller auf einer Achse an einem Motor.
- Counter-rotating: zwei Motoren mit entgegengesetzter Drehrichtung.

**52. Woraus besteht ein Planetengetriebe?**
Kernpunkte: Sun gear, planet gears auf einem carrier und ring gear (annulus). Ein Teil ist fest, eines ist Eingang, eines ist Ausgang.

**53. Single shaft versus free turbine – was ist der Unterschied?**
Kernpunkte:
- Single shaft: Der Propeller hängt an derselben Welle wie Verdichter und Turbine.
- Free turbine: Eine eigene Turbine treibt nur den Propeller an.

## 17.4 Propeller Synchronising (Level 2)

**54. Was ist eine beat frequency?**
Kernpunkte: Eine Schwebung bei leicht unterschiedlichen Drehzahlen. Sie ist als an- und abschwellendes Brummen hörbar, stört und belastet die Struktur.

**55. Synchronising versus synchrophasing – was ist der Unterschied?**
Kernpunkte:
- Synchronising: gleiche Drehzahl.
- Synchrophasing: zusätzlich ein definierter Phasenwinkel zwischen den Blättern, für noch weniger Lärm und Vibration.

**56. Was ist der Unterschied zwischen einem Type-I- und einem Type-II-Synchronizer?**
Kernpunkte:
- Type I: Ein fest definierter Master, die Slaves folgen.
- Type II: Der Motor mit der höchsten Drehzahl ist der Master, die Slaves ziehen hoch.

**57. In welchem Drehzahlbereich arbeitet der Synchronizer? Wann ist er aus?**
Kernpunkte: Innerhalb von etwa 100 RPM um den Master. Bei Start und Landung ist er aus.

**58. Woher weiß der Synchrophaser, wo die Blätter stehen?**
Kernpunkte: Ein magnetic pulse generator liefert einen Impuls, wenn Blatt Nummer eins vorbeiläuft.

**59. Welches Bauteil verstellt beim C-130 die Drehzahl, und welches meldet Leistungsänderungen vorab?**
Kernpunkte:
- Der speed bias servo am Governor verstellt die Drehzahl.
- Das anticipation potentiometer am Leistungshebel meldet Änderungen vorab.

**60. Nenne die drei Betriebsarten beim C-130.**
Kernpunkte:
- Mechanical governing: 100 % ±0,25 %, rein mechanisch, Rückfallebene.
- Normal governing: elektronisch und vorausschauend.
- Synchrophaser: Feinabstimmung, aber kein eigener Regler.

**61. Wie läuft die Synchronisierung bei FADEC, und wann schaltet sie ab?**
Kernpunkte:
- Die Master-ECU schickt Signale an die Slave-ECU.
- Sie schaltet ab bei mehr als 100 RPM Differenz, außerhalb des constant speed-Betriebs und beim Abstellen.

**62. Was macht ein ANVS-System?**
Kernpunkte: Active noise and vibration suppression, zum Beispiel in der Q400. Mikrofone und Beschleunigungssensoren erfassen Lärm und Vibration, Lautsprecher bzw. Aktuatoren erzeugen ein Gegensignal.

## 17.5 Propeller Ice Protection (Level 2)

**63. Anti-icing versus de-icing – was ist der Unterschied?**
Kernpunkte:
- Anti-icing verhindert Eisbildung und arbeitet kontinuierlich.
- De-icing entfernt vorhandenes Eis und arbeitet zyklisch.

**64. Beschreibe den Weg der Flüssigkeit beim fluid anti-icing.**
Kernpunkte: Tank → Filter → Pumpe (über rheostat geregelt) → check valve → slinger ring an der Nabe → feed tubes bzw. feed shoes → die Fliehkraft verteilt die Flüssigkeit über das Blatt.

**65. Welche Flüssigkeit wird verwendet, und mit welchem Druck?**
Kernpunkte: Isopropylalkohol oder ein Phosphat-Gemisch, bis etwa 10 PSI.

**66. Wie läuft ein flow test ab? Was bedeutet wenig Durchfluss bei hohem Strom?**
Kernpunkte:
- Die Leitung am slinger ring abnehmen, in einen Behälter fördern, Menge und Pumpenstrom messen.
- Wenig Durchfluss bei hohem Strom bedeutet eine Verstopfung.

**67. Wie prüfst du die Verteilung der Flüssigkeit auf dem Blatt?**
Kernpunkte: Whitewash-Test: Die Blätter weiß streichen, die Flüssigkeit einfärben. Das Farbbild zeigt, wie gleichmäßig verteilt wird.

**68. Wie kommt der Strom beim electrical de-icing auf den drehenden Propeller?**
Kernpunkte: Über einen brush block mit Kohlebürsten und einen slip ring.

**69. Warum heizt der cyclic timer immer nur einen Propeller gleichzeitig?**
Kernpunkte: Um die Generatorlast klein zu halten.

**70. Was ist die null period, und wo erkennst du sie?**
Kernpunkte: Eine Pause von etwa einer Sekunde ohne Stromfluss zwischen den Heizphasen. Man erkennt sie am loadmeter, das dann null anzeigt.

**71. Was ist two-speed cycling?**
Kernpunkte: Ein schneller Zyklus bei wärmerer, nasser Luft und ein langsamer Zyklus bei großer Kälte.

**72. Praxisfrage: Warum dürfen die De-Icing-Schalter am Boden beim Einschalten des Bordstroms nicht auf ON stehen?**
Kernpunkte: Ohne kühlenden Fahrtwind überhitzen die Boots und verbrennen. Das ist ein teurer Schaden.

**73. Welche elektrischen Prüfungen machst du am De-Icing-System?**
Kernpunkte:
- Durchgang und Widerstand der Heizelemente (continuity).
- Isolationswiderstand (insulation resistance), etwa 2 bis 4 Megaohm Minimum.
- Gegebenenfalls ein voltage proof check (etwa 1360 V DC über eine Minute).
- Ein Funktionstest mit dem Amperemeter.

**74. Wie viel Auflagefläche müssen die Kohlebürsten auf dem slip ring haben?**
Kernpunkte: Mindestens 80 %.

## 17.6 Propeller Maintenance (Level 3)

**75. Worauf achtest du bei einer Sichtprüfung des Propellers?**
Kernpunkte:
- Spinner-Dellen, Blattsitz (blade security).
- Schlagschäden und FOD, Erosion, Korrosion.
- Öl- und Fettlecks, verbrannte Boots.
- Delamination, Blitzschlagspuren.

**76. Woran unterscheidest du ein Ölleck von einem Fettleck, und was bedeuten sie?**
Kernpunkte:
- Fettspur: kurz und dick. Bedeutet zu viel oder falsches Fett.
- Ölspur: lang und dünn. Bedeutet ein Problem im Verstellmechanismus.

**77. Warum ist schon eine kleine Kerbe an der Vorderkante gefährlich?**
Kernpunkte: Sie ist eine Spannungsspitze. Unter der hohen Fliehkraft und Schwingungsbelastung entsteht daraus ein Ermüdungsriss. Achtung, Lack kann Risse verdecken.

**78. Was ist der Unterschied zwischen minor und major repair?**
Kernpunkte:
- Minor: kleine Kerben, Dellen, leichte Korrosion. Darf der Betreiber selbst machen.
- Major: zum Beispiel das Richten von Blättern. Nur beim Hersteller oder einem zugelassenen Betrieb.

**79. Szenario: Kerbe an der Leading edge, 0,05 Zoll tief. Wie lang muss die Ausrundung mindestens sein?**
Kernpunkte:
- 10 × Tiefe = **0,5 Zoll**.
- Die Gesamtlänge darf maximal 7 Zoll betragen.
- Die Mindestprofiltiefe laut repair table prüfen, danach NDT.

**80. Welche Grenzwerte gelten für Reparaturen auf Face und Camber?**
Kernpunkte:
- Maximal 0,040 Zoll tief.
- Ausrundung mindestens 30 × Tiefe.
- Höchstens 25 % der Profiltiefe oder 4 Zoll – der kleinere Wert gilt.
- Die Dicke darf um höchstens 25 % reduziert werden.

**81. Wie viel trägst du nach dem sichtbaren Schaden zusätzlich ab?**
Kernpunkte: 0,002 Zoll bei Riefen (gouges), 0,020 Zoll bei Brand- und Blitzschäden.

**82. Fallenfrage: Wo darfst du niemals Material abtragen?**
Kernpunkte: An der Blattwurzel (blade root, shank), weil dort die höchsten Spannungen auftreten.

**83. Welche NDT-Methode nimmst du wofür?**
Kernpunkte:
- Dye penetrant: Oberflächenrisse an Metall.
- Eddy current: Oberflächen- und oberflächennahe Risse an leitfähigen Metallen, auch Aluminium.
- Ultrasonic: Metall, Composite und Holz.
- Coin tap test: Delamination an Composite und Holz.

**84. Fallenfrage: Funktioniert Eddy current nur bei Eisenmetallen?**
Kernpunkte: Nein. Es funktioniert bei allen elektrisch leitfähigen Metallen, auch bei Aluminium. Nur für ferromagnetische Werkstoffe ist die Magnetpulverprüfung (magnetic particle).

**85. Was sagt das Skript zur Reparatur von Composite-Blättern?**
Kernpunkte: Keine Reparaturen durch den Betreiber, das Blatt geht zum Hersteller. Kleine Reparaturen an Overshoes und Erosion Strip sind als minor repair erlaubt, wenn das Blatt darunter unbeschädigt ist.

**86. Nenne die drei Arten von Unwucht.**
Kernpunkte:
- Static: Der Schwerpunkt liegt nicht auf der Drehachse.
- Dynamic: Die Blattschwerpunkte laufen nicht in einer Ebene.
- Aerodynamic: Die Blätter erzeugen ungleichen Schub.

**87. Wie läuft ein blade tracking ab? Welche Toleranzen gelten?**
Kernpunkte:
- Das Flugzeug steht gebremst. Ein Brett innerhalb von ¼ Zoll an den Propellerkreis stellen, den Propeller von Hand drehen, jede Blattspitze markieren.
- Toleranz Metall: maximal 1/16 Zoll. Holz: maximal 1/8 Zoll.

**88. Wie korrigierst du eine statische Unwucht?**
Kernpunkte: Auf einem frei drehenden Gestell prüfen. Gewicht auf der leichten Seite hinzufügen oder auf der schweren Seite entfernen, genau nach Manual.

**89. Was ist genauer: statisches oder dynamisches Auswuchten? Womit wird dynamisch gewuchtet?**
Kernpunkte: Dynamisches Auswuchten ist genauer. Es erfolgt am Flugzeug bei laufendem Motor, mit Schwingungsaufnehmer und Stroboskop bzw. optischem Sensor.

**90. Welche Sicherheitsabstände gelten beim Bodenlauf?**
Kernpunkte: Mindestens 50 ft vor und 150 ft hinter dem Flugzeug.

**91. Was bereitest du vor einem Ground Run vor?**
Kernpunkte:
- Flugzeug gegen den Wind stellen, Chocks vorne und hinten.
- Feuerwehr bzw. Feuerlöscher bereit, Interkom zum Cockpit.
- Tech Log bereit, OAT und QFE notieren, Füllstände prüfen.

**92. Was tust du, wenn beim Ground Run die TGT plötzlich steigt?**
Kernpunkte: Das Triebwerk sofort abstellen und die Ursache suchen.

**93. Warum ist ein Kolbenmotor-Propeller auch im Hangar gefährlich?**
Kernpunkte: Die Magnetzündung ist immer „scharf“. Wird der Propeller gedreht, kann der Motor anspringen. Deshalb den ignition master switch sichern und ein Warnschild anbringen.

**94. Darfst du ein Flugzeug am Propeller schieben?**
Kernpunkte: Nein. Das überlastet die Blattwurzel und kann später im Flug zum Blattbruch führen.

## 17.7 Propeller Storage and Preservation (Level 2)

**95. Warum muss ein stillstehender Propeller konserviert werden?**
Kernpunkte: Im Betrieb schützt das umlaufende Öl vor Korrosion. Im Stillstand bleibt nur ein dünner Film zurück, mit der Zeit droht Korrosion.

**96. Was hat Vorrang: Kalenderzeit oder Flugstunden?**
Kernpunkte: Die Flugstunden-Limits haben Vorrang. Die Kalenderzeit zählt ab Herstellung oder Overhaul.

**97. Wie oft wird typischerweise overhauled? Was gilt für den Spinner?**
Kernpunkte: Typisch alle 5 Jahre. Der Spinner wird on condition gewartet, ohne Kalendergrenze.

**98. Wann muss ein eingelagerter Propeller nicht konserviert werden?**
Kernpunkte: Wenn Herstellung, Overhaul oder der letzte Betrieb weniger als 3 Monate zurückliegt.

**99. Wie oft bewegst du einen Propeller on wing durch?**
Kernpunkte: Unter Dach alle 3 Monate, im Freien monatlich. Jeweils dreimal durch den vollen Verstellbereich, langsam.

**100. Szenario: Ein Propeller stand 8 Monate on wing außer Betrieb. Was ist zu tun? Und nach 14 Monaten?**
Kernpunkte:
- Bei 6 bis 12 Monaten: Einbau- bzw. Funktionsprüfung vor dem Einsatz.
- Bei mehr als 12 Monaten: zerlegen, prüfen und neu fetten.

**101. Was gehört zur Kurzzeitlagerung off wing?**
Kernpunkte:
- Auf Schäden prüfen, Blätter mit milder Seife reinigen.
- Korrosionsschutz auf Stahlteile an der Blattwurzel.
- Tip protectors aufsetzen, in Polyethylen einwickeln.
- Nabe mit Systemöl einölen, slip ring abdecken.
- Dichtungen über 10 Jahre entsorgen.

**102. Wie oft wird bei Langzeitlagerung off wing durchbewegt und neu konserviert?**
Kernpunkte: Alle 6 Monate. Ablauf: 500 bis 600 cm³ Öl einfüllen, die Blätter 4 bis 5 Mal durchbewegen.

**103. Was tust du bei der Entkonservierung nach mehr als 5 Jahren Lagerung?**
Kernpunkte:
- Gummiteile ersetzen, innen auf Korrosion prüfen.
- Spinner und De-Icing prüfen.
- Konservierungsöl ablassen, O-Ringe prüfen, auf den clock angle achten.

**104. Fallenfrage: Darf man Composite-Blätter zum Schutz einölen?**
Kernpunkte: Nein. Öl und Fett können die Delamination fördern.

**105. Wie lagert man Holzpropeller?**
Kernpunkte: Waagerecht, damit sich die Feuchtigkeit gleichmäßig verteilt – sonst entsteht Unwucht. Im klimatisierten Raum lagern, Metallteile konservieren.

**106. Wo wird das Durchbewegen dokumentiert?**
Kernpunkte: Im Propeller Log Book.
