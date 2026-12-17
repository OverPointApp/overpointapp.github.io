# OverPoint HTML slide format

**English** · [한국어](html-format.ko.md) · [User guide](guide.md)

**Draft 1.0** · [Starter deck](../examples/starter.html) · [Interactive example](../examples/demo.html) · [JavaScript API example](../examples/api.html)

An OverPoint deck is an HTML document that runs in a browser. The document controls layout, navigation and reveals. OverPoint reads its structure to build the slide list, display speaker notes, preview the next step and save edits to the source file.

To start a deck, copy [`starter.html`](../examples/starter.html). It contains a cover, a slide with two reveals and a closing slide. Copy or rearrange whole `<section>` elements inside `<main>`. The script updates the page numbers and slide count. Try the arrow keys in a browser, then open the same file in OverPoint.

**Required** rules define a new, editable deck. **Recommended** practices improve navigation and editing. **Optional** fields add information where it helps. OverPoint also opens [existing decks](#6-compatibility-with-existing-decks) and does not enforce this draft when loading a file.

The format is built to grow. [Section 5](#5-growing-the-format) says where a new feature goes and what a reader does with one it does not know, so a deck written today stays valid under later versions.

## 1. Document and slides

| Status | Element | Rule |
| --- | --- | --- |
| Required | File | Save the document as UTF-8 HTML. OverPoint defaults to `.ophtml` for new decks and also opens `.html` and `.htm`. Include `<meta charset="utf-8">` and a descriptive `<title>` in `<head>`. |
| Required | Slides | Write one `<section class="slide">…</section>` per slide in the source, in presentation order. Include at least one slide. Keep slides separate, with no nesting. |
| Required | Current slide | Exactly one slide must have `is-active` after initialization and after each move. Use CSS to ensure only that slide is visible and interactive. |
| Required | Slide title | Give each slide a heading (`h1`, `h2` or `h3`) or set `data-title`. Use `data-title` when the slide list needs a shorter title. |
| Required | Navigation | Handle Right Arrow and Left Arrow in the deck. Update the current slide and step on every move. The same keys must work in a browser. |
| Recommended | Slide identity | Give each slide an `id` that is unique in the document and starts with a letter. Keep it when the slide moves or its title changes. A link such as `<a href="#time-plan">`, and anything stored about the slide later, then points at the slide itself and not at its position. OverPoint also finds a slide in the file by its `id` when it saves an edit, so the edit reaches the right slide even where a script shows the slides in another order. |
| Recommended | Structure | Make each slide a direct child of the same `<main>` element. Keep CSS and JavaScript in the same file. |
| Optional | Section label | Set `data-section="Agenda"` on each slide that should show this label beside its title in the slide list. |
| Recommended | Format version | `<html lang="en" data-overpoint-version="1.0">` names the version of this format the deck was written for. See [Versions](#versions). |

The following slide shows “How should we use 20 minutes?” on screen. Its entry in the slide list reads “Time plan” with the section label “Agenda”. See the [starter deck](../examples/starter.html) for the CSS and navigation script.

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

Use `h1` for the cover and `h2` for content slides if that fits your design. Covers and closing slides count like any other slide. Add classes such as `cover` for styling.

## 2. Speaker notes

Notes belong to a slide and stay the same throughout its steps.

- **Required** — Put notes in a single `<aside class="notes">` inside the slide. Omit the element when there are no notes. OverPoint can create it when you first type a note.
- **Required** — Hide notes in the browser and in the audience view. Include the CSS below so the rule also covers notes added later by the editor.
- **Recommended** — Add `hidden` when writing a note by hand. Use plain text for a single line, `<br>` for a line break and `<p>` for a paragraph. Line breaks in the HTML source alone can collapse into spaces. OverPoint keeps a note marked `hidden` out of sight in all its views, also where the deck's style sheet would show it (a rule such as `aside { display: block !important }` beats the attribute in a browser).

```css
.notes { display: none !important; }
```

The presenter sees the notes from the example as three lines in two paragraphs.

```text
Ask the team how they would divide the time.
Wait for an answer before revealing the first step.

At the second step, ask someone to own the decision.
```

**Saving edits.** OverPoint rebuilds the body of an edited note from plain text. A single line becomes escaped text. For multiple lines, OverPoint uses `<p>` and `<br>`. It can display bullets from a list, but editing the text can discard the original list structure, links and emphasis.

**Sharing a deck.** Hidden notes remain in the HTML source. Before sending the file to an audience or publishing it on the web, make a copy and remove any private notes from that copy.

## 3. Steps and navigation

A step reveals more content on the same slide. **Step 0 is the initial view.** A slide with `data-steps="2"` has three states — the initial view, the first reveal and the second reveal.

| Attribute | Meaning | Set by |
| --- | --- | --- |
| `data-steps` | Number of additional reveals, `N`. Use `0` or omit the attribute on slides without reveals. | Author |
| `data-step` | Current step, an integer from `0` through `N`. Set it on the slide whenever the step changes. | Deck script |
| `data-at` | Step at which an element first appears. The element is shown while the current step is at least this number. Several elements can share a step. | Author |

OverPoint reads `data-step` and `data-steps`. The deck's script does the showing and hiding. The starter script sets `hidden` on each element whose `data-at` exceeds the current step.

**Recommended** — Use `data-at` for every reveal and keep `data-steps` equal to the highest `data-at` on the slide. The file then states which element belongs to which step, so an editor can add or move a reveal without reading the script. A deck with reveal logic of its own can leave `data-at` out.

### Moving through a deck

1. **Right Arrow** advances one step. At the last step, it opens the next slide at step 0.
2. **Left Arrow** goes back one step. At step 0, it opens the previous slide at its last step.
3. Stop at both ends of the deck. Wrapping to the first slide prevents OverPoint from detecting the end.
4. Update the visible content, `is-active` and `data-step` together. Publish the new position as soon as a move begins, even if a visual transition is still playing.
5. **Recommended** — Use one-based slide numbers in the URL, starting at `#1`. Read the hash on load and on `hashchange`, open that slide at step 0 and keep the hash in sync as the slide changes. This lets OverPoint jump directly to a distant slide. A deck can also open a slide by its `id`, as in `#time-plan`, so that links between slides work. It then writes that slide's number to the URL as usual.

The **Next** preview shows the result of pressing Right Arrow once. Try all five positions in the [starter deck](../examples/starter.html).

| Position | Current view | Next preview |
| --- | --- | --- |
| Slide 1 | Cover | Slide 2 with its question and introduction |
| Slide 2 · 0/2 | Question and introduction | First 5 min revealed |
| Slide 2 · 1/2 | First 5 min revealed | Next 15 min revealed |
| Slide 2 · 2/2 | Both time blocks | Slide 3, the closing slide |
| Slide 3 | Closing slide | End of deck message |

Handle navigation on `keydown`. OverPoint can replay arrow keys as synthetic events, so allow those keys even when `event.isTrusted` is false. Leave form controls, text composition and Command shortcuts alone. Consider mapping Space and Page Down to the next step and Page Up to the previous step.

## 4. Layout and source editing

OverPoint loads the same document in three web views for the presenter, the audience and the next preview. Keep the number and order of slides identical in all three.

- **Layout** — The starter deck fits a 16∶9 stage inside the window and leaves margins where needed. Other aspect ratios work too. Each slide should fill the stage. Give it `position: relative` or `position: absolute` so text boxes and picture placeholders stay anchored to that slide.
- **Sizes** — What is on a slide should keep its proportion to the slide in a window of any size. The starter deck gives the stage a `font-size` in window units (`min(1vw, 1.77778vh)` for 16∶9) and sizes everything on it in `em`. A stage of a fixed size in `px` that the deck scales as a whole does the same.
- **Source** — Write each slide’s opening and closing tags in the file. Adding, removing or reordering slides at runtime can prevent the editor from matching a slide to its source. Update charts and other dynamic content inside the slide instead.
- **Editing** — Open a writable local UTF-8 file to save changes. OverPoint opens web URLs for presentation only. The in-app AI editor works on a copy of the HTML file alone. Include any CSS or JavaScript it will need to edit in that file.
- **Synchronization** — Avoid changing slide order or content based on the current time or unseeded randomness. For interactions that should appear on both screens, handle pointer events in JavaScript. CSS `:hover` alone does not reproduce the effect in the other view.

### Editor objects

An editor object is an element inside a slide that OverPoint placed there and can find again. It carries two attributes.

| Attribute | Meaning |
| --- | --- |
| `data-overpoint` | The kind of object. Version 1.0 defines `text` for a text box, `picture` for an embedded picture, and `image` for a placeholder describing a picture to add later. Later versions can add kinds. |
| `data-overpoint-id` | A document-wide unique identifier used to find the object again |

The editor positions objects absolutely within their slide. The `style` attribute stores `left`, `top`, and `width` as percentages. A placeholder also stores `height` as a percentage.

- **Type size.** A new text box or placeholder starts at the slide’s body text size. OverPoint reuses the deck’s `p` or `li` declaration when it gives the same size (for example `2.25em`, `2.1vw`, or `40px` on a stage that scales as a unit). Otherwise it uses `em` if the slide’s font size follows the window, and `px` only for text that stays the same size.
- **Pictures.** A `picture` contains one `<img>` whose `src` is a `data:` URL. This keeps the deck in one file. Its height follows its width.
- **Headings.** A text box may be a heading. OverPoint creates the title of a new slide as an `<h2>` or the heading level used to open the other slides. The title is also a `text` object.

The element’s content determines what appears on the slide. Store any extra properties specific to an object kind in `data-overpoint-…` attributes on that object.

Reserve these attributes for editor objects. Preserve their identifiers and positions when editing existing content. Assign new identifiers to copies so that each ID remains unique. When replacing a placeholder with a finished `<img>` or other ordinary content, remove the editor attributes from the replacement.

A version of OverPoint that does not know an object's kind shows the object as the deck draws it. It does not offer to edit the object and keeps it in the file unchanged.

### Slides added and removed by OverPoint

OverPoint adds a slide directly after the current one. The new element has the tag of the current slide and the classes that every slide in the file shares, so that the deck's script and style sheet take it for a slide. It never copies `is-active`. It gets an `id` of the form `slide-N` that is unique in the document, and a title as described above. OverPoint then reloads the deck, because a deck's script has usually counted its slides by then. If the deck does not count the new element as a slide, OverPoint leaves the file unchanged and says so.

OverPoint removes a slide by taking its element, and the line break before it, out of the source. OverPoint will not remove the only remaining slide. Where the removed slide carried the file's only `is-active`, the class goes to the slide after it (or, at the end of the deck, the one before), so that exactly one slide still starts as `is-active`. The deck is reloaded afterwards for the same reason as above.

Choose **File → New** to create a deck in version 1.0 of this format. It contains a cover slide with editable title and subtitle text boxes, a style sheet that sizes the headings and paragraphs of later slides, and the navigation script described in section 3.

## 5. Growing the format

Later versions add features. These rules keep a deck written today valid under them, and let today's OverPoint present a deck written for a later version. They apply to OverPoint, to authors and to every tool that edits a deck, AI editors included.

### Reserved names

| Reserved for the format | In use in 1.0 |
| --- | --- |
| The attribute `data-overpoint` and every attribute that begins with `data-overpoint-` | `data-overpoint`, `data-overpoint-id`, `data-overpoint-version` |
| The global `window.OverPointDeck` | The [script interface](#integrating-a-custom-slide-engine) a deck can provide |
| Globals that begin with `__overpoint` or `__OVERPOINT`, and elements named `overpoint-…` | What the app adds to the page while it shows a deck. None of it is saved in the file. |

The names from 1.0 keep their short spelling. They are the classes `slide`, `is-active` and `notes`, and the attributes `data-title`, `data-section`, `data-steps`, `data-step` and `data-at`. **Every name added after 1.0 begins with `data-overpoint-`.** No later version gives a meaning to any other class or attribute, so every other name is yours to use. For data of your own, pick a prefix of your own, such as `data-acme-…`.

### Scopes

An OverPoint attribute sits on the element it describes. There are three places.

| Scope | Element | Defined in 1.0 |
| --- | --- | --- |
| Deck | `<html>` | `data-overpoint-version` |
| Slide | The slide element | `id`, `data-title`, `data-section`, `data-steps`, `data-step` |
| Object | An element inside a slide | `data-at`, `data-overpoint`, `data-overpoint-id` |

A later version adds a feature as a new attribute in one of these scopes, or as a new [object kind](#editor-objects). A setting for the whole talk becomes a deck attribute, a fact about one slide a slide attribute, and something placed on a slide an object.

Each value is a whole number, a keyword or a short string written as plain text. A switch is on when its attribute is present, like `hidden`.

### Unknown names

- **Reading** — Ignore an `data-overpoint-…` attribute, an attribute value or an object kind you do not know. Never reject a deck because of one.
- **Editing** — Keep what you do not know exactly as it is. Attributes stay with their element when a slide moves or is copied. Only `id` and `data-overpoint-id` change in a copy.
- **Deck script** — Leave `data-overpoint-…` attributes as they are in the file. `data-step` is the one attribute a script updates.

### Versions

`data-overpoint-version` holds `major.minor`, the version of this document the deck was written for.

- A **minor** version can add names inside the reserved space, values and object kinds while keeping existing rules intact. A 1.0 deck is a valid 1.x deck. A 1.0 reader presents a 1.x deck and ignores the additions.
- A **major** version can change what an existing rule means. A reader opens a deck with a higher major version all the same, using the lookup in [section 6](#6-compatibility-with-existing-decks).
- A deck **without the attribute** is read by the same lookup.

OverPoint reads the version and passes it to the AI editor. It does not yet load a deck differently by version.

## 6. Compatibility with existing decks

OverPoint can also recognize several other conventions. The following table lists its lookup order. When two sources describe the same field, the earlier one can mask the later one.

| Field | How OverPoint reads it |
| --- | --- |
| Slides | Tries `.reveal .slides > section`, `.slide`, `[data-slide]`, `.swiper-slide`, then common `section` layouts. It takes the first selector with enough matches and counts only the outermost matches. One match is enough for `.slide` or `[data-slide]`. Other selectors require at least two. |
| Current slide | Looks for a unique marker such as `is-active`, `active`, `present` or `current`. If no marker identifies a single slide, it estimates which slide covers the largest visible area. |
| Title | `OverPointDeck.title(i)` → nonempty `data-title` → first `h1`, `h2` or `h3` in document order → `aria-label`. The slide list falls back to the slide number for an empty title. |
| Section label | `data-sec` → `data-section` |
| Notes | `OverPointDeck.notes(i)` → nonempty `data-notes` on the slide → note elements inside the slide. Recognized selectors include `.notes`, `.speaker-notes`, `.speakernotes`, `[data-speaker-notes]` and `[role="note"]`. |
| Steps | When `data-step` is absent, OverPoint counts `.fragment.visible` to estimate the current step. If `data-steps` is also absent, it counts `.fragment` for the total. |
| Format version | `data-overpoint-version` on `<html>`. Any value is accepted. |
| Earlier names | `data-webpoint`, `data-webpoint-id`, `data-webpoint-version` and `WebPointDeck` are read like the names that begin with `data-overpoint` and `OverPointDeck`. |

**If notes appear but cannot be edited**, check whether the deck defines `OverPointDeck.notes(i)`. That function supplies notes for display and disables direct note editing. OverPoint can also read several separate note elements together but cannot choose where to save an edit. To enable direct editing, consolidate the text into one `<aside class="notes" hidden>` per slide and remove competing `data-notes` attributes and the `notes(i)` function. OverPoint also declines to save a note when the note on screen differs from the one in the file at that slide. This can happen when a script rewrites the notes or reorders slides that have no `id` to tell them apart.

### Decks made with WebPoint

OverPoint was called WebPoint up to version 0.1.1, and the names in this format began with `data-webpoint` and `WebPointDeck`. Decks that use them need no change. The editor leaves the names of an existing object as they are and gives new objects the new names, so both can appear in one file. Use the new names in anything you write. If a deck defines both `OverPointDeck` and `WebPointDeck`, the first one is used.

### Integrating a custom slide engine

A deck with a different structure can expose `window.OverPointDeck` as in [`api.html`](../examples/api.html). Implement only the functions you need. A conventional `.slide` deck can omit this object entirely.

OverPoint calls a function only when the deck defines it, so a later version can add optional functions without breaking a deck. Ignore arguments you do not expect. OverPoint ignores fields it does not know in what a function returns.

| Function | Contract |
| --- | --- |
| `count()` | Return the slide count. If omitted, OverPoint uses `state().count` when available, then the number of slides found in the HTML. |
| `state()` | Return `{ index, step, steps }` synchronously. The slide `index` is **zero-based**. `step` is the current step and `steps` is the number of additional reveals on that slide. |
| `goto(index, step)` | Go to the requested slide and step. For example, `goto(1, 2)` selects the second slide at step 2. |
| `next()`, `prev()` | Move forward or backward by one step using the navigation rules above. |
| `title(index)`, `notes(index)` | Return the slide title or speaker notes as a string. |

For asynchronous navigation, return a Promise that resolves when `state()` reports the new position. If you implement `state()`, supply all three position fields because OverPoint uses them together. The editor still needs slide elements in the source file to save changes.

## 7. Preflight checklist

- [ ] Open the file in a browser. Only the first slide appears. Both arrow keys work.
- [ ] Check that OverPoint lists the correct slide count, order, titles and section labels.
- [ ] Check that every slide `id` is unique and that `data-steps` equals the highest `data-at` on each slide.
- [ ] Select a slide from the list. It opens at step 0. Advance past a slide with reveals, then press Left Arrow to return to its final step.
- [ ] Compare each Next preview with the result of pressing Right Arrow. The deck stops at the end.
- [ ] Check that speaker notes match the current slide and stay hidden on the audience screen and in the browser.
- [ ] In a copy, edit an existing note and add a note to a slide without one. Reopen the file and check line breaks and paragraphs.
- [ ] Add a text box and resize the window. The box stays in the same position relative to the slide.
- [ ] Remove private notes from the copy you plan to share.

## Prompt for generating a deck

Attach the [starter deck](../examples/starter.html) and include your topic and audience with this prompt.

> Create a single UTF-8 HTML file using the structure and navigation script in the attached starter deck. Keep `data-overpoint-version` on `<html>`. Write each slide directly in the source as a `<section class="slide">` with a unique `id`. Apply `is-active` only to the current slide. Give each slide a title. Put any speaker notes in one `<aside class="notes" hidden>` inside that slide and hide notes with CSS as well. Use `data-steps` for the number of additional reveals, `data-at` on each element for the step at which it appears and `data-step` for the current step, starting at 0. Move one step at a time with Right Arrow and Left Arrow. Support direct links starting at `#1`. Add no attribute that begins with `data-overpoint` beyond those in the starter deck. The file must run in a browser on its own.
