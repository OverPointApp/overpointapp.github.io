# OPHTML format

**English** · [한국어](ophtml.ko.md) · [日本語](ophtml.ja.md) · [简体中文](ophtml.zh-Hans.md) · [Français](ophtml.fr.md) · [Deutsch](ophtml.de.md) · [User guide](guide.md)

**Draft 1.0** · [Starter deck](../examples/starter.html) · [Interactive example](../examples/demo.html) · [JavaScript API example](../examples/api.html)

**OPHTML** is OverPoint’s HTML-based presentation format. Each deck is a single UTF-8 HTML file (`.ophtml`) that opens in OverPoint on macOS and runs directly in any web browser when saved or copied as `.html`.

Standard HTML, CSS, and JavaScript inside the document handle layout, animation, 3D graphics, video, audio, navigation, and step reveals. The OPHTML format defines the minimal conventions OverPoint and AI tools rely on to identify slides, steps, speaker notes, and editor objects—and to write edits back to the source file safely.

- **Quick start** — Copy [`starter.html`](../examples/starter.html), then duplicate or reorder whole `<section>` elements inside `<main>`. Its full code is also in [Section 9](#9-complete-starter-deck). The script keeps the page numbers and total slide count in sync. You can also choose **File → New** in OverPoint to create a blank OPHTML 1.0 deck.
- **Rule levels** — **Required** rules define a new, editable OPHTML deck. **Recommended** practices make navigation, manual editing, and AI edits more reliable. **Optional** attributes add extra metadata when useful.
- **Compatibility and growth** — OverPoint also opens [existing HTML decks](#7-compatibility-with-existing-decks) on a best-effort basis and does not enforce every rule when loading a file. Follow the extension rules in [Section 5](#5-extensibility-and-versioning) so decks authored today remain valid in later versions.

## 1. File and document structure

### File and metadata

| Status | Item | Rule |
| --- | --- | --- |
| Required | File | Save as a UTF-8 HTML document. New decks default to `.ophtml`, which opens in OverPoint on double-click in Finder. OverPoint also opens `.html`, `.htm`, and `.xhtml`. Save or share an `.html` copy for viewing directly in a browser. |
| Required | Document head | Include `<meta charset="utf-8">` and a descriptive `<title>` inside `<head>`. |
| Recommended | Single file | Keep CSS and JavaScript inline in the same HTML file so the deck runs standalone in a browser and works cleanly with the in-app AI editor (which operates on a single HTML copy). |
| Recommended | Pictures and media | Embed pictures as `data:` URLs, at most about 2,000 pixels on the long side. Keep long video and audio as separate files in the deck’s folder or a subfolder (OverPoint cannot read files elsewhere), link to them by a relative path such as `media/intro.mp4`, and move them together with the deck. |
| Recommended | Format version | Declare the target OPHTML version on `<html>`, such as `<html lang="en" data-overpoint-version="1.0">`. See [Version rules](#version-rules). |

### Slide structure

| Status | Item | Rule |
| --- | --- | --- |
| Required | Slide elements | Write one `<section class="slide">…</section>` per slide directly in the source, in presentation order. Include at least one slide and do not nest slides inside one another. |
| Required | Current slide | Exactly one slide must carry the `is-active` class after initialization and after every move. Use CSS so only that slide is visible and interactive. |
| Required | Slide title | Give each slide a heading (`h1`, `h2`, or `h3`) or set `data-title`. Use `data-title` when the slide list should show a shorter label. |
| Recommended | Container | Place all slides as direct children of a single `<main>` element. |
| Recommended | Slide identity (`id`) | Give each slide a document-wide unique `id` starting with a letter, and preserve it when reordering or renaming slides. Internal links (`<a href="#time-plan">`) and source edits rely on `id` to stay attached to the right slide. |
| Optional | Section label | Set `data-section="Agenda"` on each slide that should display a section label beside its title in the slide list. |
| Optional | Skipped slide | Add `data-overpoint-skip` to a slide to leave it out of the talk. While presenting, OverPoint passes over it in both directions and shows it only when it is picked from the slide list or the talk starts on it. It stays in the slide count, in exported files, and in the browser view. |

A deck with a [custom slide engine](#6-custom-slide-engine-api) may draw its slides without these elements. `window.OverPointDeck` then supplies the slide count, position, steps, titles, and notes in place of the elements and attributes in Sections 1–3, and the arrow keys still follow Section 2. OverPoint presents such a deck as usual, but its slides cannot be edited by hand.

The following slide renders “How should we use 20 minutes?” on screen and appears in the slide list as “Time plan” under the “Agenda” section. See [Section 9](#9-complete-starter-deck) for the full CSS and navigation script.

```html
<section class="slide" id="time-plan" data-section="Agenda" data-title="Time plan"
         data-steps="2" data-step="0">
  <h2>How should we use 20 minutes?</h2>
  <p data-at="1" hidden>First 5 min — Write down the question in one sentence.</p>
  <p data-at="2" hidden>Next 15 min — Compare options, name an owner and set a deadline.</p>
  <aside class="notes" hidden>
    <p>Ask the team how they would divide the time.<br>Wait for an answer before revealing the first step.</p>
    <p>At the second step, ask someone to own the decision.</p>
  </aside>
</section>
```

Use `h1` for cover slides and `h2` for content slides if that suits your design. Covers and closing slides count just like any other slide. You may add extra classes such as `cover` for styling.

## 2. Steps and navigation

### Step attributes

A step reveals additional content within the same slide or changes how it looks. **Step 0 is the initial view.** A slide with `data-steps="2"` has three states: step 0 (initial view), step 1 (first reveal), and step 2 (second reveal).

| Attribute | Meaning | Set by |
| --- | --- | --- |
| `data-steps` | Number of steps after the initial view, `N`. Use `0` or omit the attribute on slides without steps. | Author |
| `data-step` | Current step, an integer from `0` through `N`. Update it on the current slide whenever the step changes. | Deck script |
| `data-at` | Step at which an element first appears. The element remains visible while the current step is at least this number. Multiple elements can share a step. | Author |

OverPoint reads `data-step` and `data-steps` to track position and render the Next preview, while the deck’s own script shows and hides elements. The starter script sets `hidden` on every element whose `data-at` exceeds the current step.

**Recommended** — Put `data-at` on every revealed element. `data-steps` is then the highest `data-at` on the slide, or more if [CSS uses later steps](#highlighting-and-swapping-by-step). Because the markup states each element’s reveal step explicitly, editors and AI tools can add or reorder reveals without parsing the deck’s script. Decks with custom reveal logic may omit `data-at`.

### Highlighting and swapping by step

`data-at` only adds content. To highlight, swap, or hide something at a certain step, use the slide’s `data-step` in a CSS selector. The deck’s script already keeps that attribute up to date, so no further script or attribute is needed.

```css
/* Highlight the first row at step 1 and the second at step 2. */
#results[data-step="1"] .first,
#results[data-step="2"] .second { background: #fff1c2; }

/* Show the hint at step 1 only. */
#results:not([data-step="1"]) .hint { visibility: hidden; }
```

Count these steps in `data-steps` too: this slide needs `data-steps="2"` even if nothing on it has a `data-at`.

### Keyboard navigation and URL hash

The deck’s script must follow these rules so navigation behaves identically in OverPoint and in a browser:

1. **Right Arrow (Required)** — Advance one step. At the last step, open the next slide at step 0.
2. **Left Arrow (Required)** — Move back one step. At step 0, open the previous slide at its last step.
3. **Stop at both ends (Required)** — Do not wrap from the last slide back to the first; wrapping prevents OverPoint from detecting the end of the deck.
4. **Update state immediately (Required)** — Update visible content, `is-active`, and `data-step` together as soon as a move starts, even if a visual transition is still playing.
5. **Sync URL hash (Recommended)** — Use one-based slide numbers starting at `#1`. Read `location.hash` on load and on `hashchange`, open that slide at step 0, and keep the hash in sync as slides change so OverPoint can jump directly to distant slides. Supporting slide `id` hashes such as `#time-plan` also enables links between slides (writing the slide number back to the URL after jumping).

Handle keyboard navigation on `keydown`:

- Allow synthetic keyboard events even when `event.isTrusted` is `false`, since OverPoint replays arrow keys programmatically.
- Do not intercept form controls (`input`, `textarea`, `select`, `button`, `[contenteditable]`), IME text composition (`event.isComposing`), modifier shortcuts (`metaKey`, `ctrlKey`, `altKey`), or `Enter`, which opens a focused link.
- Optionally map `Space`, `PageDown`, and `ArrowDown` to the next step, `PageUp` and `ArrowUp` to the previous step, and `Home`/`End` to the first and last positions.

### Next preview behavior

OverPoint’s **Next** preview shows the result of pressing Right Arrow once. Here are all five positions in the [starter deck](../examples/starter.html):

| Position | Current view | Next preview |
| --- | --- | --- |
| Slide 1 | Cover | Slide 2 with its question and introduction |
| Slide 2 · 0/2 | Question and introduction | First 5 min revealed |
| Slide 2 · 1/2 | First 5 min revealed | Next 15 min revealed |
| Slide 2 · 2/2 | Both time blocks | Slide 3, the closing slide |
| Slide 3 | Closing slide | End of deck message |

## 3. Speaker notes

### Authoring rules

Speaker notes belong to a slide and stay the same across all steps of that slide.

- **Required** — Place notes inside a single `<aside class="notes">` within the slide. Omit the element when there are no notes; OverPoint creates it automatically when you first type a note.
- **Required** — Hide notes in the browser and audience view with the CSS rule below so it also covers notes added later by the editor.
- **Recommended** — Add the `hidden` attribute when writing notes by hand. Use plain text for a single line, `<br>` for a line break, and `<p>` for paragraphs (raw line breaks in HTML source collapse into spaces). OverPoint keeps any note marked `hidden` out of sight in all slide views, even when a stylesheet rule such as `aside { display: block !important }` would otherwise override `hidden`.

```css
.notes { display: none !important; }
```

In Presenter View, the notes from the Section 1 example appear as three lines across two paragraphs:

```text
Ask the team how they would divide the time.
Wait for an answer before revealing the first step.

At the second step, ask someone to own the decision.
```

### Saving edits and sharing

- **Saving edits** — OverPoint rebuilds the body of an edited note from plain text: a single line becomes escaped text, and multiple lines use `<p>` and `<br>`. OverPoint can display bullets from a list, but editing the note text can discard the original list markup, links, and inline emphasis.
- **Sharing a deck** — Hidden notes stay in the file source. Before sharing an `.html` file with an audience or publishing it on the web, choose **File → Export as HTML without Notes…** in OverPoint to make a copy with the notes taken out. Where a script supplies the notes (such as `OverPointDeck.notes`), they cannot be cut out of the file, so OverPoint makes no copy and tells you why. A [PDF](#printing-and-pdf) contains no notes.

## 4. Runtime and source editing

### Three views and synchronization

OverPoint loads the same OPHTML document in three web views—**presenter**, **audience**, and **next** preview. Keep the slide count and order identical across all three views.

- **Layout and aspect ratio** — The starter deck fits a 16∶9 stage inside the window with margins where needed, though any aspect ratio works. Give each slide `position: relative` or `position: absolute` filling the stage so editor objects stay anchored to that slide.
- **Responsive scaling** — Slide contents should maintain their proportions at any window size. Either size the stage’s `font-size` in viewport units (`min(1vw, 1.77778vh)` for 16∶9) with `em` inside, or scale a fixed-`px` stage as a single unit.
- **Deterministic rendering and pointer sync** — Avoid changing slide order or structure based on the current time or unseeded randomness. For interactive effects that should appear on both screens, handle pointer events in JavaScript rather than relying on CSS `:hover` alone.
- **Scripts run three times** — Each view runs the deck’s script on its own, and all three share the same `localStorage`. Avoid anything that must happen only once, such as sending data to a server or adding to a stored total.
- **Media and preview animations** — Audio plays only from the audience view; presenter and next views are automatically muted. In the Next preview, transitions and infinite looping animations are settled so the preview stays steady. There, `matchMedia('(prefers-reduced-motion: reduce)')` also matches, so a script that honors it can go straight to the finished state.
- **Full screen** — When a deck calls `requestFullscreen()`, for example from its own full-screen button, OverPoint starts the presentation. The call does nothing while presenting. In a web browser it works as usual.
- **Source alignment and editability** — Write every slide’s opening and closing tags directly in the file. Dynamically creating, removing, or reordering slides at runtime can prevent the editor from matching slides to source (update charts and dynamic widgets inside existing slides instead). Saving edits requires a writable local UTF-8 file; web URLs open for presentation only. Because the in-app AI editor works on a copy of the HTML file alone, keep any CSS or JavaScript it should edit inside that file.

### Printing and PDF

**Recommended** — Give every slide a page of its own when the deck is printed. A browser prints only what is visible, so without such a rule only the current slide comes out. The [starter deck](#9-complete-starter-deck) uses `@page` and `@media print` in its CSS, and on the `beforeprint` event shows all slides, each at its last step.

In OverPoint, **File → Export as PDF…** gives each slide a page of its own at its last step, even in a deck without print rules. Speaker notes are left out.

To make a PDF in a web browser, open the `.html` copy, choose **Print**, and save as PDF. Speaker notes are not printed. If the browser does not adopt the deck’s page size, choose landscape paper.

### Editor objects

An editor object is an element inside a slide that OverPoint creates and tracks in the source file using two attributes:

| Attribute | Meaning |
| --- | --- |
| `data-overpoint` | Object kind. Version 1.0 defines `text` (text box), `picture` (embedded picture), `video` (video), `table` (editable table), `shape` (rectangle or ellipse), `line` (line or arrow), and `image` (placeholder describing a picture to add later). Later versions may add kinds. |
| `data-overpoint-id` | Document-wide unique identifier used to locate the object again in source. |

OverPoint positions editor objects absolutely within their slide, storing `left`, `top`, and `width` as percentages in the `style` attribute. Shapes, lines, and `image` placeholders also store `height` as a percentage.

- **Slide body and objects** — Write the body of a slide as ordinary HTML (headings, paragraphs, lists, tables) laid out by the deck’s CSS. This text, including its `<br>` line breaks, can be retyped in place in OverPoint with a double-click. Where an element mixes text with other elements, such as `<strong>` or `<img>`, each stretch of text between them is retyped on its own. Use the in-app AI editor or the source for links, buttons, form controls, `<pre>`, and text that a script generates. Only editor objects can be moved, resized, formatted, and deleted by hand. Do not turn the whole body into objects for that reason: an object stays at its fixed position, so the layout no longer adapts when the text changes.
- **Type size** — A new text box or placeholder starts at the slide’s body text size, reusing the deck’s `p` or `li` declaration when it produces the same size (for example `2.25em`, `2.1vw`, or `40px` on a stage scaled as a unit). Otherwise OverPoint uses `em` when slide text scales with the window, and `px` only for fixed-size text.
- **Pictures (`picture`)** — Contains one `<img>` whose `src` is a `data:` URL so the deck remains a single file. Height follows width automatically.
- **Videos (`video`)** — Contains one `<video>` element. The `poster` is a `data:` URL for the first frame. The `src` is a `data:` URL for videos up to 50 MB or a relative path to a larger file in the deck’s folder or a subfolder.
- **Tables (`table`)** — Contains a `<table>` added in OverPoint or pasted onto the slide. Its cells can be retyped in place with a double-click, and its rows and columns can be added or deleted unless it has merged cells.
- **Shapes (`shape`)** — A rectangle or ellipse drawn by the element’s own CSS. `background` is the fill, `border` is the outline, and `border-radius` rounds the corners (`50%` makes an ellipse). One `<span>` inside the element holds its text, which can be retyped in place with a double-click.
- **Lines and arrows (`line`)** — Contains one inline `<svg>` with a `<line>` that runs between opposite corners of the element, with its ends given as percentages. The element’s `color` is the line color, `stroke-width` on the `<line>` is its width, and `<marker>` elements in the same `<svg>` draw the arrowheads. A horizontal line has a `height` of `0%`, and a vertical line has a `width` of `0%`, so the `<svg>` needs `min-width: 1px`, `min-height: 1px`, and `overflow: visible` to be drawn.
- **Headings** — A text box can be a heading element. The title OverPoint adds to a new slide is an `<h2>` (or the heading level used on other slides) and is also a `data-overpoint="text"` object.
- **Extra properties and preservation** — Any kind-specific properties belong in `data-overpoint-…` attributes on that element. Reserve these attributes for editor objects: preserve their IDs and positions when editing, assign new unique IDs when duplicating, and strip `data-overpoint*` attributes when replacing an `image` placeholder with finished content. If an OverPoint version does not recognize an object kind, it displays the element as drawn, disables direct editing on it, and leaves its source untouched.

### Adding and removing slides

- **Adding a slide** — OverPoint inserts the new slide directly after the current one, using the current slide’s tag and the classes shared by every slide in the file (without `is-active`) so the deck’s CSS and script recognize it. It assigns a unique `slide-N` `id` and a title `text` object, then reloads the deck because deck scripts usually count slides at load time. Where the deck’s script finds its slides by consecutive `data-slide` numbers, OverPoint renumbers the slides that follow. If the deck does not count the new element as a slide, or its script finds slides by consecutive numbers in their `id` and the new slide would break that sequence, OverPoint leaves the file unchanged and reports why.
- **Removing a slide** — OverPoint removes the slide element and its preceding line break, refusing to remove the last remaining slide. Numbers in `data-slide` and `id` are handled as when adding a slide. If a deck script or another slide references DOM hooks or SVG `<defs>` inside the removed slide, OverPoint may leave a hidden `data-overpoint-stub` placeholder stripped of slide text and notes so the remaining slides keep working. If the removed slide carried the file’s only `is-active`, OverPoint moves `is-active` to the next slide (or the previous slide at the end of the deck) so exactly one slide still starts active, then reloads the deck.
- **New deck template** — **File → New** creates a minimal OPHTML 1.0 deck containing a cover slide with editable title and subtitle text boxes, a base stylesheet for headings and body text, and the same navigation script and print rules as the starter deck.

## 5. Extensibility and versioning

These rules ensure that OPHTML decks authored today remain valid in future versions and that current versions of OverPoint can present decks written for later versions. They apply to OverPoint, authors, and every tool that edits a deck, including AI editors.

### Reserved names

| Reserved for OPHTML | Used in 1.0 |
| --- | --- |
| `data-overpoint` and every attribute beginning with `data-overpoint-` | `data-overpoint`, `data-overpoint-id`, `data-overpoint-skip`, `data-overpoint-stub`, `data-overpoint-version` |
| Global `window.OverPointDeck` | The [custom slide engine API](#6-custom-slide-engine-api) |
| Globals beginning with `__overpoint` or `__OVERPOINT`, and elements named `overpoint-…` | Runtime objects injected while displaying a deck (never saved to the file) |

The short names introduced in 1.0 stay unchanged: classes `slide`, `is-active`, `notes`, and attributes `data-title`, `data-section`, `data-steps`, `data-step`, `data-at`. **Every name added after 1.0 begins with `data-overpoint-`.** No later version assigns meaning to any other class or attribute, leaving every other name free for your own markup (for custom data, choose your own prefix such as `data-acme-…`).

### Attribute scopes

Every OPHTML attribute lives on the element it describes across three scopes:

| Scope | Element | Defined in 1.0 |
| --- | --- | --- |
| Deck | `<html>` | `data-overpoint-version` |
| Slide | Slide element (or hidden stub) | `id`, `data-title`, `data-section`, `data-steps`, `data-step`, `data-overpoint-skip`, `data-overpoint-stub` |
| Object / element | Element inside a slide | `data-at`, `data-overpoint`, `data-overpoint-id` |

Future versions extend OPHTML by adding attributes in one of these scopes or introducing new [editor object](#editor-objects) kinds. Values are plain-text integers, keywords, or short strings; boolean switches are enabled by attribute presence, like `hidden`.

### Unknown names

- **Reading** — Ignore any unknown `data-overpoint-…` attribute, attribute value, or object kind. Never reject a deck because of an unrecognized extension.
- **Editing** — Preserve unrecognized attributes and objects verbatim. Move attributes with their element when reordering or copying slides; change only `id` and `data-overpoint-id` in copies.
- **Deck script** — Leave `data-overpoint-…` attributes untouched in the DOM. `data-step` is the one attribute a deck script updates.

### Version rules

`data-overpoint-version` records the target OPHTML specification version as `major.minor`:

- **Minor version** — May add names inside the reserved namespace, values, or object kinds while keeping existing rules intact. A 1.0 deck is a valid 1.x deck, and a 1.0 reader presents a 1.x deck while ignoring additions.
- **Major version** — May change the meaning of existing rules. A reader still opens a higher major version using the fallback detection order in [Section 7](#7-compatibility-with-existing-decks).
- **Missing version** — Read using the same fallback detection order.

OverPoint reads `data-overpoint-version` and passes it to the in-app AI editor. It does not currently branch loading behavior by version.

## 6. Custom slide engine API

Decks built on canvas, WebGL, or custom JavaScript frameworks that do not use standard `.slide` sections can expose `window.OverPointDeck`, as demonstrated in [`api.html`](../examples/api.html). Implement only the functions you need; conventional `.slide` decks can omit this object completely.

```js
window.OverPointDeck = {
  count: () => 24,                                // Total number of slides
  state: () => ({ index: 3, step: 1, steps: 7 }), // Fourth slide, step 1 of 7
  goto: (index, step) => { /* Move to this slide and step */ },
  next: () => { /* Advance one step */ },
  prev: () => { /* Move back one step */ },
  title: index => 'Slide title',
  section: index => 'Section label',
  notes: index => 'Speaker notes',
};
```

| Function | Contract |
| --- | --- |
| `count()` | Return the slide count. If omitted, OverPoint checks `state().count`, then falls back to counting slide elements in the HTML. |
| `state()` | Return `{ index, step, steps }` synchronously. Slide `index` is **zero-based**, `step` is the current step, and `steps` is the number of steps after the initial view. Supply all three fields when implementing `state()`. |
| `goto(index, step)` | Jump to the requested slide and step—for example, `goto(1, 2)` selects the second slide at step 2. |
| `next()`, `prev()` | Move forward or backward one step following the rules in Section 2. |
| `title(index)`, `section(index)`, `notes(index)` | Return the slide title, section label, or speaker notes as a string. |

- **Async navigation** — If `goto()`, `next()`, or `prev()` runs asynchronously, return a Promise that resolves once `state()` reports the new position. The Next preview waits for that Promise to settle.
- **Position changes** — OverPoint reads `state()` after every input and once a second. A deck that moves by itself does not have to report anything.
- **Forward compatibility** — OverPoint invokes only functions defined on the object, so future versions can add optional methods without breaking older decks. Ignore unexpected arguments; OverPoint likewise ignores unknown fields in return values.
- **Source editing** — Direct source edits still require corresponding slide elements in the HTML file.

## 7. Compatibility with existing decks

### Detection order

OverPoint also recognizes decks authored for other HTML presentation tools (such as Reveal.js or Swiper). The table below shows its lookup order; when multiple sources define the same field, an earlier match masks later ones.

| Field | How OverPoint reads it |
| --- | --- |
| Slides | Checks `.reveal .slides > section` → `.slide` → `[data-slide]` → `.swiper-slide` → common `section` layouts (`main > section`, etc.). Uses the first matching selector and counts outermost matches only. `.slide` and `[data-slide]` require at least one match; all others require at least two. |
| Current slide | Looks for a single slide carrying an active class (`is-active`, `active`, `present`, `current`, etc.). Otherwise estimates the slide covering the largest visible area in the viewport. |
| Title | `OverPointDeck.title(i)` → nonempty `data-title` → first `h1`, `h2`, or `h3` in document order → `aria-label`. Falls back to the slide number when empty. |
| Section label | `OverPointDeck.section(i)` → `data-sec` → `data-section` |
| Notes | `OverPointDeck.notes(i)` → `data-notes` on the slide (an empty value means no notes) → note elements inside the slide (`.notes`, `.speaker-notes`, `.speakernotes`, `[data-speaker-notes]`, `[role="note"]`). |
| Steps | When `data-step` is absent, counts the `.fragment` elements that carry a class such as `visible`, `is-visible`, `shown`, or `active` as the current step. When `data-steps` is also absent, counts `.fragment` for the total. |
| Format version | Reads `data-overpoint-version` on `<html>`; any value is accepted. |
| Legacy names | Reads `data-webpoint`, `data-webpoint-id`, `data-webpoint-version`, and `WebPointDeck` identically to `data-overpoint` and `OverPointDeck`. |

### When notes cannot be edited

If speaker notes appear in Presenter View but cannot be edited directly, check for these causes:

- The deck defines `OverPointDeck.notes(i)`, which supplies notes programmatically and disables direct editing.
- A slide contains multiple note elements; OverPoint can read them together but cannot choose which element to rewrite.
- The rendered note differs from the note in the file for that slide (for example, when a script rewrites notes at runtime or reorders slides that lack `id` attributes).

To enable direct editing, consolidate notes into a single `<aside class="notes" hidden>` per slide and remove competing `data-notes` attributes or `notes(i)` functions.

### Decks made with WebPoint

OverPoint was named **WebPoint** through version 0.1.1, and format attributes began with `data-webpoint` and `WebPointDeck`. Existing decks need no changes: OverPoint leaves legacy attribute names intact on existing objects and uses `data-overpoint` for newly added ones, so both can coexist in one file. Always use `data-overpoint` and `OverPointDeck` in new decks. When both `OverPointDeck` and `WebPointDeck` exist, `OverPointDeck` takes precedence.

## 8. Checklist and AI prompt

### Preflight checklist

- [ ] Open the file in a web browser: only the first slide is visible and both arrow keys work.
- [ ] Verify that OverPoint’s slide list shows the right slide count, order, titles, and section labels.
- [ ] Confirm that every slide `id` is unique and that `data-steps` is the number of the slide’s last step, so every press of Right Arrow changes something.
- [ ] Select a slide from the list (opens at step 0), step past a slide with reveals into the next slide, then press Left Arrow to confirm it returns to the previous slide’s final step.
- [ ] Verify that the Next preview matches pressing Right Arrow once, and that navigation stops at both ends of the deck.
- [ ] Confirm that speaker notes match the current slide and stay hidden on the audience screen and in the browser.
- [ ] In a copy, edit an existing note and add a note to a slide without one; save and reopen to verify line breaks and paragraphs.
- [ ] Add a text box and resize the window to verify its relative position and scale stay intact.
- [ ] Open the print preview in a web browser and check that every slide has a page of its own.
- [ ] Remove private speaker notes from any `.html` copy intended for external sharing.

### Prompt for external AI tools

Inside OverPoint, press **⌘K** to edit directly with the built-in AI panel. When generating an OPHTML deck with an external AI tool (such as ChatGPT or Claude), attach the [starter deck](../examples/starter.html) or paste its code from [Section 9](#9-complete-starter-deck), describe your topic and audience, and include this prompt:

> Create a single UTF-8 HTML file following OPHTML 1.0 using the structure, navigation script, and print rules in the attached starter deck. Keep `data-overpoint-version="1.0"` on `<html>` and keep CSS and JavaScript inline in the file. Write each slide directly in the source as a `<section class="slide">` with a unique `id`, applying `is-active` only to the current slide. Give each slide a title, put speaker notes in one `<aside class="notes" hidden>` per slide, and hide notes with CSS (`.notes { display: none !important; }`). Record the number of steps after the initial view in `data-steps`, each element’s reveal step in `data-at`, and the zero-based current step in `data-step`. To highlight or swap something at a step, use CSS on the slide’s `data-step`. Move one step at a time with Right Arrow and Left Arrow, stop at both ends, and support `#1`-based URL hash links. Add no `data-overpoint*` attributes beyond those in the starter deck, and ensure the file runs standalone in a web browser.

## 9. Complete starter deck

This is the full source of [`starter.html`](../examples/starter.html), with the style sheet, navigation script, and print rules described above. Save it as `.ophtml` or `.html`, and replace the slides inside `<main>` with your own.

<!-- code: ../examples/starter.html -->

## 10. License

Copyright © 2026 OverPoint. The prose text of this OPHTML specification is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), and the starter deck and HTML, CSS, and JavaScript code snippets in this document are licensed under [MIT No Attribution (MIT-0)](license.md) (excluding OverPoint trademarks and brand assets). Anyone may implement OPHTML-compatible decks, editors, viewers, and AI tools freely without royalties.
