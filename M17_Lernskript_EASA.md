# Modul 17A – Propeller · Lernskript nach EASA Part-66 Syllabus

Grundlage: „M17 Summary“ (79 Seiten), gegliedert nach EASA Part-66, Appendix I, Modul 17A.
Deutsch erklärt, **englische Originalbegriffe fett** – so wie sie in der Prüfung stehen.

| Syllabus | Thema | Level A | Level B1 |
|---|---|---|---|
| 17.1 | Fundamentals | 1 | 2 |
| 17.2 | Propeller Construction | 1 | 2 |
| 17.3 | Propeller Pitch Control | 1 | 2 |
| 17.4 | Propeller Synchronising | – | 2 |
| 17.5 | Propeller Ice Protection | 1 | 2 |
| 17.6 | Propeller Maintenance | 3 | 3 |
| 17.7 | Propeller Storage and Preservation | 1 | 2 |

> Levels bitte mit der aktuell gültigen Fassung von Part-66 Appendix I abgleichen.
> Level 2 = Theorie verstehen und anwenden können. Level 3 = Details, Zusammenhänge und Praxis.

---

## 17.1 Fundamentals – Grundlagen

**Syllabus:** Blade Element Theory; High/Low Blade Angle, Reverse Angle, Angle of Attack, Rotational Speed; Propeller Slip; Aerodynamic, Centrifugal and Thrust Forces; Torque; Relative Airflow on Blade Angle of Attack; Vibration and Resonance.

### Aufbau und Begriffe
- Ein Propeller ist ein rotierender Flügel (**aerofoil**). Sein „Auftrieb“ heißt **thrust**. Er beschleunigt eine Luftmasse nach hinten (Newton: F = m·a).
- **Root / shank** (Blattwurzel, Blatthals), **tip** (Blattspitze), **leading edge / trailing edge** (Vorder- und Hinterkante).
- **Blade back** = gewölbte Vorderseite (**cambered surface**). Hier entsteht der Unterdruck.
- **Blade face** = flache Rückseite, auch **thrust face**.
- **Chord line** (Profilsehne): gerade Linie von Vorder- zu Hinterkante. **Chord** ist ihre Länge.
- **Hub** (Nabe) trägt die Blätter. Der **spinner** sitzt mit einer **back-plate** auf der Nabe und glättet die Luftströmung.

### Winkel – das Herzstück
- **Plane of rotation**: Ebene im rechten Winkel zur Propellerachse.
- **Blade angle**: Winkel zwischen **chord line** und **plane of rotation**. Ein fester, konstruktiv eingestellter Wert.
- **Relative airflow**: Resultierende aus zwei Komponenten:
  - Rotationsgeschwindigkeit, in der Drehebene (abhängig von der Drehzahl)
  - Fluggeschwindigkeit, senkrecht dazu
- **Angle of attack (AOA)**: Winkel zwischen **chord line** und **relative airflow**. Optimal sind etwa 4–6°.
  - Im Stand gilt AOA = blade angle.
  - Steigt die Fluggeschwindigkeit, sinkt der AOA. Die Last am Propeller sinkt, die Drehzahl steigt.
  - Steigt die Drehzahl, steigt der AOA.
- **Fine pitch** (low pitch): kleiner Blattwinkel, kleiner Vortrieb pro Umdrehung.
- **Coarse pitch** (high pitch): großer Blattwinkel, großer Vortrieb pro Umdrehung.
- Techniker sagen oft „pitch“ und meinen damit den Blattwinkel.

### Blade Element Theory, Twist und Taper
*Ergänzung, im PDF nur indirekt enthalten:* Die **blade element theory** zerlegt das Blatt in viele schmale Abschnitte (**blade elements**). Jeder Abschnitt wird als eigenes Flügelprofil mit eigener Geschwindigkeit und eigenem AOA berechnet. Die Summe aller Abschnitte ergibt Schub und Drehmoment.

- Die Blattspitze läuft viel schneller als die Wurzel (**propeller travel**). Bei gleichem Blattwinkel würde die Spitze viel mehr Schub erzeugen. Die Folge wäre ein großes Biegemoment an der Wurzel.
- Deshalb hat das Blatt einen **blade twist** (auch **wash out**): Der Blattwinkel nimmt von der Wurzel zur Spitze ab. So bleibt der AOA über das ganze Blatt etwa gleich.
- **Blade taper**: Profiltiefe und/oder Dicke nehmen zur Spitze hin ab. Der Schub verteilt sich dadurch gleichmäßiger.
- **Blade stations**: Messpunkte entlang des Blattes, in Zoll von der Nabenmitte gemessen.
- **Master station / reference station**: Hier wird der Blattwinkel gemessen. Sie ist oft mit einer gelben Linie markiert. Die genaue Lage steht im Maintenance Manual.

### Pitch und Slip
- **Geometric pitch**: theoretischer Vortrieb pro Umdrehung ohne Schlupf, wie bei einer Schraube.
- **Effective pitch** (**advance per revolution**): tatsächlicher Vortrieb pro Umdrehung. Er liegt zwischen 0 im Stand und etwa 85 % der geometric pitch.
- **Slip** = geometric pitch − effective pitch, angegeben in % der geometric pitch.
  - Rechenbeispiel aus dem PDF: 50 in geometrisch, 40 in effektiv → (50 − 40) / 50 = **20 % Slip**.

### Kräfte am Blatt (die „Five Forces“)

| Force | Wirkung |
|---|---|
| **Centrifugal force** | Zieht das Blatt nach außen. Beim C-130 sind das bis zu 22 t. Wächst mit Masse und Drehzahl. Größte Kraft, belastet die Blattbefestigung. |
| **Thrust bending force** | Biegt die Blattspitzen nach **vorne**. |
| **Torque bending force** | Biegt das Blatt entgegen der Drehrichtung **nach hinten**. Ursache ist der Luftwiderstand. |
| **Centrifugal Twisting Moment (CTM)** | Dreht das Blatt Richtung **fine pitch**. Wirkt, sobald sich der Propeller dreht. Ist meist stärker als ATM. |
| **Aerodynamic Twisting Moment (ATM)** | Dreht das Blatt Richtung **coarse pitch**. Ursache: Das **centre of pressure** liegt vor der Blattdrehachse. Wirkt nur mit Fahrt. |

**Merksatz:** CTM → **F**ine (**C**entrifugal **F**ine). ATM → coarse (**A**ero **C**oarse).

### Torque, P-Factor & Co.
- **Torque reaction**: Das Flugzeug will entgegengesetzt zur Propellerdrehung rollen bzw. ausbrechen.
- **P-factor**: Unsymmetrischer Schub bei hohem Anstellwinkel des Flugzeugs, z. B. im Steigflug. Das abwärts laufende Blatt hat mehr AOA und erzeugt mehr Schub. Bei einem rechtsdrehenden Propeller (von hinten gesehen im Uhrzeigersinn) giert das Flugzeug nach links.
- **Slipstream effect**: Der rotierende Luftstrahl trifft auf die Seitenflosse. Bei Rechtsdrehung giert das Flugzeug ebenfalls nach links. Gegenmaßnahmen: versetzte Seitenflosse (**offset fin**), Seitenruder-Trimmung, schräg eingebauter Motor.
- **Gyroscopic precession**: Eine Kraft wirkt sich 90° später in Drehrichtung aus. Beispiel Spornradflugzeug: Beim Anheben des Hecks giert das Flugzeug nach links.
- **Critical engine**: Bei gleichsinnig rechtsdrehenden Propellern ist der **linke** Motor kritisch. Das abwärts laufende Blatt des rechten Motors hat den größeren Hebelarm zur Rumpfmitte. **Counter-rotating** Propeller haben keinen kritischen Motor.
  - Hinweis zum PDF: Es schreibt „inward rotating less critical“. Das sollte man mit dem Lehrbuch abgleichen.

### Vibration and Resonance
- Mechanische und aerodynamische Schwingungen sind besonders an den dünnen Blattspitzen gefährlich.
- **Resonance**: Die Anregung trifft die Eigenfrequenz des Blattes, und die Schwingung schaukelt sich auf.
- Gegenmaßnahme: ein **red arc** auf dem Drehzahlmesser. In diesem Bereich darf der Motor nicht dauerhaft laufen.
- Die Blattspitzen müssen deutlich unter Mach 1 bleiben. Sonst entstehen **compressibility**, Stoßwellen, Schubverlust und Vibration.

---

## 17.2 Propeller Construction – Aufbau

**Syllabus:** Construction methods and materials used in composite and metal propellers; Blade station, blade face, blade shank, blade back and hub assembly; Fixed pitch, controllable pitch, constant speeding propeller; Propeller/spinner installation.

### Leistungsaufnahme (**power absorption**) und Grenzen
Mehr Leistung aufnehmen kann der Propeller durch:
- höhere Drehzahl – begrenzt durch die Spitzengeschwindigkeit,
- längere Blätter – begrenzt durch die **ground clearance**,
- breitere Blätter – das bringt mehr Widerstand, Gewicht, CTM und ATM,
- mehr Blätter – das braucht eine größere Nabe.

**Solidity**: Verhältnis von Blattfläche zur Fläche der Propellerscheibe. Mehr Solidity bedeutet mehr Leistungsaufnahme. Zu viel Solidity stört aber die Durchströmung.

### Werkstoffe
- **Wood**: Laminiert, meist aus Birke, damit sich das Holz nicht verzieht (**warping**). Darüber ein Gewebebezug. Die Spitzen haben einen Metall- oder Kunststoffschutz mit kleinen Löchern, damit Feuchtigkeit entweichen kann. Bolzen werden über Kreuz (**star pattern**) in Stufen angezogen. Bei Klimawechsel muss das Drehmoment nachgeprüft werden.
- **Metal**: Geschmiedetes, wärmebehandeltes Aluminium, meist **anodized**. Kennzeichnung durch Stempel mit Modell, Durchmesser und Pitch. Ältere Ausführungen aus Stahl sind hohl.
- **Composite**: Matrix (z. B. Epoxid) plus Fasern (Carbon, Glas, Kevlar). Oft auf einem Metallschaft (**shank**) aufgebaut, gefüllt mit Schaum und mit einem **erosion strip** an der Vorderkante. Ein **nickel sheath** schützt die Vorderkante zusätzlich. Ein **lightning conductor** in Geflechtform leitet Blitze ab.
  - Bauarten: Aluminium-Holm mit GFK-Schale, Kevlar-Schale, Carbon-Holm mit GFK-Schale.

### Propellerarten
- **Fixed pitch**: einteilig, nur ein Blattwinkel. Einfach, billig, wartungsarm. Optimal nur in einem Flugzustand, meist im Reiseflug.
  - Bei niedriger Fahrt (Start, Steigflug) ist der AOA zu groß. Der Motor erreicht seine Drehzahl nicht.
  - Bei hoher Fahrt (Sturzflug) ist der AOA zu klein. Der Motor dreht zu hoch (**overspeed**).
- **Ground adjustable**: Der Blattwinkel wird nur am Boden verstellt, mit einem **propeller protractor**.
- **Two-position**: zwei Stellungen im Flug.
- **Controllable pitch**: Der Pilot verstellt den Winkel im Flug von Hand. Der Winkel bleibt, bis der Pilot ihn wieder ändert. Beispiel: elektrischer Propeller der frühen Beech Bonanza.
- **Constant speed**: Ein **governor** hält die gewählte Drehzahl, indem er den Blattwinkel automatisch verstellt.

### Propeller/Spinner Installation
*Ergänzt, im PDF nur kurz:*
- Einbau nur nach Maintenance Manual, mit Spezialwerkzeug und passendem Hebezeug.
- Anzugsmomente und Reihenfolge einhalten, Bolzen sichern.
- Spinner und back-plate auf Risse prüfen. Die Spinner-Markierung für die Wuchtung beachten.
- Bei Flanschpropellern auf korrekten Sitz und die richtige Winkelstellung (**clock angle**) achten.
- Nach dem Einbau: **blade track** prüfen und einen Funktionstest durchführen.

---

## 17.3 Propeller Pitch Control – Blattverstellung

**Syllabus:** Speed control and pitch change methods, mechanical and electrical/electronic; Feathering and reverse pitch; Overspeed protection.

### Blattstellungen (**blade positions**)
Reihenfolge vom größten zum kleinsten Winkel:

**Feather** (ca. 90°) → **coarse** → **flight fine** → **ground fine** → **zero / disked** → **reverse** (negativ)

| Stellung | Wofür |
|---|---|
| **Feather** | Die Sehne steht in Strömungsrichtung. Bei Triebwerksausfall gibt es so minimalen Widerstand und kein **windmilling**. |
| **Coarse** | Großer Winkel, z. B. Reiseflug mit niedriger Drehzahl bei hoher Geschwindigkeit. |
| **Flight fine** | Kleinster erlaubter Winkel im Flug. Ein **flight fine pitch stop** begrenzt ihn. |
| **Ground fine** | Noch kleiner. Wenig Drehmoment beim Anlassen und beim Bodenlauf. |
| **Reverse** | Negativer Winkel. Erzeugt Bremsschub und hilft beim Rangieren. |

> ⚠️ **Achtung, Fehler im PDF:** Dort steht „Coarse – used for take-off and climbing“ und „Flight Fine – used for cruising and diving“. Für die EASA-Prüfung gilt das Gegenteil: **Start und Steigflug = fine pitch / high RPM**, **Reiseflug = coarse pitch**. Auch beim Two-Position-Propeller gilt: **fine** für den Start, **coarse** für den Reiseflug.

### Laständerung – was der Governor tun muss
- **Last steigt**: Steigflug, Fahrt nimmt ab, Drehzahl fällt → **underspeed** → Blattwinkel Richtung **fine**.
- **Last sinkt**: Sinkflug, Fahrt nimmt zu, Drehzahl steigt → **overspeed** → Blattwinkel Richtung **coarse**.
- **On-speed**: Die Drehzahl entspricht der Vorwahl. Es fließt kein Öl.

### Governor (**Constant Speed Unit, CSU**)
- Wird vom Motor angetrieben.
- **Flyweights** (Fliehgewichte) gegen die **speeder spring**. Der Pilot verändert mit dem Drehzahlhebel die Federvorspannung.
- Bewegliche Teile: **pilot valve / control valve**, dazu eine eigene **governor pump** für den Öldruck.
- **On-speed**: Fliehkraft und Federkraft sind im Gleichgewicht. Das Ventil steht mittig. Es entsteht ein **hydraulic lock**.
- **Underspeed**: Die Gewichte fallen nach innen, die Feder drückt das Ventil nach unten. Öl strömt in den Zylinder → fine → die Drehzahl steigt wieder.
- **Overspeed**: Die Gewichte gehen nach außen und heben das Ventil. Öl fließt ab → coarse → die Drehzahl sinkt.

### Single acting vs. double acting
- **Single acting** (kleine Flugzeuge): Öldruck wirkt nur auf eine Seite des Kolbens. Die Gegenkraft kommt aus Feder, Gegengewichten (**counterweights**) und Fliehkraft.
  - Laut PDF: Öl + CTM → fine; Feder + Gegengewichte + ATM → coarse und feather. Das ist typisch für feathernde Twin-Propeller.
  - Bei nicht-feathernden Single-Propellern ist es oft umgekehrt: Öl → coarse, CTM → fine.
- **Double acting** (große Propeller): Öldruck wirkt auf beide Kolbenseiten. Laut PDF etwa 350 PSI vom Governor und etwa 60 PSI Motoröldruck.
- Bauformen: **moving piston**, **moving cylinder** und **Hydromatic**. Beim Hydromatic drehen Nockenwalzen (**cam**) über Kegelräder (**bevel gears**) die Blätter.

### Feathering und Unfeathering
- **Coarse pitch stop**: Verhindert ungewolltes Fahnenstellen. Er wird zum Feathern bewusst gelöst.
- Feathern: Gas raus (**throttle closed**), den Drehzahlhebel durch das Gate auf **feather**. Dann drückt eine elektrische **feathering pump** Öl in den Zylinder. Ein **pressure cut-out switch** schaltet die Pumpe ab, sobald die Feather-Stellung erreicht ist.
- Unfeathern: Öl aus der **feathering pump** oder einem **accumulator** dreht die Blätter zurück. Danach dreht der Propeller durch den Fahrtwind mit (windmilling) und startet den Motor.

### Beta und Reverse (Turboprop)
- **Power lever** = Schub. Zwei Bereiche:
  - **Alpha range** (Flight Idle bis Take-off): Der Governor regelt die Drehzahl.
  - **Beta range** (Flight Idle bis Ground Idle bis Reverse): Der Pilot steuert den Blattwinkel direkt, der Governor wird übersteuert.
- **Condition lever**: Hat die Stellungen Ground Stop (Kraftstoff aus), Run, Feather und Air Start. Er wählt die Drehzahl und ähnelt einem **HP cock**.
- **Fine pitch stop**: Verhindert Reverse im Flug. Er wird per Solenoid gelöst, aber nur bei **weight on wheels (WOW)**.
- **Disking**: Der Blattwinkel steht auf 0°. Kein Schub, minimales Drehmoment. So kann man sich dem laufenden Triebwerk am Boden von hinten nähern.
- **Windmill braking**: Bei Leerlauf im Flug stellt der Governor auf fine. Der Propeller treibt dann den Motor an und bremst das Flugzeug.

### Overspeed Protection
*Im PDF nur indirekt – ergänzt:*
1. Der normale Governor regelt overspeed über Coarse.
2. Ein **overspeed governor** dient als zweite, unabhängige Stufe. Er spricht z. B. bei etwa 104–106 % an und lässt Öl ab.
3. Ein **fuel topping governor** begrenzt beim Turboprop über den Kraftstoff.
4. Ein **pitch lock** (mechanische Blattverriegelung) blockiert bei Öldruckverlust ein Verstellen in Richtung fine.
5. Der **flight fine pitch stop** begrenzt den kleinsten Winkel im Flug.

### Weitere Begriffe
- **Negative torque**: Der Propeller treibt den Motor an. Ein **NTS (negative torque sensing) system** stellt den Propeller dann automatisch in Richtung coarse/feather.
- **Over-torque**: Böen erhöhen kurzzeitig den AOA. Das Drehmoment geht in den roten Bereich.
- **Torque meter**: Misst die Leistung über die Verdrehung (Torsion) der Welle. Torque ist proportional zur Leistung.
- **Start lock / start latch**: Hält die Blätter nach dem Abstellen auf 1–2°, damit der nächste Anlassvorgang leicht geht.
- **Reduction gearbox**: Beim Turboprop meist ein Planetengetriebe (**planetary / epicyclic**) aus **sun gear**, **planet gears** auf einem **carrier** und **annulus / ring gear**.
  - Häufig: Sonne = Eingang, Ring = fest, Träger (carrier) = Ausgang.
  - Das PDF beschreibt eine andere Variante: Sonne fest, Ring = Eingang, Träger = Ausgang.
- **Single shaft** vs. **free turbine** (z. B. PT6): Bei der free turbine treibt eine eigene Turbine den Propeller an.
- **Contra-rotating** = zwei Propeller auf einer Achse, gegenläufig. **Counter-rotating** = zwei Motoren mit entgegengesetzter Drehrichtung. **Klassische Prüfungsfalle!**
- **Scimitar tips**: Sichelförmig gepfeilte Blattspitzen. Sie verzögern Stoßwellen und senken den Lärm.

---

## 17.4 Propeller Synchronising

**Syllabus:** Synchronising and synchrophasing equipment.

- Problem: Zwei Propeller mit leicht unterschiedlicher Drehzahl erzeugen eine **beat frequency**. Das ist ein Schwebungsbrummen.
- **Synchronisation** = gleiche Drehzahl.
  - **Type I**: Ein festgelegter **master** gibt die Drehzahl vor, die **slaves** folgen.
  - **Type II**: Der schnellste Motor ist der master, die anderen ziehen nach.
  - Signale kommen von **tacho generator** oder **frequency generator**. Arbeitsbereich: innerhalb von etwa ±100 RPM vom master.
  - Nicht aktiv bei Start und Landung.
- **Synchrophasing** = gleiche Drehzahl plus definierter Phasenwinkel zwischen den Blättern. Das senkt Lärm und Vibration weiter.
  - Bauteile: Ein **magnetic pulse generator** erzeugt einen Impuls, wenn Blatt Nr. 1 vorbeiläuft. Dazu eine **synchrophaser unit**, ein **speed bias servo** am Governor und ein **anticipation potentiometer** am Power lever.
  - Beispiel C-130: Master ist Motor 2 oder 3. Schalter **NORMAL / RESYNC**.
  - Drei Betriebsarten: **mechanical governing** (rein mechanisch, 100 % ±0,25 %), **normal governing** (elektronisch vorausschauend) und **synchrophaser** (Feinabstimmung, aber kein eigener Governor).
- **FADEC**: Die **ECU** des masters schickt Signale an die slave-ECU. Die Synchronisierung schaltet sich ab bei mehr als 100 RPM Differenz, außerhalb des Constant-Speed-Betriebs und beim Abstellen.
- **ANVS** (Active Noise and Vibration Suppression), z. B. Dash 8-Q400: Mikrofone und Beschleunigungssensoren in der Kabine erfassen den Lärm. Lautsprecher oder Aktuatoren erzeugen ein Gegensignal, ähnlich wie ein Noise-Cancelling-Kopfhörer.
- **Propeller low oil level warning**: Bei einem eigenen Ölsystem des Propellers schließt ein Schwimmerschalter bei weniger als etwa 2 quarts. Dann leuchtet eine Warnung.

---

## 17.5 Propeller Ice Protection

**Syllabus:** Fluid and electrical de-icing equipment.

- **Anti-icing** = Eisbildung verhindern, arbeitet kontinuierlich. **De-icing** = vorhandenes Eis zyklisch entfernen.

### Fluid Anti-Icing
- Ablauf: Tank (Isopropylalkohol oder Phosphat-Gemisch) → Filter → Pumpe (vom Cockpit per **rheostat** geregelt) → Rückschlagventil (**check valve**) → **slinger ring** an der Nabe → **feed tubes** / **feed shoes** an den Vorderkanten.
- Die Fliehkraft verteilt die Flüssigkeit. Druck bis etwa 10 PSI.
- **Flow test**: Leitung am slinger ring abziehen und die Menge in einem Behälter messen. Mit einem Amperemeter den Pumpenstrom prüfen. Wenig Durchfluss und hoher Strom bedeutet eine Verstopfung.
- **Functional test**: Blätter mit **whitewash** (Kalkfarbe) streichen, die Flüssigkeit einfärben. Das Farbbild zeigt, wie gleichmäßig verteilt wird.
- Lange Standzeit: Mit 95 % Brennspiritus und 5 % destilliertem Wasser durchspülen.

### Electrical De-Icing
- Heizelemente in **de-icer boots / overshoes**, außerdem am Spinner und an den Ansaug-Verkleidungen.
- Ein **cyclic timer** schaltet nacheinander, z. B. 15 s an und 45 s aus. Es wird immer nur ein Propeller gleichzeitig geheizt. So bleibt die Generatorlast klein.
- Strom läuft über **brush block** und **slip ring** zum drehenden Propeller.
- **Null period** von etwa 1 s: In dieser Zeit fließt kein Strom.
- Am **loadmeter** sieht man den Zyklus: Strom in der Heizphase, null in der null period.
- **Two-speed cycling**: schneller Zyklus bei wärmerer, nasser Luft, langsamer Zyklus bei Kälte.
- **Full de-ice mode**: ein Taster, der gehalten werden muss. Er heizt kurz alle Propeller gleichzeitig.
- **Combined systems** (große Turboprops): elektrische Boots plus Heißluft aus dem Verdichter.
- ⚠️ Vor dem Einschalten der Bordstromversorgung die De-Icing-Schalter auf OFF stellen. Sonst verbrennen die Boots **am Boden**.

---

## 17.6 Propeller Maintenance (Level 3!)

**Syllabus:** Static and dynamic balancing; Blade tracking; Assessment of blade damage, erosion, corrosion, impact damage, delamination; Propeller treatment/repair schemes; Propeller engine running.

### Inspektionsbefunde
- **Spinner damage**: Dellen verursachen Turbulenz und Widerstand.
- **Blade security**: Lose Blätter in der Klemmung. Das kann zu katastrophalem Blattverlust führen.
- **Impact damage / FOD**: Kerben erzeugen Spannungskonzentrationen, daraus können Risse entstehen. Farbe kann Risse verdecken!
- **Erosion**: Sand und Steine tragen den Lack ab, danach folgt Korrosion. Schutz: **erosion tape / strip**.
- **Oil leaks** an der Nabe deuten auf ein Problem im Verstellmechanismus hin. Ohne Öl droht ein Festfressen oder ein geplatzter Zylinder.
- **Grease leaks**: Zu viel oder falsches Fett. Fettspuren sind kurz und dick, Ölspuren lang und dünn.
- **Corrosion** an Nabe, Klemmen und Lagern, meist wegen falschem Fett. Folgen: Risse und festgehende Lager.
- **Burnt de-icer boots**: Die Boots wurden am Boden eingeschaltet.
- **Composite delamination**: Schichten lösen sich durch Schlag, Öl oder Feuchtigkeit. Prüfung mit dem **coin tap test**.
- **Lightning strike**: Schmelzspuren an Ein- und Austrittsstelle. Danach die **lightning checks** nach AMM für das ganze Flugzeug durchführen.

### Assessment und Repair
- Die Beurteilung macht ein lizenzierter Techniker nach dem Propeller-Handbuch (ATA **61-10**).
- **Blade stations** werden mit einem alphanumerischen Raster beschrieben. **Repair tables** geben die Mindestdicke bzw. Mindestprofiltiefe an.
- **An der Blattwurzel darf kein Material abgetragen werden.**
- **Minor repairs**: kleine Dellen, Kerben, leichte Korrosion – darf der Betreiber selbst machen.
- **Major repairs**: z. B. Richten verbogener Blätter – nur beim Hersteller oder einem zugelassenen Betrieb.
- **Blade dressing / blending**: Schäden mit Feile, Abziehstein und Schleifpapier glatt ausarbeiten. Danach ist eine **NDT** Pflicht.

**Grenzwerte für Metallblätter aus dem PDF:**

| Bereich | Regel |
|---|---|
| Leading/Trailing edge | Ausrundung mindestens **10 × Tiefe** lang. Gesamtlänge höchstens **7 in**. |
| Face/Camber | Höchstens **0,040 in** tief. Ausrundung mindestens **30 × Tiefe**. Höchstens **25 % der Profiltiefe oder 4 in** – der kleinere Wert gilt. Dicke höchstens um 25 % reduzieren. |
| Nacharbeit | Nach sichtbarem Schaden zusätzlich **0,002 in** (Riefe) bzw. **0,020 in** (Brand-/Blitzschaden) abtragen. |

- **Composite**: Laut PDF sind keine Reparaturen durch den Betreiber erlaubt, das Blatt geht zum Hersteller. In der Praxis erlauben manche Handbücher kleine Reparaturen – immer das jeweilige CMM prüfen.

### NDT-Verfahren

| Verfahren | Einsatz |
|---|---|
| **Dye penetrant** | Oberflächenrisse an Metall |
| **Eddy current** | Oberflächen- und oberflächennahe Risse an **leitfähigen** Metallen. Das PDF sagt „ferrous“ – Eddy Current funktioniert aber auch an Aluminium. |
| **Ultrasonic** | Metall, Composite und Holz |
| **Coin tap test** | Composite und Holz, um Delamination zu finden |
| *(Magnetic particle)* | *Nur ferromagnetisch, z. B. Stahlnaben* |

### Balancing und Tracking
- Arten der Unwucht:
  - **Static imbalance**: Der Schwerpunkt liegt nicht auf der Drehachse.
  - **Dynamic imbalance**: Die Blattschwerpunkte laufen nicht in einer Ebene.
  - **Aerodynamic imbalance**: Die Blätter erzeugen ungleich viel Schub.
- **Blade tracking**: Ein Brett wird innerhalb von ¼ in an den Propellerkreis gestellt, jede Blattspitze wird markiert.
  - Toleranz: **Metall ≤ 1/16 in**, **Holz ≤ 1/8 in**.
  - Liegt es leicht außerhalb, die Nabenbolzen lösen und neu anziehen.
- **Static balancing**: Auf einem frei drehenden Gestell (**knife edge** oder Dorn). Der Propeller muss in jeder Lage stehen bleiben. Korrektur: Gewicht auf der leichten Seite hinzufügen oder auf der schweren Seite entfernen.
- **Dynamic balancing**: Am Flugzeug mit Schwingungsaufnehmer und **stroboscope** bzw. optischem Sensor. Das ist genauer als statisches Wuchten.

### Propeller Engine Running
- Ground-Run-Sicherheitsabstände: mindestens **50 ft vor** und **150 ft hinter** dem Flugzeug.
- Vorbereitung: Gegen den Wind stellen, Bremsklötze vorne und hinten, Feuerwehr bzw. Feuerlöscher, Funkverbindung, Tech Log bereit, OAT und QFE notieren.
- Wartezeit nach dem Abstellen, bevor der **HP cock** geöffnet wird: 15 min nach Shutdown oder 5 min nach Stillstand.
- Grenzwerte beim Power Check: **TGT** einhalten, **torque** über dem Mindestwert. Danach mindestens 2 min **ground idle**.
- Bei TGT-Sprung, Geräusch oder ungewöhnlicher Anzeige: Triebwerk sofort abstellen.
- **Kolbenmotor**: Die Zündung ist auch abgestellt „scharf“. Den Propeller nie drehen, ohne das **ignition master switch** gesichert zu haben.
- Flugzeug nie am Propeller schieben oder ziehen.
- Mit Fahrzeugen nie vor dem Propeller halten und nicht hinter den Flächen parken, wegen möglichem Reverse.

---

## 17.7 Propeller Storage and Preservation

**Syllabus:** Propeller preservation and depreservation.

- Im Betrieb schützt das umlaufende Öl vor Korrosion. Im Stillstand ist der Propeller gefährdet.
- **Calendar periods** zählen ab Herstellung oder Overhaul. Die Lagerzeit nach dem Einbau zählt als Einbauzeit. **Flugstunden-Limits haben Vorrang.**
- **Overhaul** typischerweise alle **5 Jahre**. Spinner werden **on condition** gewartet.
- Kein Konservieren nötig, wenn Herstellung, Overhaul oder der letzte Betrieb weniger als **3 Monate** her ist.
- **Short term off wing**:
  - Blätter mit milder Seife reinigen, Korrosionsschutz auf Stahlteile an der Blattwurzel.
  - **Tip protectors** aufsetzen, in Polyethylen einwickeln.
  - Nabe mit Systemöl einölen, Abdeckung über den slip ring.
  - Dichtungen, die älter als 10 Jahre sind, entsorgen.
- **Long term off wing**: Alle **6 Monate** durchbewegen und neu konservieren (**exercise and re-inhibit**).
  - Ablauf: Blätter in den vollen Reverse bewegen, 500–600 cm³ Öl in den Kreuzkopf füllen, die Blätter 4–5 Mal hin und her bewegen.
- **On wing**:
  - Unter Dach alle **3 Monate** durchbewegen, im Freien **monatlich**. Jeweils dreimal durch den ganzen Verstellbereich. Keine schnellen Verstellungen, das schont die Dichtungen.
  - 6–12 Monate außer Betrieb → Funktionscheck.
  - Mehr als 12 Monate → zerlegen, prüfen, neu schmieren.
- **Depreservation**:
  - Mehr als 3 Jahre gelagert → auf Korrosion prüfen.
  - Mehr als 5 Jahre → Gummiteile tauschen, innere Korrosion prüfen, Spinner und De-Icing prüfen.
  - Vor dem Einbau Konservierungsöl ablassen, O-Ringe prüfen, **clock angle** beachten.
- **Composite**: nicht einölen oder fetten – Gefahr der Delamination.
- **Wood**: **horizontal** lagern, damit sich die Feuchtigkeit gleichmäßig verteilt. Klimatisierter Raum.
- **Hochdruckreiniger** an Blattwurzel und Lagern vermeiden, er wäscht das Fett aus.
- Alles Durchbewegen im **Propeller Log Book** dokumentieren.

---

## Prüfungsfallen – Kurzliste
1. CTM → fine, ATM → coarse.
2. Start und Steigflug = **fine** (hohe Drehzahl), Reiseflug = **coarse**.
3. Underspeed → Öl rein → fine. Overspeed → Öl raus → coarse (bei der Konfiguration im PDF).
4. Contra-rotating (eine Achse) ≠ counter-rotating (zwei Motoren).
5. Slip = (geometric − effective) / geometric.
6. Tracking: Metall 1/16 in, Holz 1/8 in.
7. Reverse nur mit WOW. Beta range = der Pilot steuert den Blattwinkel direkt.
8. De-icing: cyclic timer, immer nur ein Propeller zugleich, null period. Anti-icing = kontinuierlich.
9. Synchronising = gleiche Drehzahl. Synchrophasing = zusätzlich der Phasenwinkel.
10. Kein Materialabtrag an der Blattwurzel. Nach dem Blending immer NDT.

---

## Fragen zum Diskutieren im Auto (Voice-Modus)
Diese Datei in einem neuen Claude-Chat anhängen und sagen: *„Frag mich zu Modul 17 ab, eine Frage nach der anderen, mit englischen Fachbegriffen.“*

1. Warum hat ein Propellerblatt einen Twist? Was würde ohne Twist passieren?
2. Erkläre den Unterschied zwischen blade angle und angle of attack. Wann sind beide gleich?
3. Ein Flugzeug geht vom Reiseflug in den Steigflug. Was macht der Governor Schritt für Schritt?
4. Welche Kräfte wollen das Blatt nach fine, welche nach coarse drehen?
5. Wie funktioniert Feathering bei einem Double-acting-Propeller?
6. Was ist der Unterschied zwischen Alpha range und Beta range?
7. Warum braucht man einen WOW-Switch für Reverse?
8. Synchronising oder synchrophasing – was reduziert was?
9. Warum heizt der De-Icing-Timer immer nur einen Propeller gleichzeitig?
10. Du findest eine Kerbe von 0,02 in an der Leading edge. Wie gehst du vor?
11. Welche NDT-Methode nimmst du bei Composite-, welche bei Aluminiumblättern?
12. Ein Propeller war 8 Monate on wing außer Betrieb. Was ist zu tun?
13. Was ist der kritische Motor, und warum?
14. Rechne: geometric pitch 60 in, effective pitch 48 in. Wie groß ist der Slip?
   *(Antwort: 20 %)*
