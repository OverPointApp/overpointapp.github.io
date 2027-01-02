# OPHTML-Format

[English](ophtml.md) · [한국어](ophtml.ko.md) · [日本語](ophtml.ja.md) · [简体中文](ophtml.zh-Hans.md) · [Français](ophtml.fr.md) · **Deutsch** · [Anleitung](guide.de.md)

**Entwurf 1.0** · [Startpräsentation](../examples/starter.html) · [Interaktives Beispiel](../examples/demo.html) · [JavaScript-API-Beispiel](../examples/api.html)

**OPHTML** ist das HTML-basierte Präsentationsformat von OverPoint. Jede Präsentation besteht aus einer einzelnen UTF-8-HTML-Datei (`.ophtml`), die sich in OverPoint unter macOS öffnen und als `.html` gesichert oder kopiert direkt in jedem Webbrowser ausführen lässt.

Standard-HTML, -CSS und -JavaScript innerhalb des Dokuments übernehmen Layout, Animationen, 3D-Grafiken, Video, Ton, Navigation und Einblendschritte. Das OPHTML-Format legt die minimalen Konventionen fest, anhand derer OverPoint und KI-Tools Folien, Schritte, Vortragsnotizen sowie Editor-Objekte erkennen – und Änderungen sicher in die Quelldatei zurückschreiben.

- **Schnellstart** – Kopiere [`starter.html`](../examples/starter.html) und dupliziere oder sortiere ganze `<section>`-Elemente innerhalb von `<main>` neu. Der vollständige Code steht auch in [Abschnitt 9](#9-vollständige-startpräsentation). Das enthaltene Skript hält Seitenzahlen und Gesamtfolienzahl automatisch synchron. Alternativ erstellt **Ablage → Neu** in OverPoint eine leere OPHTML-1.0-Präsentation.
- **Regelstufen** – **Erforderlich** kennzeichnet Regeln für eine neue, bearbeitbare OPHTML-Präsentation. **Empfohlen** sind Praktiken, die Navigation, manuelle Bearbeitung und KI-Änderungen zuverlässiger machen. **Optional** sind Attribute für zusätzliche Metadaten bei Bedarf.
- **Kompatibilität und Weiterentwicklung** – OverPoint öffnet auch [bestehende HTML-Präsentationen](#7-kompatibilität-mit-bestehenden-präsentationen) nach bestem Wissen und erzwingt beim Laden einer Datei nicht jede Regel. Befolge die Erweiterungsregeln in [Abschnitt 5](#5-erweiterbarkeit-und-versionierung), damit heute erstellte Präsentationen auch in künftigen Versionen gültig bleiben.

## 1. Datei- und Dokumentstruktur

### Datei und Metadaten

| Status | Element | Regel |
| --- | --- | --- |
| Erforderlich | Datei | Als UTF-8-HTML-Dokument sichern. Neue Präsentationen nutzen standardmäßig `.ophtml` und öffnen sich im Finder per Doppelklick in OverPoint. OverPoint öffnet außerdem `.html`, `.htm` und `.xhtml`. Zum direkten Ansehen im Browser eine `.html`-Kopie sichern oder teilen. |
| Erforderlich | Dokumentkopf | `<meta charset="utf-8">` und ein aussagekräftiges `<title>`-Element innerhalb von `<head>` angeben. |
| Empfohlen | Einzeldatei | CSS und JavaScript direkt in derselben HTML-Datei einbetten, damit die Präsentation eigenständig im Browser läuft und reibungslos mit dem integrierten KI-Editor funktioniert (der auf einer einzelnen HTML-Kopie arbeitet). |
| Empfohlen | Bilder und Medien | Bilder als `data:`-URLs einbetten, an der langen Seite höchstens etwa 2.000 Pixel groß. Längere Videos und Tonaufnahmen als eigene Dateien im Ordner der Präsentation oder einem Unterordner ablegen (Dateien an anderen Orten kann OverPoint nicht lesen), über einen relativen Pfad wie `media/intro.mp4` einbinden und zusammen mit der Präsentation verschieben. |
| Empfohlen | Formatversion | Die angestrebte OPHTML-Version auf `<html>` deklarieren, etwa `<html lang="de" data-overpoint-version="1.0">`. Siehe [Versionsregeln](#versionsregeln). |

### Folienstruktur

| Status | Element | Regel |
| --- | --- | --- |
| Erforderlich | Folienelemente | Pro Folie genau ein `<section class="slide">…</section>` in Vortragsreihenfolge direkt in den Quelltext schreiben. Mindestens eine Folie aufnehmen und Folien nicht ineinander verschachteln. |
| Erforderlich | Aktuelle Folie | Nach der Initialisierung und nach jedem Wechsel muss genau eine Folie die Klasse `is-active` tragen. Per CSS sicherstellen, dass nur diese Folie sichtbar und interaktiv ist. |
| Erforderlich | Folientitel | Jeder Folie eine Überschrift (`h1`, `h2` oder `h3`) geben oder `data-title` setzen. Verwende `data-title`, wenn in der Folienliste eine kürzere Bezeichnung stehen soll. |
| Empfohlen | Container | Alle Folien als direkte Kindelemente eines einzigen `<main>`-Elements anordnen. |
| Empfohlen | Folienkennung (`id`) | Jeder Folie eine dokumentweit eindeutige, mit einem Buchstaben beginnende `id` geben und diese beim Umsortieren oder Umbenennen beibehalten. Interne Links (`<a href="#time-plan">`) und Quelltextänderungen nutzen `id`, um der richtigen Folie zugeordnet zu bleiben. |
| Optional | Abschnittsbezeichnung | Auf jeder Folie, neben deren Titel in der Folienliste ein Abschnitt angezeigt werden soll, `data-section="Agenda"` setzen. |
| Optional | Übersprungene Folie | Eine Folie mit `data-overpoint-skip` versehen, um sie beim Vortrag auszulassen. Während des Vortrags übergeht OverPoint sie in beide Richtungen und zeigt sie nur, wenn sie in der Folienliste ausgewählt wird oder der Vortrag mit ihr beginnt. In der Folienanzahl, in exportierten Dateien und in der Browseransicht bleibt sie enthalten. |

Eine Präsentation mit [eigener Folien-Engine](#6-api-für-eigene-folien-engines) darf ihre Folien ohne diese Elemente zeichnen. `window.OverPointDeck` liefert dann Folienanzahl, Position, Schritte, Titel und Notizen anstelle der Elemente und Attribute aus den Abschnitten 1 bis 3; die Pfeiltasten folgen weiterhin Abschnitt 2. OverPoint führt eine solche Präsentation wie gewohnt vor, ihre Folien lassen sich jedoch nicht von Hand bearbeiten.

Die folgende Folie zeigt auf dem Bildschirm „Wie nutzen wir die 20 Minuten?“ und erscheint in der Folienliste als „Zeitplan“ unter dem Abschnitt „Agenda“. Das vollständige CSS und Navigationsskript findest du in [Abschnitt 9](#9-vollständige-startpräsentation).

```html
<section class="slide" id="time-plan" data-section="Agenda" data-title="Zeitplan"
         data-steps="2" data-step="0">
  <h2>Wie nutzen wir die 20 Minuten?</h2>
  <p data-at="1" hidden>Erste 5 Min. – Die Frage in einem Satz festhalten.</p>
  <p data-at="2" hidden>Nächste 15 Min. – Optionen vergleichen, Verantwortliche benennen und Frist setzen.</p>
  <aside class="notes" hidden>
    <p>Das Team fragen, wie es die Zeit aufteilen würde.<br>Antwort abwarten, bevor der erste Schritt eingeblendet wird.</p>
    <p>Beim zweiten Schritt jemanden bitten, die Entscheidung zu übernehmen.</p>
  </aside>
</section>
```

Verwende `h1` für Titelfolien und `h2` für Inhaltsfolien, wenn das zu deinem Design passt. Titel- und Schlussfolien zählen genau wie jede andere Folie. Für die Gestaltung kannst du zusätzliche Klassen wie `cover` ergänzen.

## 2. Schritte und Navigation

### Schritt-Attribute

Ein Schritt blendet zusätzliche Inhalte innerhalb derselben Folie ein oder verändert ihr Aussehen. **Schritt 0 ist die Ausgangsansicht.** Eine Folie mit `data-steps="2"` hat drei Zustände: Schritt 0 (Ausgangsansicht), Schritt 1 (erste Einblendung) und Schritt 2 (zweite Einblendung).

| Attribut | Bedeutung | Gesetzt von |
| --- | --- | --- |
| `data-steps` | Anzahl der Schritte nach der Ausgangsansicht, `N`. Auf Folien ohne Schritte `0` verwenden oder das Attribut weglassen. | Autor/in |
| `data-step` | Aktueller Schritt als Ganzzahl von `0` bis `N`. Bei jeder Schrittänderung auf der aktuellen Folie aktualisieren. | Präsentationsskript |
| `data-at` | Schritt, ab dem ein Element erstmals erscheint. Das Element bleibt sichtbar, solange der aktuelle Schritt mindestens diesem Wert entspricht. Mehrere Elemente können sich einen Schritt teilen. | Autor/in |

OverPoint liest `data-step` und `data-steps`, um die Position zu verfolgen und die Vorschau **Nächste** darzustellen, während das eigene Skript der Präsentation Elemente ein- und ausblendet. Das Startskript setzt `hidden` auf jedes Element, dessen `data-at` größer als der aktuelle Schritt ist.

**Empfohlen** – Setze `data-at` auf jedes einzublendende Element. `data-steps` entspricht dann dem höchsten `data-at`-Wert auf der Folie oder ist größer, wenn [CSS spätere Schritte verwendet](#hervorheben-und-austauschen-nach-schritt). Da das Markup den Einblendschritt jedes Elements explizit angibt, können Editoren und KI-Tools Einblendungen hinzufügen oder umsortieren, ohne das Skript der Präsentation analysieren zu müssen. Präsentationen mit eigener Einblendlogik dürfen `data-at` weglassen.

### Hervorheben und Austauschen nach Schritt

`data-at` fügt nur Inhalte hinzu. Um etwas bei einem bestimmten Schritt hervorzuheben, auszutauschen oder auszublenden, verwende das `data-step` der Folie in einem CSS-Selektor. Das Skript der Präsentation hält dieses Attribut ohnehin aktuell, sodass kein weiteres Skript oder Attribut nötig ist.

```css
/* Hebt bei Schritt 1 die erste und bei Schritt 2 die zweite Zeile hervor. */
#results[data-step="1"] .first,
#results[data-step="2"] .second { background: #fff1c2; }

/* Zeigt den Hinweis nur bei Schritt 1. */
#results:not([data-step="1"]) .hint { visibility: hidden; }
```

Zähle auch diese Schritte in `data-steps` mit: Diese Folie braucht `data-steps="2"`, selbst wenn keines ihrer Elemente ein `data-at` hat.

### Tastaturnavigation und URL-Hash

Das Skript der Präsentation muss diese Regeln einhalten, damit sich die Navigation in OverPoint und im Browser identisch verhält:

1. **Rechte Pfeiltaste (Erforderlich)** – Einen Schritt weitergehen. Beim letzten Schritt die nächste Folie bei Schritt 0 öffnen.
2. **Linke Pfeiltaste (Erforderlich)** – Einen Schritt zurückgehen. Bei Schritt 0 die vorherige Folie bei ihrem letzten Schritt öffnen.
3. **An beiden Enden anhalten (Erforderlich)** – Nicht von der letzten Folie zurück zur ersten springen; ein Umlauf verhindert, dass OverPoint das Ende der Präsentation erkennt.
4. **Zustand sofort aktualisieren (Erforderlich)** – Sichtbaren Inhalt, `is-active` und `data-step` gemeinsam aktualisieren, sobald ein Wechsel beginnt – auch wenn noch ein visueller Übergang abläuft.
5. **URL-Hash synchronisieren (Empfohlen)** – Eins-basierte Foliennummern ab `#1` verwenden. `location.hash` beim Laden sowie bei `hashchange` auslesen, die entsprechende Folie bei Schritt 0 öffnen und den Hash beim Folienwechsel synchron halten, damit OverPoint direkt zu entfernten Folien springen kann. Werden zusätzlich Folien-`id`-Hashes wie `#time-plan` unterstützt, funktionieren auch Querverweise zwischen Folien (nach dem Sprung die Foliennummer in die URL zurückschreiben).

Tastaturnavigation bei `keydown` verarbeiten:

- Synthetische Tastaturereignisse auch dann zulassen, wenn `event.isTrusted` den Wert `false` hat, da OverPoint Pfeiltasten programmatisch weiterleitet.
- Formularsteuerelemente (`input`, `textarea`, `select`, `button`, `[contenteditable]`), IME-Texteingaben (`event.isComposing`), Kurzbefehle mit Sondertasten (`metaKey`, `ctrlKey`, `altKey`) sowie `Enter`, das einen fokussierten Link öffnet, nicht abfangen.
- Optional `Space`, `PageDown` und `ArrowDown` mit dem nächsten Schritt, `PageUp` und `ArrowUp` mit dem vorherigen Schritt sowie `Home`/`End` mit der ersten und letzten Position verknüpfen.

### Verhalten der Vorschau „Nächste“

Die Vorschau **Nächste** in OverPoint zeigt das Ergebnis eines einzelnen Drucks auf die rechte Pfeiltaste. Hier sind alle fünf Positionen der [Startpräsentation](../examples/starter.html):

| Position | Aktuelle Ansicht | Vorschau „Nächste“ |
| --- | --- | --- |
| Folie 1 | Titelfolie | Folie 2 mit Frage und Einleitung |
| Folie 2 · 0/2 | Frage und Einleitung | Erste 5 Min. eingeblendet |
| Folie 2 · 1/2 | Erste 5 Min. eingeblendet | Nächste 15 Min. eingeblendet |
| Folie 2 · 2/2 | Beide Zeitblöcke | Folie 3, die Schlussfolie |
| Folie 3 | Schlussfolie | Hinweis „Ende der Präsentation“ |

## 3. Vortragsnotizen

### Regeln zum Verfassen

Vortragsnotizen gehören zu einer Folie und bleiben über alle Schritte dieser Folie hinweg gleich.

- **Erforderlich** – Notizen in einem einzigen `<aside class="notes">` innerhalb der Folie ablegen. Hat eine Folie keine Notizen, das Element weglassen; OverPoint legt es beim ersten Eintippen einer Notiz automatisch an.
- **Erforderlich** – Notizen im Browser und in der Publikumsansicht mit der folgenden CSS-Regel ausblenden, damit auch später im Editor ergänzte Notizen abgedeckt sind.
- **Empfohlen** – Beim manuellen Schreiben von Notizen das Attribut `hidden` ergänzen. Für eine einzelne Zeile reinen Text verwenden, `<br>` für Zeilenumbrüche und `<p>` für Absätze (einfache Zeilenumbrüche im HTML-Quelltext werden zu Leerzeichen zusammengefasst). OverPoint hält jede mit `hidden` markierte Notiz in allen Folienansichten verborgen – selbst wenn eine Stylesheet-Regel wie `aside { display: block !important }` das Attribut `hidden` sonst überschreiben würde.

```css
.notes { display: none !important; }
```

In der Referentenansicht erscheinen die Notizen aus dem Beispiel in Abschnitt 1 als drei Zeilen über zwei Absätze:

```text
Das Team fragen, wie es die Zeit aufteilen würde.
Antwort abwarten, bevor der erste Schritt eingeblendet wird.

Beim zweiten Schritt jemanden bitten, die Entscheidung zu übernehmen.
```

### Änderungen sichern und teilen

- **Änderungen sichern** – OverPoint baut den Inhalt einer bearbeiteten Notiz aus reinem Text neu auf: Eine einzelne Zeile wird als maskierter Text gespeichert, mehrere Zeilen nutzen `<p>` und `<br>`. OverPoint kann Aufzählungszeichen einer Liste anzeigen, doch beim Bearbeiten des Notiztexts können ursprüngliches Listen-Markup, Links und Inline-Hervorhebungen verworfen werden.
- **Präsentation teilen** – Ausgeblendete Notizen verbleiben im Quelltext der Datei. Wähle vor der Weitergabe einer `.html`-Datei an das Publikum oder vor der Veröffentlichung im Web in OverPoint **Ablage → Als HTML ohne Notizen exportieren …**, um eine Kopie ohne die Notizen zu erstellen. Liefert ein Skript die Notizen (etwa `OverPointDeck.notes`), lassen sie sich nicht aus der Datei entfernen; OverPoint erstellt dann keine Kopie und nennt den Grund. Ein [PDF](#drucken-und-pdf) enthält keine Notizen.

## 4. Laufzeitumgebung und Quelltextbearbeitung

### Drei Ansichten und Synchronisierung

OverPoint lädt dasselbe OPHTML-Dokument in drei Webansichten – **Referentenansicht**, **Publikumsansicht** und Vorschau **Nächste**. Halte Folienanzahl und Reihenfolge in allen drei Ansichten identisch.

- **Layout und Seitenverhältnis** – Die Startpräsentation passt eine 16∶9-Bühne bei Bedarf mit Rändern in das Fenster ein; grundsätzlich funktioniert jedoch jedes Seitenverhältnis. Gib jeder Folie `position: relative` oder `position: absolute` über die gesamte Bühne, damit Editor-Objekte fest an dieser Folie verankert bleiben.
- **Responsive Skalierung** – Folieninhalte sollten ihre Proportionen bei jeder Fenstergröße wahren. Lege entweder die `font-size` der Bühne in Viewport-Einheiten fest (`min(1vw, 1.77778vh)` für 16∶9) und verwende innen `em`, oder skaliere eine Bühne mit festen `px`-Maßen als Einheit.
- **Deterministische Darstellung und Zeigersynchronisierung** – Ändere Reihenfolge oder Struktur der Folien nicht anhand der aktuellen Uhrzeit oder ungeseedeter Zufallswerte. Verarbeite für interaktive Effekte, die auf beiden Bildschirmen sichtbar sein sollen, Zeigerereignisse in JavaScript, statt dich allein auf CSS `:hover` zu verlassen.
- **Skripte laufen dreimal** – Jede Ansicht führt das Skript der Präsentation für sich aus, und alle drei teilen sich denselben `localStorage`. Vermeide alles, was nur einmal geschehen darf, etwa Daten an einen Server zu senden oder eine gespeicherte Summe zu erhöhen.
- **Medien und Vorschau-Animationen** – Ton wird ausschließlich über die Publikumsansicht abgespielt; Referentenansicht und Vorschau „Nächste“ werden automatisch stummgeschaltet. In der Vorschau „Nächste“ werden Übergänge sofort im Endzustand dargestellt und Endlosanimationen angehalten, damit das Vorschaubild ruhig steht. Dort trifft auch `matchMedia('(prefers-reduced-motion: reduce)')` zu, sodass ein Skript, das diese Einstellung beachtet, direkt den fertigen Zustand zeigen kann.
- **Vollbild** – Ruft eine Präsentation `requestFullscreen()` auf, etwa über eine eigene Vollbild-Schaltfläche, startet OverPoint den Vortrag. Während des Vortrags bewirkt der Aufruf nichts. Im Webbrowser funktioniert er wie gewohnt.
- **Quelltextabgleich und Bearbeitbarkeit** – Schreibe öffnende und schließende Tags jeder Folie direkt in die Datei. Werden Folien zur Laufzeit dynamisch erzeugt, entfernt oder umsortiert, kann der Editor Folien unter Umständen nicht mehr dem Quelltext zuordnen (aktualisiere Diagramme und dynamische Widgets stattdessen innerhalb bestehender Folien). Das Sichern von Änderungen setzt eine beschreibbare lokale UTF-8-Datei voraus; Webadressen öffnen sich nur zum Vortragen. Da der integrierte KI-Editor allein auf einer Kopie der HTML-Datei arbeitet, sollten CSS und JavaScript, die er anpassen soll, direkt in dieser Datei stehen.

### Drucken und PDF

**Empfohlen** – Sorge dafür, dass beim Drucken jede Folie eine eigene Seite erhält. Ein Browser druckt nur, was sichtbar ist; ohne eine solche Regel wird nur die aktuelle Folie gedruckt. Die [Startpräsentation](#9-vollständige-startpräsentation) verwendet `@page` und `@media print` in ihrem CSS und zeigt beim Ereignis `beforeprint` alle Folien an, jede mit ihrem letzten Schritt.

In OverPoint setzt **Ablage → Als PDF exportieren …** jede Folie bei ihrem letzten Schritt auf eine eigene Seite, auch in einer Präsentation ohne Druckregeln. Vortragsnotizen sind nicht enthalten.

Um ein PDF in einem Webbrowser zu erstellen, öffne dort die `.html`-Kopie, wähle **Drucken** und sichere das Ergebnis als PDF. Vortragsnotizen werden nicht gedruckt. Übernimmt der Browser das Seitenformat der Präsentation nicht, wähle Papier im Querformat.

### Editor-Objekte

Ein Editor-Objekt ist ein Element innerhalb einer Folie, das OverPoint mithilfe zweier Attribute erstellt und in der Quelldatei nachverfolgt:

| Attribut | Bedeutung |
| --- | --- |
| `data-overpoint` | Objektart. Version 1.0 definiert `text` (Textfeld), `picture` (eingebettetes Bild), `video` (Video), `table` (bearbeitbare Tabelle), `shape` (Rechteck oder Ellipse), `line` (Linie oder Pfeil) und `image` (Platzhalter mit Beschreibung eines später einzufügenden Bilds). Spätere Versionen können weitere Arten ergänzen. |
| `data-overpoint-id` | Dokumentweit eindeutige Kennung, um das Objekt im Quelltext wiederzufinden. |

OverPoint positioniert Editor-Objekte absolut innerhalb ihrer Folie und speichert `left`, `top` und `width` als Prozentwerte im `style`-Attribut. Formen, Linien und `image`-Platzhalter speichern zusätzlich `height` als Prozentwert.

- **Folieninhalt und Objekte** – Schreibe den Inhalt einer Folie als gewöhnliches HTML (Überschriften, Absätze, Listen, Tabellen), das vom CSS der Präsentation angeordnet wird. Dieser Text lässt sich samt seinen Zeilenumbrüchen mit `<br>` in OverPoint per Doppelklick an Ort und Stelle umschreiben. Stehen in einem Element neben dem Text andere Elemente wie `<strong>` oder `<img>`, wird jeder Textabschnitt dazwischen einzeln umgeschrieben. Links, Schaltflächen, Formularelemente, `<pre>` und Text, den ein Skript erzeugt, änderst du mit dem integrierten KI-Editor oder im Quelltext. Von Hand verschieben, in der Größe ändern, formatieren und löschen lassen sich nur Editor-Objekte. Mache deshalb aber nicht den gesamten Inhalt zu Objekten: Ein Objekt bleibt an seiner festen Position, sodass sich das Layout nicht mehr anpasst, wenn sich der Text ändert.
- **Schriftgröße** – Ein neues Textfeld oder ein neuer Platzhalter übernimmt zunächst die Fließtextgröße der Folie und verwendet die `p`- oder `li`-Deklaration der Präsentation wieder, sofern sie dieselbe Größe ergibt (etwa `2.25em`, `2.1vw` oder `40px` auf einer als Einheit skalierten Bühne). Andernfalls nutzt OverPoint `em`, wenn Folientext mit dem Fenster skaliert, und `px` nur bei fester Textgröße.
- **Bilder (`picture`)** – Enthält ein einzelnes `<img>`-Element mit einer `data:`-URL als `src`, damit die Präsentation eine einzelne Datei bleibt. Die Höhe passt sich automatisch der Breite an.
- **Videos (`video`)** – Enthält ein `<video>`-Element. Das Attribut `poster` ist eine `data:`-URL für das erste Bild. Für Videos bis 50 MB ist `src` eine `data:`-URL, für größere Videos ein relativer Pfad zu einer Datei im Präsentationsordner oder in einem Unterordner.
- **Tabellen (`table`)** – Enthält ein in OverPoint hinzugefügtes oder auf die Folie eingesetztes `<table>`-Element. Seine Zellen lassen sich per Doppelklick an Ort und Stelle umschreiben, und seine Zeilen und Spalten lassen sich hinzufügen oder löschen, sofern es keine verbundenen Zellen enthält.
- **Formen (`shape`)** – Ein Rechteck oder eine Ellipse, gezeichnet durch das CSS des Elements selbst. `background` ist die Füllung, `border` die Kontur, und `border-radius` rundet die Ecken ab (`50%` ergibt eine Ellipse). Ein `<span>` im Element enthält den Text, der sich per Doppelklick an Ort und Stelle umschreiben lässt.
- **Linien und Pfeile (`line`)** – Enthält ein Inline-`<svg>` mit einer `<line>`, die zwei gegenüberliegende Ecken des Elements verbindet. Ihre Enden sind in Prozent angegeben. `color` am Element ist die Linienfarbe, `stroke-width` an der `<line>` die Linienstärke, und `<marker>`-Elemente im selben `<svg>` zeichnen die Pfeilspitzen. Eine waagerechte Linie hat eine `height` von `0%`, eine senkrechte eine `width` von `0%`. Damit sie gezeichnet wird, braucht das `<svg>` daher `min-width: 1px`, `min-height: 1px` und `overflow: visible`.
- **Überschriften** – Ein Textfeld kann ein Überschriftselement sein. Der Titel, den OverPoint einer neuen Folie hinzufügt, ist ein `<h2>` (oder die auf anderen Folien genutzte Überschriftsebene) und zugleich ein `data-overpoint="text"`-Objekt.
- **Zusätzliche Eigenschaften und Erhalt** – Artspezifische Eigenschaften gehören in `data-overpoint-…`-Attribute auf demselben Element. Halte diese Attribute für Editor-Objekte frei: Bewahre beim Bearbeiten ihre IDs und Positionen, vergib beim Duplizieren neue eindeutige IDs und entferne `data-overpoint*`-Attribute, wenn du einen `image`-Platzhalter durch fertigen Inhalt ersetzt. Erkennt eine OverPoint-Version eine Objektart nicht, zeigt sie das Element wie gezeichnet an, deaktiviert die direkte Bearbeitung daran und lässt seinen Quelltext unangetastet.

### Folien hinzufügen und entfernen

- **Folie hinzufügen** – OverPoint fügt die neue Folie direkt nach der aktuellen ein und übernimmt das Tag der aktuellen Folie sowie die Klassen, die alle Folien der Datei gemeinsam haben (ohne `is-active`), damit CSS und Skript der Präsentation sie erkennen. Es vergibt eine eindeutige `id` der Form `slide-N` sowie ein Titel-`text`-Objekt und lädt die Präsentation anschließend neu, da Präsentationsskripte Folien meist beim Laden zählen. Findet das Skript der Präsentation seine Folien anhand fortlaufender `data-slide`-Nummern, nummeriert OverPoint die nachfolgenden Folien neu. Zählt die Präsentation das neue Element nicht als Folie oder findet ihr Skript die Folien anhand fortlaufender Nummern in der `id` und würde die neue Folie diese Nummernfolge unterbrechen, lässt OverPoint die Datei unverändert und meldet den Grund.
- **Folie entfernen** – OverPoint entfernt das Folienelement samt vorangehendem Zeilenumbruch und verweigert das Löschen der letzten verbleibenden Folie. Nummern in `data-slide` und `id` werden wie beim Hinzufügen einer Folie behandelt. Verweist ein Skript der Präsentation oder eine andere Folie auf DOM-Elemente oder SVG-`<defs>` innerhalb der entfernten Folie, kann OverPoint ein ausgeblendetes `data-overpoint-stub`-Platzhalterelement ohne Folientext und Notizen stehen lassen, damit die übrigen Folien weiterhin funktionieren. Trug die entfernte Folie das einzige `is-active` der Datei, verschiebt OverPoint `is-active` auf die nächste Folie (oder am Ende der Präsentation auf die vorherige), sodass weiterhin genau eine Folie aktiv startet, und lädt die Präsentation anschließend neu.
- **Vorlage für neue Präsentationen** – **Ablage → Neu** erzeugt eine minimale OPHTML-1.0-Präsentation mit einer Titelfolie samt bearbeitbaren Textfeldern für Titel und Untertitel, einem Basis-Stylesheet für Überschriften und Fließtext sowie demselben Navigationsskript und denselben Druckregeln wie in der Startpräsentation.

## 5. Erweiterbarkeit und Versionierung

Diese Regeln stellen sicher, dass heute verfasste OPHTML-Präsentationen in künftigen Versionen gültig bleiben und aktuelle OverPoint-Versionen auch Präsentationen darstellen können, die für spätere Versionen geschrieben wurden. Sie gelten für OverPoint, Autorinnen und Autoren sowie jedes Werkzeug, das eine Präsentation bearbeitet – einschließlich KI-Editoren.

### Reservierte Namen

| Für OPHTML reserviert | In 1.0 verwendet |
| --- | --- |
| `data-overpoint` sowie jedes Attribut mit dem Präfix `data-overpoint-` | `data-overpoint`, `data-overpoint-id`, `data-overpoint-skip`, `data-overpoint-stub`, `data-overpoint-version` |
| Globales Objekt `window.OverPointDeck` | Die [API für eigene Folien-Engines](#6-api-für-eigene-folien-engines) |
| Globale Variablen mit Präfix `__overpoint` oder `__OVERPOINT` sowie Elemente der Form `overpoint-…` | Zur Laufzeit während der Anzeige injizierte Objekte (werden nie in die Datei geschrieben) |

Die in 1.0 eingeführten Kurznamen bleiben unverändert: die Klassen `slide`, `is-active`, `notes` sowie die Attribute `data-title`, `data-section`, `data-steps`, `data-step`, `data-at`. **Jeder nach 1.0 ergänzte Name beginnt mit `data-overpoint-`.** Keine spätere Version weist anderen Klassen oder Attributen eine besondere Bedeutung zu, sodass alle übrigen Namen frei für dein eigenes Markup bleiben (wähle für eigene Datenattribute ein eigenes Präfix wie `data-acme-…`).

### Geltungsbereiche von Attributen

Jedes OPHTML-Attribut steht direkt auf dem Element, das es beschreibt, verteilt auf drei Ebenen:

| Bereich | Element | In 1.0 definiert |
| --- | --- | --- |
| Präsentation | `<html>` | `data-overpoint-version` |
| Folie | Folienelement (oder ausgeblendeter Platzhalter) | `id`, `data-title`, `data-section`, `data-steps`, `data-step`, `data-overpoint-skip`, `data-overpoint-stub` |
| Objekt / Element | Element innerhalb einer Folie | `data-at`, `data-overpoint`, `data-overpoint-id` |

Künftige Versionen erweitern OPHTML, indem sie Attribute in einem dieser Bereiche ergänzen oder neue Arten für [Editor-Objekte](#editor-objekte) einführen. Werte sind ganze Zahlen, Schlüsselwörter oder kurze Zeichenketten im Klartext; boolesche Schalter werden wie `hidden` allein durch das Vorhandensein des Attributs aktiviert.

### Unbekannte Namen

- **Lesen** – Unbekannte `data-overpoint-…`-Attribute, Attributwerte oder Objektarten ignorieren. Eine Präsentation niemals wegen einer unbekannten Erweiterung abweisen.
- **Bearbeiten** – Unbekannte Attribute und Objekte unverändert erhalten. Beim Umsortieren oder Kopieren von Folien Attribute zusammen mit ihrem Element mitnehmen; in Kopien lediglich `id` und `data-overpoint-id` neu vergeben.
- **Präsentationsskript** – `data-overpoint-…`-Attribute im DOM unangetastet lassen. `data-step` ist das einzige Attribut, das vom Skript der Präsentation aktualisiert wird.

### Versionsregeln

`data-overpoint-version` hält die angestrebte Version der OPHTML-Spezifikation im Format `major.minor` fest:

- **Nebenversion (`minor`)** – Darf Namen im reservierten Namensraum, Werte oder Objektarten ergänzen, während bestehende Regeln unverändert bleiben. Eine 1.0-Präsentation ist eine gültige 1.x-Präsentation, und ein 1.0-Leseprogramm stellt eine 1.x-Präsentation dar, wobei es Neuerungen ignoriert.
- **Hauptversion (`major`)** – Darf die Bedeutung bestehender Regeln ändern. Ein Leseprogramm öffnet höhere Hauptversionen dennoch mithilfe der Fallback-Erkennungsreihenfolge aus [Abschnitt 7](#7-kompatibilität-mit-bestehenden-präsentationen).
- **Fehlende Versionsangabe** – Wird mit derselben Fallback-Erkennungsreihenfolge eingelesen.

OverPoint liest `data-overpoint-version` aus und übergibt den Wert an den integrierten KI-Editor. Derzeit verzweigt das Ladeverhalten nicht nach Version.

## 6. API für eigene Folien-Engines

Präsentationen auf Basis von Canvas, WebGL oder eigenen JavaScript-Frameworks, die keine gewöhnlichen `.slide`-Abschnitte nutzen, können `window.OverPointDeck` bereitstellen – wie in [`api.html`](../examples/api.html) gezeigt. Implementiere nur die Funktionen, die du benötigst; herkömmliche `.slide`-Präsentationen können dieses Objekt vollständig weglassen.

```js
window.OverPointDeck = {
  count: () => 24,                                // Gesamtzahl der Folien
  state: () => ({ index: 3, step: 1, steps: 7 }), // Vierte Folie, Schritt 1 von 7
  goto: (index, step) => { /* Zu dieser Folie und diesem Schritt wechseln */ },
  next: () => { /* Einen Schritt weitergehen */ },
  prev: () => { /* Einen Schritt zurückgehen */ },
  title: index => 'Folientitel',
  section: index => 'Abschnittsbezeichnung',
  notes: index => 'Vortragsnotizen',
};
```

| Funktion | Vertrag |
| --- | --- |
| `count()` | Gibt die Folienanzahl zurück. Fehlt die Funktion, prüft OverPoint `state().count` und zählt andernfalls die Folienelemente im HTML. |
| `state()` | Gibt `{ index, step, steps }` synchron zurück. Der Folien-`index` ist **nullbasiert**, `step` ist der aktuelle Schritt und `steps` die Anzahl der Schritte nach der Ausgangsansicht. Wenn `state()` implementiert wird, müssen alle drei Felder geliefert werden. |
| `goto(index, step)` | Springt zur angeforderten Folie und zum angegebenen Schritt – `goto(1, 2)` wählt beispielsweise die zweite Folie bei Schritt 2 aus. |
| `next()`, `prev()` | Geht gemäß den Regeln aus Abschnitt 2 einen Schritt vor oder zurück. |
| `title(index)`, `section(index)`, `notes(index)` | Gibt den Folientitel, die Abschnittsbezeichnung bzw. die Vortragsnotizen als Zeichenkette zurück. |

- **Asynchrone Navigation** – Laufen `goto()`, `next()` oder `prev()` asynchron ab, gib ein Promise zurück, das aufgelöst wird, sobald `state()` die neue Position meldet. Die Vorschau „Nächste“ wartet auf den Abschluss dieses Promises.
- **Positionswechsel** – OverPoint liest `state()` nach jeder Eingabe und einmal pro Sekunde. Eine Präsentation, die von selbst weiterläuft, muss nichts melden.
- **Aufwärtskompatibilität** – OverPoint ruft nur Funktionen auf, die auf dem Objekt definiert sind; künftige Versionen können daher optionale Methoden ergänzen, ohne ältere Präsentationen zu beeinträchtigen. Ignoriere unerwartete Argumente; OverPoint ignoriert ebenso unbekannte Felder in Rückgabewerten.
- **Quelltextbearbeitung** – Direkte Bearbeitungen im Quelltext erfordern weiterhin entsprechende Folienelemente in der HTML-Datei.

## 7. Kompatibilität mit bestehenden Präsentationen

### Erkennungsreihenfolge

OverPoint erkennt auch Präsentationen, die für andere HTML-Präsentationswerkzeuge (wie Reveal.js oder Swiper) erstellt wurden. Die folgende Tabelle zeigt die Suchreihenfolge; definieren mehrere Quellen dasselbe Feld, überdeckt ein früherer Treffer alle nachfolgenden.

| Feld | Wie OverPoint es ausliest |
| --- | --- |
| Folien | Prüft `.reveal .slides > section` → `.slide` → `[data-slide]` → `.swiper-slide` → gängige `section`-Layouts (`main > section` usw.). Verwendet den ersten passenden Selektor und zählt nur die äußersten Treffer. `.slide` und `[data-slide]` erfordern mindestens einen Treffer, alle anderen mindestens zwei. |
| Aktuelle Folie | Sucht nach einer einzelnen Folie mit aktiver Klasse (`is-active`, `active`, `present`, `current` usw.). Schätzt andernfalls die Folie mit der größten sichtbaren Fläche im Viewport. |
| Titel | `OverPointDeck.title(i)` → nicht leeres `data-title` → erstes `h1`, `h2` oder `h3` in Dokumentreihenfolge → `aria-label`. Fällt bei leerem Ergebnis auf die Foliennummer zurück. |
| Abschnittsbezeichnung | `OverPointDeck.section(i)` → `data-sec` → `data-section` |
| Notizen | `OverPointDeck.notes(i)` → `data-notes` auf der Folie (ein leerer Wert bedeutet: keine Notizen) → Notizelemente innerhalb der Folie (`.notes`, `.speaker-notes`, `.speakernotes`, `[data-speaker-notes]`, `[role="note"]`). |
| Schritte | Fehlt `data-step`, wird die Anzahl der `.fragment`-Elemente mit einer Klasse wie `visible`, `is-visible`, `shown` oder `active` als aktueller Schritt gezählt. Fehlt auch `data-steps`, wird `.fragment` für die Gesamtzahl gezählt. |
| Formatversion | Liest `data-overpoint-version` auf `<html>`; jeder Wert wird akzeptiert. |
| Frühere Namen | Liest `data-webpoint`, `data-webpoint-id`, `data-webpoint-version` und `WebPointDeck` identisch zu `data-overpoint` und `OverPointDeck`. |

### Wenn Notizen nicht bearbeitet werden können

Erscheinen Vortragsnotizen zwar in der Referentenansicht, lassen sich dort aber nicht direkt bearbeiten, prüfe diese Ursachen:

- Die Präsentation definiert `OverPointDeck.notes(i)`, wodurch Notizen per Skript geliefert werden und die direkte Bearbeitung deaktiviert ist.
- Eine Folie enthält mehrere Notizelemente; OverPoint kann sie gemeinsam auslesen, aber nicht entscheiden, welches Element beim Speichern überschrieben werden soll.
- Die angezeigte Notiz weicht von der in der Datei gespeicherten Notiz dieser Folie ab (etwa weil ein Skript Notizen zur Laufzeit umschreibt oder Folien ohne `id`-Attribute umsortiert).

Um die direkte Bearbeitung zu aktivieren, fasse die Notizen pro Folie in einem einzigen `<aside class="notes" hidden>` zusammen und entferne konkurrierende `data-notes`-Attribute oder `notes(i)`-Funktionen.

### Mit WebPoint erstellte Präsentationen

Bis einschließlich Version 0.1.1 hieß OverPoint **WebPoint**, und die Formatattribute begannen mit `data-webpoint` sowie `WebPointDeck`. Bestehende Präsentationen müssen nicht angepasst werden: OverPoint lässt die früheren Attributnamen auf vorhandenen Objekten unverändert und verwendet `data-overpoint` für neu hinzugefügte Objekte, sodass beide in einer Datei nebeneinander bestehen können. Verwende in neuen Präsentationen stets `data-overpoint` und `OverPointDeck`. Sind sowohl `OverPointDeck` als auch `WebPointDeck` vorhanden, hat `OverPointDeck` Vorrang.

## 8. Checkliste und KI-Prompt

### Checkliste vor dem Vortrag

- [ ] Datei in einem Webbrowser öffnen: Nur die erste Folie ist sichtbar und beide Pfeiltasten funktionieren.
- [ ] Prüfen, ob die Folienliste in OverPoint die richtige Folienanzahl, Reihenfolge, Titel und Abschnittsbezeichnungen anzeigt.
- [ ] Bestätigen, dass jede Folien-`id` eindeutig ist und `data-steps` der Nummer des letzten Schritts der Folie entspricht, sodass jeder Druck auf die rechte Pfeiltaste etwas verändert.
- [ ] Eine Folie in der Liste auswählen (öffnet bei Schritt 0), über eine Folie mit Einblendschritten hinweg zur nächsten Folie blättern und mit der linken Pfeiltaste prüfen, ob zum letzten Schritt der vorherigen Folie zurückgekehrt wird.
- [ ] Prüfen, ob die Vorschau „Nächste“ einem einzelnen Druck auf die rechte Pfeiltaste entspricht und die Navigation an beiden Enden der Präsentation anhält.
- [ ] Bestätigen, dass die Vortragsnotizen zur aktuellen Folie passen und sowohl auf dem Publikumsbildschirm als auch im Browser verborgen bleiben.
- [ ] In einer Testkopie eine vorhandene Notiz bearbeiten und einer Folie ohne Notiz eine neue hinzufügen; sichern und erneut öffnen, um Zeilenumbrüche und Absätze zu überprüfen.
- [ ] Ein Textfeld hinzufügen und die Fenstergröße ändern, um zu prüfen, ob relative Position und Skalierung erhalten bleiben.
- [ ] Die Druckvorschau in einem Webbrowser öffnen und prüfen, ob jede Folie eine eigene Seite erhält.
- [ ] Aus jeder `.html`-Kopie, die extern geteilt werden soll, private Vortragsnotizen entfernen.

### Prompt für externe KI-Tools

Innerhalb von OverPoint kannst du direkt mit **⌘K** über den integrierten KI-Bereich arbeiten. Wenn du eine OPHTML-Präsentation mit einem externen KI-Tool (wie ChatGPT oder Claude) erzeugst, hänge die [Startpräsentation](../examples/starter.html) an oder füge ihren Code aus [Abschnitt 9](#9-vollständige-startpräsentation) ein, beschreibe Thema und Zielgruppe und füge diesen Prompt hinzu:

> Erstelle eine einzelne UTF-8-HTML-Datei gemäß OPHTML 1.0 unter Verwendung der Struktur, des Navigationsskripts und der Druckregeln aus der angehängten Startpräsentation. Behalte `data-overpoint-version="1.0"` auf `<html>` bei und bette CSS sowie JavaScript direkt in die Datei ein. Schreibe jede Folie direkt in den Quelltext als `<section class="slide">` mit eindeutiger `id` und setze `is-active` nur auf die jeweils aktuelle Folie. Gib jeder Folie einen Titel, lege Vortragsnotizen in genau einem `<aside class="notes" hidden>` pro Folie ab und blende Notizen per CSS aus (`.notes { display: none !important; }`). Halte die Anzahl der Schritte nach der Ausgangsansicht in `data-steps`, den Einblendschritt jedes Elements in `data-at` und den nullbasierten aktuellen Schritt in `data-step` fest. Um etwas bei einem bestimmten Schritt hervorzuheben oder auszutauschen, verwende CSS auf Basis des `data-step` der Folie. Navigiere mit der rechten und linken Pfeiltaste jeweils einen Schritt weiter bzw. zurück, halte an beiden Enden an und unterstütze `#1`-basierte URL-Hash-Links. Füge über die Startpräsentation hinaus keine `data-overpoint*`-Attribute hinzu und stelle sicher, dass die Datei eigenständig in jedem Webbrowser läuft.

## 9. Vollständige Startpräsentation

Dies ist der vollständige Quelltext von [`starter.html`](../examples/starter.html) mit dem Stylesheet, dem Navigationsskript und den Druckregeln, die oben beschrieben sind. Sichere ihn als `.ophtml` oder `.html` und ersetze die Folien in `<main>` durch deine eigenen.

<!-- code: ../examples/starter.html -->

## 10. Lizenz

Copyright © 2026 OverPoint. Der Text dieser OPHTML-Spezifikation steht unter der Lizenz [Creative Commons Namensnennung 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/); die Startpräsentation sowie die HTML-, CSS- und JavaScript-Codebeispiele in diesem Dokument stehen (mit Ausnahme der Marken und Markenassets von OverPoint) unter der Lizenz [MIT No Attribution (MIT-0)](license.de.md). Jeder darf lizenzgebührenfrei OPHTML-kompatible Präsentationen, Editoren, Viewer und KI-Tools erstellen und entwickeln.
