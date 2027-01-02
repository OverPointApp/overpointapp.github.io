# OverPoint-Anleitung

[English](guide.md) · [한국어](guide.ko.md) · [日本語](guide.ja.md) · [简体中文](guide.zh-Hans.md) · [Français](guide.fr.md) · **Deutsch** · [OPHTML-Format](ophtml.de.md) · [Probleme und Vorschläge](https://overpoint.app/de/support/)

Erfahre, wie du auf deinem Mac Präsentationen mit KI erstellst, Folien von Hand verfeinerst und mit der Referentenansicht vorträgst.

![Referentenansicht mit der aktuellen Folie links, der Vorschau „Nächste“ und den Notizen rechts sowie dem Timer darunter](presenter-en.png)

## 1. Installation und Updates

OverPoint erfordert einen **Mac mit Apple-Chip** (M1 oder neuer) mit **macOS 13 Ventura oder neuer**.

### Über die DMG-Datei installieren

1. Lade das DMG-Installationsprogramm von [overpoint.app](https://overpoint.app/de/) herunter. Die SHA-256-Prüfsummen zur Überprüfung findest du unter [Versionshinweise](../releases).
2. Öffne die DMG-Datei und ziehe **OverPoint** in den Ordner **Programme**.
3. Wirf das Image aus und starte **OverPoint** aus dem Ordner **Programme**. Offizielle Versionen sind mit einer Developer ID signiert und von Apple notarisiert.

Falls macOS meldet, dass die App beschädigt sei, öffne sie nicht – befolge stattdessen [Apples Hinweise zum sicheren Öffnen von Apps](https://support.apple.com/de-de/102445).

### OverPoint aktualisieren

Automatische Updates sind standardmäßig aktiviert. OverPoint sucht im Hintergrund regelmäßig nach neuen Versionen und installiert heruntergeladene Updates beim Beenden der App (während eines laufenden Vortrags warten Suche und Installation).

- **Manuell prüfen** – Wähle in der Menüleiste **OverPoint → Nach Updates suchen…**.
- **Zeitplan ändern** – Öffne **OverPoint → Einstellungen …** (⌘,), um stündlich, alle 6 Stunden, täglich oder wöchentlich prüfen zu lassen oder **OverPoint automatisch aktualisieren** ein- und auszuschalten.
- Bewahre `OverPoint.app` mit Schreibrechten in `/Applications` oder `~/Applications` auf, damit die automatische Installation beim Beenden reibungslos funktioniert.

## 2. Dateien öffnen, sichern und teilen

### `.ophtml`- und `.html`-Dateien

Das Standarddateiformat von OverPoint ist **`.ophtml`** und enthält gewöhnliches UTF-8-HTML.

- **Erstellen und öffnen** – Beim Start öffnet OverPoint eine leere Titelfolie, die du sofort bearbeiten kannst. Drücke **⌘O** (**Ablage → Öffnen …**) oder ziehe eine Datei ins Fenster, um `.ophtml`-, `.html`- oder `.htm`-Präsentationen zu öffnen, oder doppelklicke im Finder auf eine beliebige `.ophtml`-Datei.
- **PowerPoint oder PDF importieren** – Wähle **Ablage → Importieren…** (**⇧⌘I**), um eine vorhandene Datei mit KI in eine neue OverPoint-Präsentation umzuwandeln. PowerPoint-Dateien (`.pptx` und `.ppt`) werden Folie für Folie mitsamt Layout, Text, Tabellen, Bildern und Vortragsnotizen übernommen; bei PDF-Dateien fragt OverPoint zuerst im Chat nach, welche Art von Folien erstellt werden soll.
- **Webadresse öffnen** – Drücke **⇧⌘O** (**Ablage → Adresse öffnen …**), um eine Online-Präsentation über ihre URL zu laden (nur zum Vortragen).
- **Für Browser teilen** – Um eine Kopie weiterzugeben, die sich direkt in jedem Webbrowser öffnen lässt, wähle **Ablage → Als HTML ohne Notizen exportieren …**: OverPoint erstellt eine `.html`-Kopie ohne die Vortragsnotizen und lässt die geöffnete Präsentation unverändert. Sollen die Notizen mitgeschickt werden, wähle **Sichern unter …** (⇧⌘S) und lass den Dateinamen auf `.html` enden.
- **Als PDF exportieren** – **Ablage → Als PDF exportieren …** setzt jede Folie auf eine eigene Seite, so wie sie bei ihrem letzten Schritt aussieht. Vortragsnotizen sind nicht enthalten, der Text im PDF lässt sich durchsuchen und kopieren, und sichtbare Web- und E-Mail-Links auf der Folie bleiben anklickbar.

### Sichern, Widerrufen und Sicherungskopien

- **Sichern (⌘S)** – Schreibt deine Änderungen auf das Laufwerk. Ungesicherte Änderungen zeigen **Bearbeitet** im Fenstertitel, und OverPoint fragt vor dem Schließen oder Beenden nach.
- **Widerrufen (⌘Z) und Wiederholen (⇧⌘Z)** – Gehe schrittweise zurück und vor – sowohl bei manuellen Bearbeitungen als auch bei KI-Änderungen. Der Verlauf bleibt über das Sichern hinweg erhalten, bis du die Präsentation schließt.
- **Automatische Sicherungskopien und externe Änderungen** – Vor dem ersten Sichern einer bestehenden Datei sichert OverPoint das Original unter `~/Library/Application Support/OverPoint/Backups/` (die 30 neuesten Kopien bleiben erhalten). Extern geänderte Dateien werden automatisch neu geladen, solange du keine ungesicherten Änderungen hast; andernfalls fragt OverPoint vor dem Überschreiben nach.
- **Ungesicherte Änderungen wiederherstellen** – Wenn OverPoint unerwartet beendet wird, prüfe beim nächsten Start die angezeigte Uhrzeit und entscheide, ob du deine Arbeit wiederherstellen möchtest. Änderungen der letzten Sekunden und Text, den du gerade eingegeben hast, können fehlen.
- **Auf eine Sicherungskopie zurücksetzen** – Wähle unter **Ablage → Auf Sicherungskopie zurücksetzen** die gewünschte Version aus. Die Originaldatei bleibt bis zum Sichern unverändert. Mit `⌘Z` kannst du die Wiederherstellung rückgängig machen.
- **Schließen vs. Beenden** – **⌘W** (oder die rote Schließen-Taste) schließt nur das aktuelle Dokumentfenster. Drücke **⌘Q**, um OverPoint zu beenden.

## 3. Folien bearbeiten

Neue Präsentationen und lokale Dateien öffnen sich im dreigeteilten Editor: Links wählst du Folien in der Liste aus, in der Mitte bearbeitest du die aktuelle Folie und die Vortragsnotizen, und rechts sprichst du im Chat mit der KI.

![Der Editor mit Titelfolie, Folienliste, bearbeitbaren Notizen und dem KI-Chat](editor-en.png)

Die obere Werkzeugleiste gliedert die Werkzeuge in vier Gruppen:

| Gruppe | Steuerelemente |
| --- | --- |
| Ablage | Öffnen (⌘O), Sichern (⌘S) |
| Bearbeiten | Widerrufen (⌘Z), Wiederholen (⇧⌘Z), Löschen (entfernt das ausgewählte Objekt oder die aktuelle Folie, wenn nichts ausgewählt ist) |
| Einfügen | Neue Folie (⇧⌘N), Text (⌥⌘T), Bild (⌥⌘I), Video, Platzhalter (⌥⌘P), Tabelle, Formen |
| Präsentation | Bildschirmlayout wählen (Referentenansicht · Folienansicht), Vortragen (⌘↩) |

### Folien, Text, Bilder und Notizen

- **Folien anordnen, hinzufügen, kopieren und löschen** – Ziehe Folien in der Liste **Folien** auf der linken Seite an eine andere Stelle, um ihre Reihenfolge zu ändern, oder wähle mit `⇧`-Klick und `⌘`-Klick mehrere Folien aus, um sie gemeinsam zu verschieben oder zu löschen. Klicke mit der rechten Maustaste für **Neue Folie** (`⇧⌘N`), **Leere Folie einfügen**, **Ausschneiden**, **Kopieren**, **Einsetzen** (auch in eine andere Präsentation), **Duplizieren** (`⇧⌘D`) oder **Folie löschen** (mindestens eine Folie muss erhalten bleiben). Ist kein Objekt ausgewählt, löscht auch das Papierkorb-Symbol in der Werkzeugleiste die aktuelle Folie.
- **Folien überspringen (⇧⌘H)** – Wähle **Bearbeiten → Folie überspringen** oder klicke mit der rechten Maustaste in die Liste **Folien** und wähle **Überspringen**, um die ausgewählten Folien beim Vortrag auszulassen, ohne sie zu löschen. In der Liste sind sie mit **Übersprungen** gekennzeichnet, und während eines Vortrags werden sie von den Pfeiltasten und der Vorschau **Nächste** übergangen. Eine übersprungene Folie erscheint trotzdem, wenn du sie in der Folienliste auswählst oder den Vortrag mit ihr beginnst. Wähle erneut **Folie überspringen**, um die Folien wieder in den Vortrag aufzunehmen. In exportierten PDF- und HTML-Dateien bleiben übersprungene Folien enthalten.
- **Aus anderen Apps einsetzen (⌘V)** – Setze Zellen aus Excel, Numbers oder Google Tabellen als bearbeitbare Tabelle ein (Doppelklick auf eine Zelle bearbeitet den Text), füge Formen, Diagramme, Vektorgrafiken, Bildschirmfotos, im Finder kopierte Bilddateien oder eine in der App „Vorschau“ kopierte PDF-Seite unter Erhalt der Transparenz als Bilder ein oder setze Text und Listen als Textfeld ein. Auf der Folie platzierte Objekte lassen sich ebenfalls mit **Ausschneiden** (`⌘X`), **Kopieren** (`⌘C`) und **Einsetzen** (`⌘V`) bearbeiten.
- **Text (⌥⌘T)** – Klicke oder ziehe auf der Folie, um ein Textfeld zu platzieren, tippe deinen Text ein und drücke zum Abschluss `Esc` oder klicke außerhalb des Felds. Beim Ändern der Fenstergröße skaliert der Text proportional mit der Folie.
- **Bild (⌥⌘I)** – Bettet ein Bild direkt in die Datei ein, sodass deine Präsentation als einzelne Datei portabel bleibt. Große Fotos werden automatisch optimiert.
- **Video** – Wähle **Bearbeiten → Video hinzufügen …** oder ziehe eine MP4-, M4V- oder MOV-Datei aus dem Finder auf die Folie. Beim Bearbeiten spielst du das Video per Doppelklick ab. Videos bis 50 MB werden in die Präsentation eingebettet. Schicke bei größeren Videos die verknüpften Dateien mit und behalte die Ordnerstruktur samt einem etwaigen Ordner `media` bei. Im PDF erscheint das erste Bild des Videos.
- **Platzhalter (⌥⌘P)** – Ziehe einen gestrichelten Rahmen auf und beschreibe eine Grafik oder Abbildung, die du einplanen möchtest. Fülle ihn später selbst aus oder bitte die KI, ihn zu ersetzen.
- **Tabelle** – Klicke in der Werkzeugleiste auf **Tabelle**, um eine leere Tabelle auf die Folie zu setzen, und doppelklicke dann auf eine Zelle, um sie auszufüllen (`Tab` springt zur nächsten Zelle). Um Zeilen und Spalten hinzuzufügen oder zu löschen, klicke auf eine Zelle und wähle einen Befehl unter **Format → Tabelle**. Enthält eine Tabelle verbundene Zellen, bitte die KI, ihre Zeilen und Spalten zu ändern.
- **Formen, Linien und Pfeile** – Klicke in der Werkzeugleiste auf **Formen**, wähle aus, was du zeichnen möchtest, und ziehe auf der Folie. Ein einfacher Klick fügt die Form in Standardgröße ein. Halte beim Ziehen `⇧` gedrückt, um ein Quadrat, einen Kreis oder eine Linie in 45°-Schritten zu zeichnen. Doppelklicke auf eine Form, um darin zu schreiben, und klicke eine Linie an und ziehe an einem Ende, um nur dieses zu verschieben. Füllfarbe, Linienfarbe, Linienstärke und Pfeilspitzen änderst du in der Formatleiste oder im Menü **Format**.
- **Format (Formatleiste und Menü „Format“)** – Wähle ein Objekt aus, um die Formatleiste oberhalb der Folie einzublenden. Ändere Textgröße (`⌘>`, `⌘<`), Fettschrift (`⌘B`), Farbe und Ausrichtung für das ganze Textfeld oder die ganze Tabelle, hole das Objekt ganz nach vorne, lege es ganz nach hinten oder dupliziere es (`⌘D`). Das Menü **Format** enthält dieselben Befehle.
- **Verschieben, Größe ändern und bearbeiten** – Ziehe Objekte an eine neue Position (sie richten sich dabei an der Folie und an anderen Objekten aus; halte `⌘` gedrückt, um sie frei zu bewegen), ziehe am Anfasser unten rechts zum Ändern der Größe, doppelklicke zum Bearbeiten von Text und drücke `⌫` (Rückschritttaste) oder klicke auf das Papierkorb-Symbol zum Entfernen. Text, der zum Layout der Folie selbst gehört, etwa ein von der KI geschriebener Inhalt, ist kein Objekt. Du kannst ihn trotzdem an Ort und Stelle bearbeiten: Doppelklicke darauf, tippe deinen Text ein und drücke zum Abschluss `Return` oder `Esc` oder klicke außerhalb. Mit `⇧Return` beginnst du eine neue Zeile. Stehen fette Wörter, Links oder Bilder im Text, doppelklicke genau auf die Buchstaben, die du ändern möchtest: Bearbeitet wird nur der Teil dazwischen. Wenn du Links, Schaltflächen, Codeblöcke, von einem Skript geschriebenen Text oder das Layout und die Bilder des Inhalts ändern möchtest, bitte die KI darum oder bearbeite den HTML-Quelltext.
- **Mit mehreren Objekten arbeiten** – Klicke Objekte mit gedrückter `⇧`-Taste an, ziehe von einer leeren Stelle der Folie aus einen Rahmen, der sie vollständig umschließt, oder klicke auf eine leere Stelle der Folie und drücke `⌘A`, um alle auszuwählen. Danach kannst du sie gemeinsam verschieben, formatieren, kopieren, duplizieren oder löschen. Wähle **Format → Objekte ausrichten**, um ihre Kanten auszurichten oder sie gleichmäßig zu verteilen. Die Größe änderst du für jedes Objekt einzeln.
- **Suchen und Ersetzen (⌘F)** – Wähle **Bearbeiten → Suchen und Ersetzen…**, um den Text auf allen Folien und in den Vortragsnotizen zu durchsuchen. Drücke im Suchfeld `Return`, um zum nächsten Treffer zu springen, und klicke dann auf **Ersetzen** für diesen Treffer oder auf **Alle ersetzen** für alle Treffer. Ein einziges `⌘Z` widerruft **Alle ersetzen**. Text in Links, Schaltflächen, Codeblöcken und Vektorzeichnungen sowie Text, den ein Skript schreibt, wird nicht durchsucht.
- **Vortragsnotizen (⌥⌘N)** – Schreibe in das Notizfeld unterhalb der Folie. Notizen erscheinen ausschließlich in der Referentenansicht und bleiben auf dem Publikumsbildschirm sowie in Webbrowsern verborgen.

Kann OverPoint eine dynamisch erzeugte Folie nicht eindeutig ihrer HTML-Quelle zuordnen, lässt es die Datei unverändert und erklärt die Ursache – verwende in solchen Fällen den KI-Chat, um die Präsentation anzupassen.

## 4. Mit KI erstellen und bearbeiten

Du kannst Folien ganz ohne verbundenen KI-Dienst erstellen, bearbeiten und präsentieren – oder einen KI-Coding-Agenten verbinden, um aus Stichpunkten komplette Vorträge zu entwerfen und Layouts, Diagramme sowie Animationen im Gespräch zu verfeinern.

### Claude Code, Codex oder Antigravity einrichten

1. Drücke **⌘K**, um den Chat-Bereich zu fokussieren, und wähle [Claude Code](https://claude.com/claude-code), Codex oder [Antigravity CLI](https://antigravity.google). Ein Konto beim gewählten Dienst ist erforderlich, und es gelten dessen Nutzungslimits.
2. Ist das CLI-Werkzeug noch nicht installiert, klicke auf **Installieren** und bestätige die Ausführung des offiziellen Installationsprogramms (weder Node.js noch ein Administratorpasswort nötig).
3. Klicke auf **Anmelden** und schließe die Authentifizierung im Browser ab (erhältst du einen Code, setze ihn in das Chat-Eingabefeld ein und drücke `Return`). Wähle nach der Anmeldung dein bevorzugtes **Modell** und die **Denktiefe** (Effort).

Wenn du die Installation oder Anmeldung außerhalb von OverPoint im Terminal oder in einer Desktop-App vornimmst, klicke im Chat-Bereich auf die Aktualisieren-Taste (`↻`).

### Anfragen senden und Dateien anhängen

- **Kontextbezogene Anfragen** – OverPoint übergibt automatisch die aktuelle Foliennummer, den Titel und den Einblendschritt, sodass du direkt fragen kannst: „Kürze den Titel dieser Folie auf eine Zeile“ oder „Blende dieses Diagramm Klick für Klick ein.“ Wähle zuvor ein oder mehrere Objekte aus, um gezielt diese anzusprechen („Mach dieses Bild doppelt so breit“).
- **Referenzanhänge** – Klicke auf die Büroklammer, ziehe Dateien in den Chat oder setze Bilder und Bildschirmfotos direkt in das Eingabefeld ein. Du kannst **bis zu 6 Dateien pro Anfrage mit jeweils bis zu 200 MB** anhängen.
- **KI-Tool wechseln oder neu beginnen** – Wenn du zu einem anderen KI-Tool wechselst, übernimmt es deine letzte Unterhaltung über die geöffnete Präsentation. Um ohne die bisherige Unterhaltung zu beginnen, klicke oben im Chat auf **Neue Unterhaltung** (die Sprechblase mit dem Pluszeichen). Der Chatverlauf wird gelöscht, deine Präsentation und noch nicht gesendeter Text bleiben erhalten.

| Dateityp | Was die KI erhält |
| --- | --- |
| PDF | Text pro Seite sowie gerenderte Seitenbilder (bis zu 80 Seiten) |
| PowerPoint (`.pptx`, `.ppt`) | Folientext, Layoutpositionen, Tabellen, Vortragsnotizen und eingebettete Bilder |
| Word · RTF · ODT | Extrahierter Dokumenttext |
| Bilder und Textdateien | Originalinhalt (HEIC, TIFF und BMP werden automatisch in PNG umgewandelt) |

Exportiere Dateien aus Keynote, Pages und Numbers vor dem Anhängen als PDF oder `.pptx`.

> **Datenschutzprüfung vor dem Senden:** Beim Senden einer Anfrage werden eine Kopie der aktuellen Präsentation (einschließlich ungesicherter Änderungen) sowie alle angehängten Dateien an den gewählten KI-Anbieter hochgeladen. Hänge externe CSS-Dateien an, die der Agent benötigt, sowie Bilder, die er sehen muss, auch wenn sie schon auf einer Folie sind, und prüfe die Unterlagen vor dem Senden auf vertrauliche Daten. Wenn du das KI-Tool wechselst, erhält auch der neu gewählte Anbieter mit deiner nächsten Anfrage deine letzte Unterhaltung über die Präsentation und die dabei angehängten Dateien.

### Live-Vorschau und Änderungen übernehmen

- **Live-Vorschau** – Während die KI Folien schreibt oder bearbeitet, erscheinen aktualisierte Folien live im Editor und in der Folienliste. Die Vorschau verändert dein geöffnetes Dokument noch nicht: Wenn du während einer laufenden Anfrage sicherst oder einen Vortrag startest, wird der Stand vor der Anfrage verwendet.
- **Übernehmen oder widerrufen** – Sobald die Anfrage abgeschlossen ist, übernimmt OverPoint die Änderung in einem Schritt – drücke jederzeit **⌘Z**, um sie zu widerrufen. Brichst du eine längere Anfrage vorzeitig ab, klicke auf **So weit übernehmen**, um die bis dahin fertiggestellten Folien zu behalten.

## 5. Präsentation vortragen

1. Schließe bei Bedarf einen externen Bildschirm oder Projektor an und wähle in der Werkzeugleiste **Referentenansicht** oder **Folienansicht**.
2. Klicke auf **Vortragen** oder drücke **⌘↩**. Der Timer startet, und OverPoint verhindert automatisch den Ruhezustand des Bildschirms sowie Bildschirmschoner.
3. Blättere mit den Pfeiltasten, der `Leertaste` oder einem Funk-Presenter weiter. Die Vorschau **Nächste** zeigt, was ein einzelner Druck auf die rechte Pfeiltaste (`→`) als Nächstes einblendet – einschließlich Zwischenschritten auf der aktuellen Folie.
4. Mausbewegungen über Diagramme, das Ziehen von Schiebereglern oder Klicks auf Schaltflächen auf deiner aktuellen Folie werden in Echtzeit auf den Publikumsbildschirm gespiegelt, während Video und Ton ausschließlich über die Publikumsanzeige wiedergegeben werden.
5. Drücke erneut **⌘↩** – oder **Esc**, wenn Laserpointer und Stift ausgeschaltet sind –, um den Vortrag zu beenden und zum Editor zurückzukehren.

### Bildschirmlayouts

Wechsle das Layout jederzeit über die Werkzeugleiste, das Menü **Vortrag** oder während des Vortrags über die untere Leiste:

| Layout | Dein Bildschirm | Externer Bildschirm |
| --- | --- | --- |
| Referentenansicht | Aktuelle Folie, Vorschau „Nächste“, Vortragsnotizen und Timer | Folien im Vollbild |
| Folienansicht | Folien im Vollbild | Folien im Vollbild |

- **Einzelner Bildschirm & Videokonferenzen** – Wähle an einem einzelnen Bildschirm bei der Bildschirmfreigabe in Videoanrufen die **Folienansicht**, damit Teilnehmende nur die Folien sehen.
- **Folien ausblenden und Bildschirme tauschen** – Drücke **⌘B**, um den Publikumsbildschirm vorübergehend auszublenden, und **⌥⌘S**, um Referenten- und Publikumsbildschirm zu tauschen. Die Referentenansicht schaltet die macOS-Bildschirmsynchronisierung während des Vortrags vorübergehend aus und stellt sie danach wieder her.
- **Tipp für 4K-Bildschirme** – An einem externen 4K-Monitor oder -Projektor sorgt die macOS-Skalierung „Sieht aus wie 1920 × 1080“ (HiDPI) für eine flüssige Darstellung beider Ansichten.

### Laserpointer und Zeichenwerkzeuge

![Referentenansicht mit geöffneten Zeichenwerkzeugen, roter Unterstreichung und gelber Textmarkierung](ink-en.png)

Hebe Details live sowohl auf deinem Bildschirm als auch auf der Publikumsanzeige hervor, ohne die Präsentationsdatei zu verändern:

- **Laserpointer (⌘L)** – Verwandelt den Zeiger in einen roten Laserpunkt mit kurzer Bewegungsspur, während sich interaktive Steuerelemente auf der Folie weiterhin normal anklicken lassen.
- **Stift und Textmarker (⌘P)** – Zeichne mit **Stift**, **Textmarker** oder **Radiergummi** (strichweise) in acht Farben (**Stiftfarbe**) oder klicke auf das Papierkorb-Symbol, um alle Zeichnungen auf der aktuellen Folie zu löschen. Zeichnungen bleiben beim Blättern auf der jeweiligen Folie erhalten und werden am Ende des Vortrags automatisch gelöscht.
- Solange der Zeichenmodus aktiv ist, zeichnen Mausbewegungen mit gedrückter Taste, statt Folienelemente anzuklicken; blättere mit der Tastatur weiter und drücke **⌘P** oder **Esc**, um den Stift abzulegen.

### Timer und Erscheinungsbild

![Der Editor im Dunkelmodus mit Folienliste, Notizen und KI-Chat](editor-dark-en.png)

- **Vortragsdauer** – Lege unter **Vortrag → Vortragsdauer** eine Zielzeit fest (wird pro Präsentation gemerkt). Der Timer färbt sich bei 3 verbleibenden Minuten gelb und bei Zeitüberschreitung rot.
- **Erscheinungsbild (⌘,)** – Wähle unter **OverPoint → Einstellungen …** (oder unter **Darstellung → Erscheinungsbild**) zwischen **Wie System**, **Hell** und **Dunkel** und passe die Textgröße im Chat an (11–20 pt). **Dunkle Referentenansicht während des Vortrags** (standardmäßig aktiviert) dunkelt die umgebende Bedienoberfläche in dunklen Räumen ab, ohne die Farben deiner Folien zu verändern.
- **Sprache** – Folgt automatisch deiner macOS-Systemsprache auf Deutsch, Englisch, Koreanisch, Japanisch, Vereinfachtem Chinesisch und Französisch.

## 6. Kurzbefehle und Beispielpräsentationen

### Tastaturkurzbefehle

Hat die Folie den Fokus, gehen gewöhnliche Tasten (Pfeiltasten, `Leertaste` usw.) direkt an die Präsentation, während OverPoint während eines Vortrags `⌘`-Kurzbefehle und `Esc` nutzt.

#### Vortragssteuerung

| Kurzbefehl | Aktion |
| --- | --- |
| ⌘↩ | Vortrag starten oder beenden |
| Esc | Laserpointer oder Stift ablegen (oder den Vortrag beenden, wenn keines von beiden aktiv ist) |
| ⌘L | Laserpointer ein-/ausschalten |
| ⌘P | Zeichnen mit Stift und Textmarker ein-/ausschalten |
| ⌘B | Publikumsbildschirm aus- oder wieder einblenden |
| ⌘G | Über die Folienliste zu einer beliebigen Folie springen |
| ⌘T / ⇧⌘T | Timer starten oder anhalten / zurücksetzen |
| ⌘+ / ⌘− | Schriftgröße der Vortragsnotizen vergrößern / verkleinern |
| ⌥⌘S | Referenten- und Publikumsbildschirm tauschen |

#### Dateien und Bearbeitung

| Kurzbefehl | Aktion |
| --- | --- |
| ⌘N / ⌘O / ⇧⌘O | Neue Präsentation / Datei öffnen / Webadresse öffnen |
| ⇧⌘I | PowerPoint- (`.ppt`, `.pptx`) oder PDF-Datei importieren |
| ⌘S / ⇧⌘S | Sichern / Sichern unter … |
| ⌘Z / ⇧⌘Z | Widerrufen / Wiederholen (umfasst manuelle und KI-Änderungen) |
| ⌘X / ⌘C / ⌘V | Objekte, Folien, Tabellen, Grafiken oder Text ausschneiden / kopieren / einsetzen |
| ⌘A | Alle Objekte auf der Folie auswählen |
| ⌘F | Text auf Folien und in Vortragsnotizen suchen und ersetzen |
| ⇧⌘N / ⇧⌘D / ⇧⌘H | Neue Folie einfügen / ausgewählte Folie duplizieren / ausgewählte Folien überspringen |
| ⌥⌘T / ⌥⌘I / ⌥⌘P | Textfeld / Bild / Bildplatzhalter einfügen |
| ⌘> / ⌘< / ⌘B | Text des ausgewählten Objekts vergrößern / verkleinern / fett formatieren |
| ⌘{ / ⌘\| / ⌘} | Text linksbündig / zentriert / rechtsbündig ausrichten |
| ⇧⌘F / ⇧⌘B / ⌘D | Ausgewähltes Objekt ganz nach vorne holen / ganz nach hinten legen / duplizieren |
| ⌥⌘N / ⌘K | Fokus auf Vortragsnotizen / KI-Chat setzen |
| ⌘R | Präsentation bei der aktuellen Folie neu laden |
| ⌘, | Einstellungen öffnen |
| ⌘W / ⌘Q | Dokumentfenster schließen / OverPoint beenden |

### Beispielpräsentationen und OPHTML-Erstellung

Jedes der folgenden Beispiele ist eine eigenständige HTML-Einzeldatei, die du direkt im Browser ausprobieren oder herunterladen und in OverPoint öffnen kannst:

| Beispiel | Datei |
| --- | --- |
| Startpräsentation mit Vortragsnotizen und zwei Einblendschritten (Englisch) | [starter.html](../examples/starter.html) |
| Interaktives Diagramm mit Schieberegler und Schaltfläche (Englisch) | [demo.html](../examples/demo.html) |
| Eigene Folien-Engine mit `window.OverPointDeck` (Englisch) | [api.html](../examples/api.html) |
| OverPoint-Tour mit 12 Folien, Echtzeit-3D und Live-Simulation (Deutsch) | **[Sample.de.html](../examples/Sample.de.html)** |

Die OverPoint-Tour ist außerdem auf [English](../examples/Sample.en.html) · [한국어](../examples/Sample.html) · [日本語](../examples/Sample.ja.html) · [简体中文](../examples/Sample.zh-Hans.html) · [Français](../examples/Sample.fr.html) verfügbar.

Wenn du HTML-, CSS- und JavaScript-Folien direkt selbst schreiben, eine eigene Folien-Engine (`window.OverPointDeck`) anbinden oder `.ophtml`-Dateien mit externen KI-Tools erzeugen möchtest, lies die Spezifikation zum **[OPHTML-Format](ophtml.de.md)**.
