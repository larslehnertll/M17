# Modul 16 – Piston Engine · Lernskript nach EASA Part-66 Syllabus

Grundlage ist das Quellbuch „Module 16 – Piston Engine“, gegliedert nach EASA Part-66, Appendix I, Modul 16. Die Erklärungen sind auf Deutsch. **Englische Originalbegriffe stehen fett**, so wie sie in der Prüfung vorkommen.

| Syllabus | Thema | Level B1 |
|---|---|---|
| 16.1 | Fundamentals | 2 |
| 16.2 | Engine Performance | 2 |
| 16.3 | Engine Construction | 2 |
| 16.4 | Engine Fuel Systems (Carburettors, Fuel Injection, Electronic Engine Control) | 2 |
| 16.5 | Starting and Ignition Systems | 2 |
| 16.6 | Induction, Exhaust and Cooling Systems | 2 |
| 16.7 | Supercharging/Turbocharging | 2 |
| 16.8 | Lubricants and Fuels | 1 |
| 16.9 | Lubrication Systems | 2 |
| 16.10 | Engine Indication Systems | 2 |
| 16.11 | Powerplant Installation | 2 |
| 16.12 | Engine Monitoring and Ground Operation | **3** |
| 16.13 | Engine Storage and Preservation | 2 |
| 16.14 | Alternate Piston Engine Constructions (Hybrid/Electric) – neu | 1 |

> Bitte die Levels mit der aktuell gültigen Fassung von Part-66 Appendix I abgleichen.
> - Level 1: mit den Grundzügen vertraut sein.
> - Level 2: Theorie verstehen, beschreiben und einfache Formeln anwenden können.
> - Level 3: vertiefte Kenntnis; Ergebnisse deuten und Abhilfe schaffen können.

Zu jedem Submodul gibt es Vorlesungen als MP3, auf Englisch (`vorlesung/mp3_en`) und auf Deutsch (`vorlesung/mp3_de`, rein deutsch).

---

## 16.1 Fundamentals – Grundlagen

**Syllabus:** mechanical, thermal and volumetric efficiencies; operating principles (2-stroke, 4-stroke, Otto, Diesel, rotary/Wankel); piston displacement and compression ratio; engine configuration and firing order.

### Wirkungsgrade
- **Thermal efficiency**: Anteil der Wärmeenergie des Kraftstoffs, der zu Arbeit wird. Typisch sind 25–35 %. Den größten Verlust hat das Abgas.
- **Mechanical efficiency** = **brake horsepower (BHP)** / **indicated horsepower (IHP)**. Typisch sind etwa 85–90 %.
  - **Friction horsepower** = IHP − BHP.
- **Volumetric efficiency**: tatsächlich angesaugte Luftmasse im Verhältnis zur theoretischen Füllung.
  - Bei Saugmotoren liegt er unter 100 %.
  - Über 100 % ist er nur mit **supercharging** möglich.

### Arbeitsverfahren
- **Four stroke (Otto)**:
  - Takte: intake, compression, power, exhaust.
  - Ein Arbeitsspiel dauert 720° Kurbelwinkel, also zwei Umdrehungen.
  - Die Nockenwelle dreht mit halber Kurbelwellendrehzahl.
- **Valve timing**:
  - Das Einlassventil öffnet vor OT (**valve lead**).
  - Das Auslassventil schließt nach OT (**valve lag**).
  - **Valve overlap** liegt um den oberen Totpunkt (OT, **TDC**) zwischen Auslass- und Ansaugtakt.
- Die Zündung erfolgt etwa 20–35° vor OT im Verdichtungstakt.
- Während Verdichtung und Arbeitstakt sind beide Ventile geschlossen.
- **Two stroke**:
  - Gaswechsel über Schlitze (**ports**).
  - Die Ringe sind gegen Verdrehen gesichert (**pinned**), damit die Ringenden nicht in die Schlitze greifen.
  - Es gibt keine Ölabstreifringe.
- **Diesel**: Selbstzündung durch Verdichtungswärme, keine Zündkerzen.
- **Wankel**:
  - Das Gehäuse ist eine **Epitrochoide** (Achterform), nicht elliptisch.
  - Ein dreieckiger Kolben läuft darin.
  - An jeder der drei Flanken laufen alle vier Takte ab.
  - Pro Kolbenumdrehung gibt es drei Arbeitstakte, pro Exzenterwellenumdrehung einen je Läufer.

### Hubraum und Verdichtung
- **Displacement** = Kolbenfläche × Hub × Zylinderzahl.
  - Beispiel aus dem Buch: Sechszylinder mit etwa 471 in³.
- **Compression ratio** = Gesamtvolumen (bei UT) / Verdichtungsvolumen (bei OT).
  - Es ist ein **Volumenverhältnis**, nicht Hubraum / Verdichtungsraum.

### Bauformen und Zündfolge
- Bauformen: in-line, V, **horizontally opposed** (Boxer), radial.
- Links, rechts und die Zylindernummern werden **immer von hinten** (vom Cockpit aus) betrachtet.
  - Bei Lycoming ist Zylinder 1 **rechts vorne**.
  - Bei Continental ist Zylinder 1 **rechts hinten**.
- Typische Zündfolgen:
  - Vierzylinder-Boxer: 1-3-2-4.
  - Neunzylinder-Stern: 1-3-5-7-9-2-4-6-8 (ungerade Zylinderzahl je Stern).

### Fehler im Quellbuch
1. „Kraft über 15 t (30.000 psi)“: 30.000 ist eine **Kraft in lbf**, kein Druck.
   - Der Spitzendruck im Zylinder liegt bei einigen hundert bis etwa 1.000 psi.
2. Wankelgehäuse: Es ist nicht „elliptisch“, sondern eine **Epitrochoide**.
   - Es laufen alle vier Takte ab, nicht „drei von vier pro Umdrehung“.
3. Die Antworten zu den Übungsfragen sind im Scan unleserlich. Sie sind in der Vorlesung ergänzt.

### Prüfungsfallen
- **Detonation**: beginnt mit dem normalen Funken, dann explodiert das Restgemisch.
- **Pre-ignition**: Zündung vor dem Funken an einem heißen Punkt (**hot spot**).

---

## 16.2 Engine Performance – Triebwerksleistung

**Syllabus:** power calculation and measurement; factors affecting engine power; mixtures/leaning, pre-ignition.

- 1 **hp** = 33.000 ft·lbf/min = 550 ft·lbf/s ≈ 746 W.
- **BHP** = Drehmoment (lbf·ft) × rpm / 5.252.
- **IHP** = PLANK / 33.000. Dabei gilt:
  - **P** = mittlerer indizierter Druck (**IMEP**)
  - **L** = Hub
  - **A** = Kolbenfläche
  - **N** = Arbeitsspiele pro Minute (rpm / 2 beim Viertakter)
  - **K** = Zylinderzahl
- Die Leistung wird mit dem Prüfstand (**dynamometer**) bzw. dem **torquemeter** gemessen. Der torquemeter gibt die genaueste Leistungsanzeige.
- **Factors affecting power**: Höhe, Temperatur und Luftfeuchte.
  - Alle drei verringern die Luftdichte und damit die Leistung.
  - Beim Vergasermotor machen alle drei das Gemisch fetter.
  - Gesetz nach dem Buch: **Charles's law**.
- **Carburettor heat**: Die warme Luft ist weniger dicht. Das Gemisch wird fetter, Drehzahl und Leistung sinken.
- **Mixtures**:
  - Stöchiometrisch etwa 14,7:1. Das Buch nennt 15:1 bzw. 0,067.
  - **Best power** ist fetter als stöchiometrisch.
  - **Best economy** ist magerer.
  - Die höchste Temperatur entsteht beim stöchiometrischen Gemisch, nicht die höchste Leistung.
- Gemisch nach Betriebszustand: im Leerlauf fett, im Reiseflug mager, beim Start fett (Kühlung).
- **Ignition timing**:
  - Zu spät (**retarded**): EGT steigt.
  - Zu früh (**advanced**): EGT sinkt, CHT steigt, Klopfgefahr.
- **Leaning**: Man magert nach EGT ab (**peak EGT**), dann auf der fetten oder mageren Seite nach Herstellerangabe.

### Fehler im Quellbuch
- Unter **pre-ignition** nennt das Buch Wasser im Verteiler und Kriechströme (**carbon tracking**). Das ist eigentlich **cross firing**, also eine Fehlzündung in der Zündanlage.
  - Klassische Definition: Zündung durch einen **hot spot** vor dem Funken.

---

## 16.3 Engine Construction – Aufbau des Motors

**Syllabus:** crankcase, crankshaft, camshafts, sumps; accessory gearbox; cylinder and piston assemblies; connecting rods, inlet and exhaust manifolds; valve mechanisms; propeller reduction gearboxes.

### Kurbelgehäuse und Kurbelwelle
- **Crankcase**: meist zweiteilig aus Aluminiumguss. Es trägt Kurbelwelle, Nockenwelle und Zylinder.
- **Crankshaft**: Teile sind **main journal**, **crankpin** und **crank cheek** (web).
  - Gegengewichte für die statische Wuchtung.
  - **Dynamic dampers** (Pendelgewichte) gegen Drehschwingungen.
- **Camshaft**: dreht mit halber Kurbelwellendrehzahl. Das Nockenwellenrad ist deshalb doppelt so groß.
- **Cam ring** (Stern):
  - Drehzahl = 1 / (2 × Anzahl der Nockenbahnen).
  - Nockenzahl „plus eins“: gleiche Drehrichtung. „Minus eins“: Gegenrichtung.
- **Accessory gearbox**: treibt Magnetzünder, Pumpen, Generator, Drehzahlmesser usw. an.

### Zylinder, Kolben, Pleuel
- **Cylinder**: Laufbuchse aus Stahl, darauf ein Kopf aus Aluminium.
  - Am Auslassventil sitzen die meisten Kühlrippen.
  - Laufbuchsen können nitriert, verchromt oder Nickel-SiC-beschichtet sein. **Choke bore**: Die Bohrung ist oben enger.
  - In verchromten Laufbuchsen keine verchromten Ringe verwenden.
- **Piston rings**: oben **compression rings**, darunter **oil control rings** und unten ggf. der **oil wiper**.
- **Connecting rods**:
  - **Plain** bei Boxermotoren.
  - **Master and articulated rods** bei Sternmotoren.
  - **Fork and blade** bei V-Motoren.

### Ventiltrieb
- **Valve mechanism**: Nocke → **tappet/lifter** (oft hydraulisch) → **push rod** → **rocker arm** → **valve**.
- Auslassventile sind oft natriumgefüllt (**sodium-filled**) zur Kühlung. Die Sitze sind mit **Stellite** gepanzert.
- Zwei Ventilfedern, gegenläufig gewickelt. Sie:
  - verhindern das Aufschwingen (**surge**),
  - verhindern, dass sich die Windungen verhaken,
  - dienen als Reserve, wenn eine Feder bricht.
- **Valve clearance**: Bei Sternmotoren mit festen Stößeln wird es kalt eingestellt. Hydraulische Stößel arbeiten ohne Spiel. Das **dry tappet clearance** wird nur beim Zusammenbau geprüft.

### Propeller-Untersetzungsgetriebe
- **Spur and pinion**: Der Propeller dreht **entgegengesetzt** zur Kurbelwelle.
- **Planetary** mit feststehendem Hohlrad: **gleiche** Drehrichtung.

### Fehler im Quellbuch
1. Das Buch nennt in der Syllabus-Tabelle „airframe symmetry“. Das gehört zu Modul 11, nicht zu Modul 16.
2. Antwort 3-15 ist falsch: Nicht „spur planetary“, sondern **spur and pinion** dreht den Propeller entgegengesetzt.

---

## 16.4 Engine Fuel Systems – Kraftstoffanlagen

**Syllabus:** carburettors (types, construction, principles, icing and heating); fuel injection systems (types, construction, principles); electronic engine control (FADEC, system layout and components).

### Vergaser
- Eine Kraftstoffzumessanlage muss **meter** (zumessen) und **atomise** (zerstäuben).
- Der Durchfluss durch eine Düse (**jet**) hängt von Querschnitt, Druckdifferenz und Viskosität ab.
- **Float carburettor**: Schwimmerkammer, Lufttrichter (**venturi**), **main metering jet**, **discharge nozzle**, **air bleed**, **throttle valve**.
- Fehler an der Schwimmerkammer:
  - Zu niedriger Kraftstoffstand gibt ein mageres Gemisch.
  - Ein undichter Schwimmer gibt ein fettes Gemisch.
- Teilsysteme:
  - **Idle system**
  - **Accelerating pump**: arbeitet beim schnellen Öffnen der Drosselklappe.
  - **Power enrichment / economizer**: arbeitet bei hoher Leistung.
  - **Mixture control**
  - **Idle cut-off**
- **Pressure carburettor**: Luftzumesskraft gegen Kraftstoffzumesskraft (Membranen). Er arbeitet in jeder Fluglage und ist weniger vereisungsanfällig.

### Vergaservereisung
- Arten:
  - **Fuel evaporation ice**: tritt schon bei etwa +30 °C Außentemperatur und hoher Luftfeuchte auf, am häufigsten bei geringer Leistung.
  - **Throttle ice**
  - **Impact ice**
- **Carburettor heat**: warme Luft vom Abgaswärmetauscher. Sie ist **ungefiltert**, deshalb am Boden nur kurz verwenden.
  - Sie verringert die Leistung und macht das Gemisch fetter.
  - Ein zu großer Drehzahlabfall bei der Prüfung kann auf ein Leck im Abgas hinweisen.

### Einspritzung
- **RSA (Precision/Bendix)**: misst die **Luftmenge** über die Druckdifferenz an Venturi und Staurohr. Bestandteile: Servoregler, Verteiler (**flow divider**), Düsen.
- **Continental (TCM)**: Die motorgetriebene Pumpe liefert einen **drehzahlabhängigen** Druck. Bestandteile: fuel/air control unit, manifold valve, Düsen.
- Düsenleitungen müssen vom richtigen Typ und der richtigen Länge sein. **Düsen nie mit Draht reinigen.**
- **Flow divider**: Der Druck dort dient als Durchflussanzeige.

### Elektronische Motorregelung
- **FADEC**: Steuergerät (**ECU**), Sensoren (MAP, rpm, Temperaturen, Kurbelwellenstellung), elektronisch gesteuerte Einspritzventile und Zündung.
  - Der Zündzeitpunkt ist variabel und nicht von Hand einstellbar.
  - Meist ist die Steuerung redundant (zwei Kanäle) und mit Notstromversorgung ausgelegt.

### Fehler im Quellbuch
- Antwort 4-17 (RSA): „metered fuel pressure decreases with rpm“ ist falsch.
  - Mit steigendem Durchfluss steigt der Druck am Verteiler.
  - Geregelt wird die **Differenz** zwischen unmetered und metered fuel pressure, verhältnisgleich zum Luftdurchsatz.
- Seitenkopf „ATA 21“ auf mehreren Seiten: Druckfehler.

---

## 16.5 Starting and Ignition Systems – Anlass- und Zündanlagen

**Syllabus:** starting systems, pre-heat systems; magneto types, construction and principles; ignition harnesses, spark plugs; low and high tension systems.

### Anlasser und Vorwärmung
- Der Anlasser ist ein **Series wound DC motor**:
  - Hohes Anfahrdrehmoment.
  - Die Drehzahl steigt mit der Spannung und sinkt mit der Last.
- Bestandteile: Ritzel (**Bendix drive**) oder Kupplung, Anlasserrelais (**solenoid**).
- Den Kommutator **nie mit Schmirgelleinen** reinigen.
- Einschaltdauer begrenzt, danach Abkühlzeit.
- **Pre-heat**:
  - Heißluftgebläse, elektrische Heizplatten am Ölsumpf, Heizbänder an den Zylindern.
  - Nötig bei Kälte für Ölfluss und Verdampfung.

### Magnetzünder
- Er hat drei Kreise:
  - **magnetic circuit**: drehender Dauermagnet, Polschuhe, Kern.
  - **primary circuit**: Primärwicklung, Unterbrecher (**breaker points**) und Kondensator (**capacitor**).
  - **secondary circuit**: Sekundärwicklung, Verteilerläufer, Verteilerscheibe, Zündkabel, Zündkerze.
- **E-gap**: Winkel kurz nach der Neutralstellung, bei dem die Kontakte öffnen. Dort ist der Primärstrom am größten.
- Der Kondensator verhindert Abbrand an den Kontakten und beschleunigt den Feldzusammenbruch.
- Drehzahlen:
  - Magnetzünderdrehzahl = Zylinderzahl / (2 × Polzahl) × Kurbelwellendrehzahl.
  - Verteilerdrehzahl = halbe Kurbelwellendrehzahl.
- Ein vierpoliger Magnet gibt 4 Flussspitzen und 4 Funken pro Umdrehung.
- Zündschalter:
  - In Stellung **OFF** ist der Schalter **geschlossen**. Der Primärkreis liegt dann an Masse (**P-lead**).
  - Ein gebrochener **P-lead** gibt einen **hot magneto**, der Motor kann zünden.
- Anlasshilfen:
  - **Impulse coupling**: starker und **später** Funken bei Anlassdrehzahl.
  - Alternativ ein **retard breaker** mit **shower of sparks**.
  - Beim Start ist der Magnetzünder ohne Anlasshilfe an Masse gelegt.
- Zündsysteme:
  - **High tension**: Hochspannung entsteht im Magnetzünder.
  - **Low tension**: Niederspannung im Kabel, je eine Transformatorspule an jeder Kerze. Vorteil: kein Überschlag in der Höhe.

### Zündkerzen und Zündkabel
- **Spark plugs**: Wärmewert beachten.
  - **Hot plug** für kühle Motoren.
  - **Cold plug** für heiße Motoren.
- Ablagerungen: verbleit, verrußt, verölt.
- Die Kerzen beim Reinigen tauschen (oben ↔ unten, Seite ↔ Seite).
- **Ignition harness**: abgeschirmte Zündkabel gegen Funkstörungen.

### Fehler im Quellbuch
1. Die maximale Anlasserdauer gibt das Buch mit 1 min an. Viele Hersteller schreiben etwa 30 s vor, danach mehrere Minuten Abkühlen.
2. Die Antwort zum Sekundärkreis führt „coil“ doppelt auf.
3. Das Erden des zweiten Magnetzünders beim Start wird kaum betont.

---

## 16.6 Induction, Exhaust and Cooling Systems – Ansaug-, Abgas- und Kühlsysteme

**Syllabus:** induction systems incl. alternate air systems; exhaust systems; engine cooling systems – air and liquid.

### Ansaugsystem
- Weg der Luft: Lufteinlass (**air scoop**), Luftfilter, Vergaservorwärmklappe bzw. **alternate air door**, Vergaser oder Drosselklappengehäuse, Ansaugrohre.
- Eine kleine Ablassbohrung (**drain**) lässt übergelaufenen Kraftstoff und Öl ab.
- **Alternate air** bei Einspritzern:
  - Die Klappe öffnet selbsttätig per Unterdruck oder Magnet, wenn der Filter verstopft (Vereisung).
  - Folge: leichter Ladedruckverlust.

### Abgasanlage
- **Exhaust**:
  - Krümmer, Schalldämpfer (**muffler**) mit Heizmantel (**heater shroud**) für Kabinen- und Vergaserheizung.
  - Kleine Anlagen haben ein offenes Abgasrohr (**short stack**).
- Gefahr: Ein Riss im Schalldämpfer bringt **Kohlenmonoxid (CO)** in die Kabine. Deshalb Druckprüfung, CO-Melder.
- Abgasteile **nie mit Bleistift anzeichnen**, denn Kohlenstoff macht das Metall spröde (Risse). Kreide oder Spezialstift verwenden.
- Die **slip joints** müssen leichtgängig sein. Die Schellen gehören zu den Hauptschadensstellen.

### Kühlung
- **Air cooling**: Rippen vergrößern die Fläche. Leitbleche (**baffles**) und Dichtlippen (**baffle seals**) zwingen die Luft durch die Rippen.
  - Es gilt **pressure cooling**: oben Überdruck, unten Unterdruck.
  - Verschlissene Dichtlippen führen zu schleichender Überhitzung.
- **Cowl flaps**: am Boden und beim Start offen, im Reiseflug geschlossen.
- **Liquid cooling**: z. B. Rotax 912 mit flüssigkeitsgekühlten Köpfen.
  - Vorteile: gleichmäßige Temperatur, weniger Kälteschock.
  - Nachteile: Gewicht, Luftwiderstand des Kühlers, Gefahr bei Leck.

### Fehler im Quellbuch
1. „Fins increase heat transfer by radiation“ ist falsch. Rippen wirken hauptsächlich über **Konvektion** an die Kühlluft.
2. Die Wärmebilanz unterscheidet sich zwischen 16.1 und 16.6. Merksatz: Ein Viertel bis ein Drittel wird Arbeit, der größte Verlust ist das Abgas.

---

## 16.7 Supercharging/Turbocharging – Aufladung

**Syllabus:** principles and purpose and effects on engine parameters; construction and operation; system terminology; control systems; system protection.

### Zweck und Wirkung
- Aufladung verdichtet die Ansaugluft. Damit wird die Leistung in der Höhe gehalten (**turbo normalised**) oder über die Leistung auf Meereshöhe hinaus gesteigert (**ground boosted**).
- Sie erhöht Ladedruck, Ladungstemperatur und Klopfgefahr.
  - Deshalb haben aufgeladene Motoren ein niedrigeres Verdichtungsverhältnis, brauchen hochoktanigen Kraftstoff und ein fettes Gemisch bei hoher Leistung.

### Bauarten
- **Supercharger**: mechanisch über die Kurbelwelle angetrieben, mit Zahnradübersetzung, Laufrad (**impeller**) und Diffusor.
  - Der **Diffuser** senkt die Geschwindigkeit und erhöht den Druck.
- **Turbocharger**: Turbine und Verdichter auf einer gemeinsamen Welle, angetrieben vom Abgas.
  - Das Abgas wird vor der Turbine in einer **konvergenten Düse** beschleunigt.
  - Die Lager werden mit Motoröl geschmiert.

### Abgasbypassventil (Wastegate)
- **Wastegate** geschlossen: mehr Abgas durch die Turbine, mehr Ladedruck.
- Der **Öldruck schließt** das wastegate, eine **Feder öffnet** es.
  - Bei Öldruckausfall öffnet es, der Ladedruck geht verloren.
  - Klemmt das **wastegate geschlossen**, droht **overboost**.

### Regler
- **Lycoming**:
  - **Density controller**: misst Druck **und** Temperatur der **upper deck**-Luft und arbeitet nur bei Vollgas.
  - **Differential pressure controller**: vergleicht deck pressure mit MAP. Er arbeitet bei Teillast und verringert **bootstrapping**.
- **Continental/Cessna**:
  - **Absolute pressure controller**
  - **Variable absolute pressure controller**: an den Leistungshebel gekoppelt.
  - **Pressure ratio controller**: für große Höhe.
  - **Rate-of-change controller**: verhindert **overshoot**.
- **Manifold pressure relief valve**: sitzt im **upper deck** vor der Drosselklappe und **nicht** im Ansaugrohr, damit das Gemisch nicht gestört wird.
- **Intercooler**: kühlt die Ladeluft. Das ergibt höhere Dichte und weniger Klopfgefahr.

### Begriffe
- **Critical altitude**: größte Höhe, in der die festgelegte Leistung bzw. der festgelegte MAP noch gehalten wird.
- **Deck pressure**: Druck zwischen Verdichter und Drosselklappe.
- **Overboost**: MAP über dem Grenzwert.
- **Overshoot**: kurzes Überschießen beim schnellen Gasgeben.
- **Bootstrapping**: instabiles, selbstverstärkendes Wandern des MAP.
- **Turbo lag**: Verzögerung des Ladedrucks.

### Schutz der Anlage
- Abkühlzeit vor dem Abstellen, sonst **coking** (verkoktes Öl in der Lagerung).
- Grenzwert für die **TIT**.
- Abgaslecks am Turbo sind eine Brandgefahr.

### Fehler im Quellbuch
- Antwort 7-6: „Intercooler erwünscht, wenn auch Kabinenbedruckung“. Das ist zu eng. Der Hauptzweck ist die **Ladeluftkühlung für den Motor**: Dichte, Leistung und Klopfschutz.

---

## 16.8 Lubricants and Fuels – Schmier- und Kraftstoffe (Level 1)

**Syllabus:** properties and specifications; fuel additives; safety precautions.

### Öl
- Aufgaben des Öls:
  - schmieren
  - kühlen
  - abdichten
  - reinigen
  - Korrosionsschutz
  - dämpfen
  - Hydraulikflüssigkeit (Propellerregler, wastegate, Hydrostößel)
- **Viscosity** sinkt mit der Temperatur. Ein hoher **viscosity index (VI)** bedeutet eine geringe Änderung. Gemessen wird in **Saybolt Universal Seconds**.
- **Aviation grade ≈ 2 × SAE**:
  - 80 ≈ SAE 40
  - 100 ≈ SAE 50
  - 120 ≈ SAE 60
- **Multigrade** (z. B. 15W-50): besserer Kaltstart.
- Kennwerte: **flash point**, **fire point**, **pour point**, **cloud point**.
- Ölarten:
  - **Straight mineral oil**: für das Einlaufen (**break-in**), etwa die ersten 50 h.
  - **Ashless dispersant (AD)**: hält Verunreinigungen in der Schwebe. Es ist aschefrei, also keine Glühzündung durch Asche.
  - **Kein Autoöl** (es enthält metallische Detergentien).
- Beim Wechsel von Mineralöl auf AD löst das AD-Öl den Schlamm. Folge: verstopfte Kanäle und Filter.

### Kraftstoff
- **Avgas**-Farben:
  - **100LL blau**
  - 100 grün
  - 80 rot
  - Jet fuel ist klar bis strohgelb.
  - Unverbleite Sorten (UL91, UL94 …) sind oft ungefärbt.
- **Octane number**: Isooktan = 100, n-Heptan = 0.
  - **Performance number** > 100.
  - Eine niedrigere Sorte als vorgeschrieben ist verboten (Klopfen).
- **Volatility**:
  - Gemessen als **Reid vapour pressure** bei 100 °F. Avgas liegt etwa bei 5,5–7 psi.
  - Hoher Dampfdruck bedeutet hohe Flüchtigkeit: leichter Start, aber **vapour lock** und Vergaservereisung.
  - Niedriger Dampfdruck bedeutet schlechten Start und schlechte Verteilung.
- Kennwerte:
  - Avgas: Heizwert ≈ 43,5 MJ/kg, Dichte ≈ 0,72 kg/l, Gefrierpunkt ≤ −58 °C.
  - **Jet fuel**: weniger Energie pro kg, aber **mehr pro Liter** (Dichte ≈ 0,8).
  - Jet fuel im Ottomotor bedeutet schwere Detonation.
- **Additives**:
  - **TEL** (Bleitetraethyl) erhöht die Klopffestigkeit.
  - **EDB** (Ethylendibromid) fängt das Blei.
  - Dazu Farbstoffe, Antioxidantien, Korrosionsinhibitoren und **FSII**.
- **Mogas**: nur mit STC bzw. Freigabe. Kein Ethanol. Höherer Dampfdruck.
- **ADI** (Wasser-Methanol): Klopfschutz bei Startleistung.

### Sicherheit
- **Bonding**-Reihenfolge:
  1. Flugzeug an Erde
  2. Tankwagen an Flugzeug
  3. Zapfpistole an Flugzeug
  4. erst dann den Deckel öffnen
- Kraftstoffdämpfe sind schwerer als Luft.
- Proben ablassen (**fuel drain**).
- Schutzausrüstung (Blei, Benzol).
- Altöl ist Sondermüll.

### Fehler im Quellbuch
1. Der Dampfdruck-Zusammenhang ist an einer Stelle verdreht. Richtig: **hoch = flüchtig**.
2. Der Energievergleich zu Jet fuel trennt pro kg und pro Liter nicht.
3. Die alten Sorten 100/130 und 80/87 sind weitgehend historisch.

---

## 16.9 Lubrication Systems – Schmiersysteme

**Syllabus:** system operation/lay-out and components.

### Bauarten
- **Pressure lubrication**, ergänzt durch Spritzöl (**splash**).
- **Wet sump**:
  - Das Öl liegt im Kurbelgehäuse.
  - Typisch für Boxermotoren.
  - Ansaugrohre durch den Sumpf wärmen das Gemisch vor.
- **Dry sump**:
  - Eigener Ölbehälter.
  - Am häufigsten bei **größeren** Motoren.
  - Die **Scavenge pump** fördert mehr als die Druckpumpe (Luft und Schaum im Rücklauf).
- **Oil tank**:
  - Ausdehnungsraum mindestens 10 % bzw. 0,5 gal.
  - **Hopper** zum schnellen Warmwerden.
  - Ein **Standpipe** hält eine Reserve für **feathering**.

### Bauteile
- **Pumps**: Zahnrad- oder Gerotorpumpe, also Verdrängerpumpen. Antrieb über Kurbelwelle bzw. Zubehörgetriebe.
- **Full-flow filter**:
  - Sitzt **zwischen Pumpe und Lagern**.
  - Hat ein **bypass valve** für verstopften Filter oder kaltes Öl.
  - **Canister filter**: austauschbarer Einsatz. **Spin-on**: Wegwerfdose.
- **Pressure relief valve**: einstellbar nach **maintenance manual**. Schraube rein heißt mehr Druck.
- **Oil cooler**:
  - Das Thermostatventil (**oil temperature regulator / viscosity valve**) lässt kaltes Öl am Kern vorbei und schickt heißes Öl hindurch.
  - Das **surge protection valve** (dry sump) leitet Öl mit Überdruck am Kühler vorbei **zum Tank**.
- **Breather**: entlüftet das Kurbelgehäuse.
  - Eine Bohrung oder ein Schlitz (**whistle slot**) schützt gegen Zufrieren.
  - Die Durchblasgase heißen **blow-by**.

### Hydraulic lock
- Öl sickert an den Ringen vorbei in die unteren Zylinder (Stern- oder hängende Motoren).
- Vor dem Start den Propeller durchdrehen.
- Bei Blockade die Kerze herausnehmen und ablassen. **Nie rückwärts drehen.**

### Wartung
- Ölwechsel und Filter alle **50 h / 4 Monate**. Mit nur einem Sieb etwa alle 25 h.
- Den Filter aufschneiden und auf Späne prüfen.
- **SOAP** (Ölanalyse):
  - Entscheidend ist der Verlauf.
  - Ein konstanter Aluminiumwert bedeutet normalen Verschleiß.
  - Zuordnung: Fe → Zylinder, Nockenwelle. Al → Kolben, Gehäuse. Cr → Ringe. Cu → Buchsen.
- **Chip detector**:
  - Magnetisch oder elektrisch mit Warnleuchte.
  - **Fuzz burning**: Erlischt die Leuchte, war es eine Fehlanzeige.
- Öldruck muss nach dem Start innerhalb von 30 s anliegen, bei Kälte innerhalb von 60 s.

### Fehler im Quellbuch
1. Antwort 9-3 („Kurbelwelle **oder** Zubehörgetriebe“): Letztlich treibt immer die Kurbelwelle an.
2. Die Begriffe der Ölkühlerventile werden uneinheitlich verwendet. Halte dich an die Funktion.

---

## 16.10 Engine Indication Systems – Triebwerksanzeigen

**Syllabus:** engine speed; cylinder head temperature; coolant temperature; oil pressure and temperature; exhaust gas temperature; fuel pressure and flow; manifold pressure.

### Farbmarkierungen
- **Grün**: normal.
- **Gelb**: Vorsicht, überhöht, aber nicht dringend.
- **Roter Strich**: Grenzwert.
- **Roter Bogen**: Bereich nicht dauerhaft nutzen.
- **Blau**: z. B. Sparbereich.
- **Weiße slippage mark**: zeigt, ob sich das Glas verdreht hat.

### Drehzahl
- **Tachometer**:
  - mechanisch mit **drag cup** (Wirbelstrom)
  - elektrisch mit **tach generator** (Drehstrom) und Synchronmotor
  - elektronisch (Impulse)
- Ein schmaler werdender grüner Bogen nahe dem roten Strich bedeutet Drehzahlgrenzen, die sich mit der Höhe ändern (laut Buch).

### Ladedruck und Drehmoment
- **MAP gauge**:
  - Dosenmessgerät, zeigt den **absoluten** Druck.
  - Im Stand zeigt es den Umgebungsdruck (z. B. 29,92 inHg).
  - Abhängig von Umgebungsdruck, rpm und Drosselklappe.
  - Vergaservereisung senkt den MAP. Mit Konstant-Drehzahl-Propeller bleibt die rpm gleich.
- **Torquemeter**: genaueste Leistungsanzeige. Bei Sternmotoren hydraulisch am feststehenden Hohlrad.

### Temperaturen
- **EGT**:
  - Thermoelement **Chromel-Alumel**.
  - Hauptzweck: **Gemisch einstellen** (peak EGT).
  - Leitungen nicht kürzen.
  - Ohne EGT den Höchstwert mit Tachometer oder Fahrtmesser suchen.
- **TIT**: bei Turbomotoren.
- **CHT**:
  - Thermoelement **Eisen-Konstantan**, Bajonett- oder Unterlegscheibenfühler.
  - Sitzt am **heißesten Zylinder**.
  - Rote Linie etwa 460–500 °F.
- **Oil temperature**: am **Motoreintritt**, nach dem Kühler. Widerstandsgeber mit Brücke oder Kreuzspulmesswerk.
- **Coolant temperature**: Widerstandsgeber am Kühlmittelaustritt.

### Druck und Durchfluss
- **Oil pressure**:
  - **Bourdon tube** oder elektrischer Geber.
  - Drosselstelle in der Leitung.
  - Der Betriebsstundenzähler läuft oft über einen Öldruckschalter.
- **Fuel pressure**: am **Vergasereintritt** gemessen. Bei Einspritzern am Verteiler.
- **Fuel flow** (Continental, druckbasiert):
  - **Verstopfte Düsen zeigen erhöhten Durchfluss** an, weil der Druck steigt.
  - Ein Leck zeigt zu wenig an.
  - Echte Durchflussmesser arbeiten mit Turbinenrad und Impulsen.

### Weitere Anzeigen
- **Carburettor air temperature**: Hohe CAT bedeutet Klopfgefahr.
- **Ammeter**: zeigt Entladen, wenn der Verbrauch über der Generatorleistung liegt.

### Fehler im Quellbuch
- Die Antworten des Buches zum verengten grünen Bogen und zum Öldruck-Betriebsstundenzähler sind nur **eine** Variante. Andere Flugzeuge haben andere Schaltungen.

---

## 16.11 Powerplant Installation – Einbau des Triebwerks

**Syllabus:** configuration of firewalls, cowlings, acoustic panels, engine mounts, anti-vibration mounts, hoses, pipes, feeders, connectors, wiring looms, control cables and rods, lifting points and drains.

### Brandschott und Verkleidung
- **Firewall**:
  - Edelstahl oder Titan.
  - **Fireproof** heißt 2.000 °F für 15 min. **Fire resistant** heißt 5 min.
  - Durchführungen müssen abgedichtet sein, um bei Feuer **Rauch oder Dämpfe** fernzuhalten (Buchantwort). Sie müssen auch Flammen aufhalten.
- **Cowling** – drei Aufgaben laut Buch:
  1. **aerodynamic function**
  2. **engine cooling**
  3. **establishing correct pneumatic pressures**
  - Vor dem Flug alle Verschlüsse (**Camloc/Dzus**) prüfen.
- **Acoustic panels**: feuerbeständig, ölgetränkte Teile ersetzen.

### Lagerung des Motors
- **Engine mount**:
  - Geschweißtes CrMo-Stahlrohr (4130).
  - An Schweißnähten auf Risse prüfen (Farbeindring- oder Magnetpulverprüfung).
- **Dynafocal mount**: Die Gummilager zeigen auf den Schwerpunkt von Motor und Propeller.
- **Anti-vibration mounts**:
  - Gummi altert: wird hart, reißt, quillt durch Öl, sackt ab.
  - Vorgeschriebenes Drehmoment einhalten.
  - **Bonding straps** sind nötig, weil die Gummilager den Motor elektrisch trennen (Anlasserstrom, Funkstörungen).

### Leitungen
- **Hoses**:
  - Zwischen Brandschott und Motor biegsam, **keine starren Rohre**, weil sich der Motor auf den Lagern bewegt.
  - 5–8 % Durchhang.
  - Die **lay line** zeigt eine Verdrehung an.
  - **Fire sleeve** in der Brandzone.
- Farbcodes: Kraftstoff rot, Öl gelb, Hydraulik blau-gelb, Feuerschutz braun.
- **Wiring looms**:
  - Oberhalb von Flüssigkeitsleitungen verlegen.
  - **Drip loops**.
  - **Cushion clamps**: Der Gummi zerfällt mit der Zeit (Buchantwort). In der Brandzone feuerbeständige Polster verwenden.

### Bedienung, Heben, Abläufe
- **Controls**:
  - **Push-pull rods** können drücken und ziehen. Geflochtene Seile (**braided cables**) können **nur ziehen**.
  - Voller Weg mit Federweg (**cushion**) an beiden Anschlägen.
  - Das Gewinde der Gelenkköpfe muss im Prüfloch sichtbar sein.
- **Lifting**:
  - Nur an den Anschlagpunkten heben.
  - Vorher **alles** abklemmen und aus dem Weg räumen.
  - Das Heck abstützen, weil sich der Schwerpunkt verschiebt.
- **Drains**: nie verschließen. Austretende Flüssigkeit ist ein Diagnosehinweis.

### Fehler und Schwachstellen im Quellbuch
- Die Buchantwort zum Brandschott nennt nur Rauch und Dämpfe.
- Die drei Aufgaben der Verkleidung überschneiden sich, und der Schutz fehlt.
- Der Begriff **feeder** wird nicht definiert.

---

## 16.12 Engine Monitoring and Ground Operation – Überwachung und Bodenbetrieb (Level 3)

**Syllabus:** procedures for starting and ground run-up; interpretation of engine power output and parameters; inspection of engine and components to criteria, tolerances and data specified by the engine manufacturer.

### Vor dem Start
- Prüfpunkte laut Buch:
  - Ölstand
  - freie Steuerung
  - lose Leitungen
  - fester Sitz des Propellers
  - Pfützen
  - freie Einlässe
  - Motorträger
  - liegengebliebenes Werkzeug oder Lappen
  - Umfeld
- Außerdem: Bremsklötze, Feuerlöscher, Brandwache.
- Das Flugzeug **gegen den Wind** stellen.
- Jeden Propeller als „scharf“ behandeln.

### Anlassen
- **Vergasermotor**: master, magneto, fuel valve ON.
  - Ablauf: Gemisch reich, Gas leicht offen, ggf. Einspritzen (**prime**), dann Anlasser.
- **Einspritzmotor**: zusätzlich die **fuel boost pump**.
  - Zum Einspritzen das Gemisch kurz reich, dann **idle cut-off** und starten.
- Öldruck innerhalb von 30 s, bei Kälte innerhalb von 60 s. Sonst abstellen.
- Anlasser-Einschaltgrenzen beachten.
- **Flooded start**: Gemisch auf cut-off, Gas voll offen, durchdrehen.
- **Hot start**: Dampfblasen ausspülen.
- **Induction fire**: weiter durchdrehen, damit das Feuer eingesaugt wird.

### Warmlauf und Probelauf
- Wasser verdampft aus dem Öl ab etwa 180 °F (≈ 82 °C, das Buch nennt 83 °C).
- **Mag check**:
  - Mit einem Magnetzünder **steigen EGT und MAP**, die rpm fällt.
  - Max. Abfall laut Buch **150 rpm**, Differenz zwischen den Magnetzündern meist 50 rpm. Die genauen Werte stehen im Handbuch.
  - Unruhiger Lauf: meist eine **verschmutzte Kerze** (**fouled plug**).
  - Kein Abfall: **hot mag** (Masseleitung gebrochen) oder Frühzündung.
- **Prop check**: Von high nach low pitch steigt die rpm und der MAP sinkt.
- **Carb heat check**: Die rpm fällt.
- **Ammeter / Voltmeter**: Bei Generatorausfall zeigt der Voltmeter die **Batteriespannung**.
- **Static rpm**: Die Herstellerangabe muss erreicht werden, typisch ±50 rpm.
- **Idle mixture check**:
  - Anstieg um 25–50 rpm ist normal.
  - Ein großer Anstieg bedeutet zu fett.
  - Kein Anstieg bzw. sofortiger Abfall bedeutet zu mager.
- **Shut-down**:
  1. Verbraucher aus
  2. Gemisch auf **idle cut-off**
  3. Magnetzünder aus
  4. Hauptschalter aus
  - Vorher den Magnetzünder kurz ausschalten (Masseprüfung).
  - Nie mit dem Zündschalter abstellen (Gemisch bliebe im Zylinder).

### Deutung der Anzeigen
- **Low oil pressure**: zu wenig Öl, zu heißes Öl, zu niedrige Viskosität. Außerdem Überdruckventil, Pumpe, Lager.
- Schwankende mechanische Öldruckanzeige: **Luft in der Messleitung**.
- **Vapour lock**: laut Buch in großer Höhe bei geringem Umgebungsdruck. Auch am Boden bei Hitze möglich.
- EGT und CHT pro Zylinder:
  - Kalter Zylinder: Kerze, Zündkabel, Düse.
  - Heißer Zylinder: zu mager, Ansaugleck, Leitblech fehlt.

### Prüfungen nach Herstellerdaten
- **Differential compression test**:
  - 80 psi Eingangsdruck.
  - Kolben im **OT des Verdichtungstakts (TDC compression)**.
  - Motor **betriebswarm**, weil die Spiele wie im Betrieb sind und alles geschmiert ist.
  - Grenzwert über die **master orifice** ermitteln.
  - Den Propeller festhalten (Gefahr).
- Wo zischt die Luft?
  - Aus dem Auspuff: **Auslassventil**.
  - Aus Ansaugung oder Luftfilter: **Einlassventil**.
  - Aus Öleinfüllstutzen oder Entlüftung: **Ringe**.
  - Ölkohleflocken im Filter deuten auf schlechte Verdichtung.
- **Borescope**: Auslassventile (Farbmuster, Sichelform), Zylinderwand (Honbild), Kolben.
- Filter, Zündkerzen, Zündzeitpunkt (timing light), Ventilspiel, Abgasanlage (CO).

### Fehler im Quellbuch
1. 150 rpm ist nur ein Richtwert. Es gilt das Handbuch.
2. 180 °F entsprechen etwa 82 °C, nicht 83 °C.
3. Vapour lock gibt es nicht nur in großer Höhe.
4. Die Zündung wird praktisch erst beim Start eingeschaltet.

---

## 16.13 Engine Storage and Preservation – Lagerung und Konservierung

**Syllabus:** preservation and depreservation for the engine and accessories/systems.

### Grundsätze
- Ziele:
  1. **maintain lubrication**
  2. **eliminate atmospheric condensation**
- Kurze Bodenläufe sind **schädlich**: Sie erzeugen Kondenswasser ohne genug Wärme und Zeit zum Verdampfen.
- Besser einen Flug von mindestens 30 min mit heißem Öl.

### Lagerungsarten
- **Flyable storage**: bis 30 Tage.
- **Temporary storage**: bis etwa 90 Tage. Der Wechsel erfolgt **nach 30 Tagen**.
- **Indefinite storage**: Langzeitlagerung oder ausgebauter Motor.

### Konservieren
1. Öl ablassen, Filter wechseln, **preservative oil** einfüllen (z. B. MIL-C-6529 Type II), laufen lassen.
2. Die Zylinder warm einsprühen, Kolben im UT.
3. **Dehydrator plugs** (Kieselgel) einsetzen.
   - Kobaltchlorid **blau** bedeutet trocken, **rosa** bedeutet gesättigt.
4. Alle Öffnungen verschließen, Trockenmittelbeutel einlegen, **Warnanhänger** anbringen.
5. **Vergaser**: Schwimmerkammer entleeren und mit Korrosionsschutzöl spülen.
6. Eintrag ins Motorbordbuch. Die Feuchtigkeitsanzeige regelmäßig prüfen.
- Den Propeller während der Lagerung nicht drehen.

### Entkonservieren
1. Alle Verschlüsse entfernen und zählen.
2. Die Zylinder endoskopieren.
3. Das Konservierungsöl ablassen.
4. Durchdrehen ohne Kerzen. Auf hydraulic lock achten.
5. **Pre-oiling**.
   - Vorgeschrieben bei neuem Motor, nach Überholung und nach langer Lagerung.
   - Kein Öldruck bedeutet, dass die **Pumpe angefüllt (primed)** werden muss.
6. Kraftstoffanlage spülen.
7. Probelauf.
8. Eintrag ins Bordbuch.

### Sonstiges
- Gummiteile altern auch bei Stillstand.
- Kalendergrenze für die Überholung (z. B. 12 Jahre bei Lycoming), wegen der Korrosion.

### Fehler im Quellbuch
1. 30 Tage ist der Lycoming-Wert. Andere Hersteller nennen andere Fristen.
2. Kobaltchlorid wird zunehmend ersetzt, andere Farbumschläge sind möglich.
3. Dass das Konservierungsöl vor dem Flug abgelassen werden muss, fehlt.

---

## 16.14 Alternate Piston Engine Constructions – Hybrid/Elektro (Level 1, neu)

**Syllabus:** hybrid piston-electric concepts and electric power augmentation.

### Grundlagen
- Antriebsarten:
  - **All electric**: nur Batterien.
  - **Hybrid electric**: Elektromotor plus Verbrennungsmotor.
- Vorteile:
  - Wirkungsgrad über 90 %
  - **power-to-weight ratio**
  - lokal keine Emissionen
  - leise
  - kein Höhenverlust
- Nachteil:
  - Batterie etwa 0,25 kWh/kg gegenüber Avgas mit etwa 12 kWh/kg.
  - Die Batterie wird beim Entladen nicht leichter.
- Beispiele: Pipistrel Alpha Electro / **Velis Electro** (erste EASA-Musterzulassung eines Elektroflugzeugs, 2020), Eviation Alice.

### Elektromotor
- Bauteile: Gehäuse, Steuerung, **stator**, **bearings**, **rotor**.
- Flugantriebe sind bürstenlose Permanentmagnetmotoren: Magnete am Läufer, Wicklungen am Ständer.
- **Inrunner**:
  - Läufer innen.
  - Hohe Drehzahl, meist mit Getriebe.
- **Outrunner**:
  - Das Gehäuse dreht sich und trägt die Magnete.
  - Hohes Drehmoment bei niedriger Drehzahl, direkter Propellerantrieb.
- **Radial flux / axial flux**:
  - Beim Axialfluss verläuft der Fluss parallel zur Achse.
  - Scheibenbauform, beste Drehmoment/Gewicht-Verhältnisse (z. B. Evolito D1500).

### Batterie
- **Li-ion**-Zelle: Anode, Kathode, Separator, Elektrolyt, zwei Stromableiter.
- Der Separator sperrt die Elektronen.
- Das **BMS** überwacht die Zellen.
- Ausblick: Festkörperbatterie.
- **Thermal management**:
  - Gefahr: **thermal runaway**.
  - Kühlung über Luft, Flüssigkeit oder **phase change materials**.

### Steuerung
- **Motor control unit**:
  - Wechselrichter (DC → AC), regelt Drehmoment und Drehzahl.
  - Aufgaben: **thrust control**, **load management**, **load balancing**, Diagnose und Schutz.

### Hybridkonzepte
- **Series hybrid**: Der Verbrennungsmotor treibt nur einen Generator (**range extender**).
- **Parallel hybrid**: Verbrennungs- und Elektromotor treiben gemeinsam die Propellerwelle.
- **Electric power augmentation**: Der Elektromotor gibt Zusatzmoment bei Start, Steigflug und Durchstarten.
  - Dadurch reicht ein kleinerer Kolbenmotor, der im Bestpunkt läuft.
  - Rekuperation ist möglich.

### Instandhaltung
- Hochvolt-Sicherheit, orange Kabel, Freischalten, Schulung.

### Fehler im Quellbuch
1. Die Wicklungen sind laut Buch aus „blankem, unisoliertem“ Kupfer. Falsch: Es ist **lackisolierter** Wickeldraht.
2. „Stator holds the magnets“ beim Inrunner trifft nur auf Bürstenmotoren zu, nicht auf bürstenlose Flugantriebe.
3. „Outrigger“ ist ein Tippfehler für **outrunner**. Der Vorteil ist das Drehmoment bei niedriger Drehzahl.
4. Die Hybridbeschreibung („E-Motor für Start und Landung, Motor für den Flug“) ist nur **eine** Betriebsstrategie.
5. „Zero emissions“ gilt nur lokal. Außerdem ist der Herstellername falsch geschrieben (Pipistrel).

---

## Diskussionsfragen (für Gespräche im Auto)
1. Warum erzeugt ein stöchiometrisches Gemisch die höchste Temperatur, aber nicht die höchste Leistung?
2. Ein Motor läuft beim Mag-Check auf links rau, auf rechts normal. Wie gehst du systematisch vor?
3. Warum ist ein klemmendes, geschlossenes wastegate gefährlicher als ein Öldruckausfall am wastegate?
4. Der Fuel-Flow zeigt mehr als sonst, aber der Motor bringt weniger Leistung. Was ist los?
5. Ein Halter lässt sein Flugzeug jeden Sonntag 10 Minuten am Boden laufen. Was sagst du ihm?
6. Warum muss der Anschlag am Motor vor dem Anschlag im Cockpit erreicht werden?
7. Wo zischt es bei der Druckverlustprüfung, und was folgt daraus jeweils?
8. Serieller oder paralleler Hybrid für ein Schulflugzeug? Begründe.
