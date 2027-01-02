# OverPoint user guide

**English** · [한국어](guide.ko.md) · [日本語](guide.ja.md) · [简体中文](guide.zh-Hans.md) · [Français](guide.fr.md) · [Deutsch](guide.de.md) · [OPHTML format](ophtml.md) · [Issues and suggestions](https://overpoint.app/support/)

Learn how to create presentations with AI, refine slides by hand, and present with Presenter View on your Mac.

![Presenter View with the live slide on the left, the next reveal and notes on the right, and the timer below](presenter-en.png)

## 1. Install and update

OverPoint requires an **Apple silicon Mac** (M1 or later) running **macOS 13 Ventura or later**.

### Install from DMG

1. Download the DMG installer from [overpoint.app](https://overpoint.app/). SHA-256 checksums for verification are listed in the [release notes](../releases).
2. Open the DMG and drag **OverPoint** into the **Applications** folder.
3. Eject the disk image and open **OverPoint** from **Applications**. Official builds are signed with Developer ID and notarized by Apple.

If macOS warns that the app is damaged, do not open it—follow [Apple’s guidance on opening apps safely](https://support.apple.com/en-us/102445).

### Updating OverPoint

Automatic updates are enabled by default. OverPoint periodically checks for new versions in the background and installs downloaded updates when you quit the app (checks and updates wait if a presentation is in progress).

- **Check manually** — Choose **OverPoint → Check for Updates…** from the menu bar.
- **Change schedule** — Open **OverPoint → Settings…** (⌘,) to check hourly, every 6 hours, daily, or weekly, or to toggle **Automatically update OverPoint**.
- Keep `OverPoint.app` in `/Applications` or `~/Applications` with write permission so automatic installation on quit works smoothly.

## 2. Open, save, and share files

### `.ophtml` and `.html` files

OverPoint’s default file format is **`.ophtml`**, which contains standard UTF-8 HTML.

- **Create and open** — Launching OverPoint opens a blank title slide ready to edit. Press **⌘O** or drop a file onto the window to open `.ophtml`, `.html`, or `.htm` decks, or double-click any `.ophtml` file in Finder.
- **Import PowerPoint or PDF** — Choose **File → Import…** (**⇧⌘I**) to turn an existing file into a new OverPoint presentation with AI. PowerPoint files (`.pptx` and `.ppt`) convert slide by slide while keeping their layout, text, tables, pictures, and speaker notes; PDF files open in chat first so you can say what kind of slides you want made.
- **Open a URL** — Press **⇧⌘O** to load an online deck from a web address (presentation only).
- **Share for browsers** — To share a copy anyone can open directly in a web browser, choose **File → Export as HTML without Notes…**, which makes an `.html` copy with the speaker notes taken out and leaves the open deck as it is. To send the notes along too, choose **Save As…** (⇧⌘S) and end the filename with `.html`.
- **Export as PDF** — **File → Export as PDF…** gives each slide a page of its own, as it looks at its last step. Speaker notes are left out, the text in the PDF can be searched and copied, and web and email links on the slide remain clickable.

### Save, undo, and backups

- **Save (⌘S)** — Writes your changes to disk. Unsaved changes show **Edited** in the window title, and OverPoint prompts before closing or quitting.
- **Undo (⌘Z) and Redo (⇧⌘Z)** — Step backward and forward across both manual edits and AI changes. History persists across saves until you close the deck.
- **Automatic backups and external edits** — Before the first save of an existing file, OverPoint backs up the original to `~/Library/Application Support/OverPoint/Backups/` (keeping the 30 most recent copies). Externally modified files reload automatically when you have no unsaved changes; otherwise OverPoint asks before overwriting.
- **Recover unsaved changes** — If OverPoint quits unexpectedly, check the time shown at the next launch and choose whether to recover your work. The last few seconds of changes and text you were still typing in a box may be missing.
- **Revert to a backup** — Choose **File → Revert to Backup** and select a copy. The original file stays unchanged until you save. Press `⌘Z` to undo the restoration.
- **Close vs. quit** — **⌘W** (or the red close button) closes only the current document window. Press **⌘Q** to quit OverPoint.

## 3. Edit slides

New decks and local files open in the three-pane editor: choose slides in the list on the left, edit the live slide and speaker notes in the center, and chat with AI on the right.

![The editor with a title slide, a slide list, editable notes, and the agent chat](editor-en.png)

The top ribbon organizes tools into four groups:

| Group | Controls |
| --- | --- |
| File | Open (⌘O), Save (⌘S) |
| Edit | Undo (⌘Z), Redo (⇧⌘Z), Delete (removes the selected object, or the current slide when nothing is selected) |
| Insert | New Slide (⇧⌘N), Text (⌥⌘T), Picture (⌥⌘I), Video, Placeholder (⌥⌘P), Table, Shapes |
| Slide Show | Choose display layout (Presenter View · Slide View), Present (⌘↩) |

### Slides, text, pictures, and notes

- **Arrange, add, copy, and delete slides** — Drag slides in the **Slides** list on the left to reorder them, or `⇧`-click and `⌘`-click to select multiple slides and move or delete them together. Right-click in the list to insert a **New Slide** (`⇧⌘N`) or a **Blank Slide**, **Cut**, **Copy**, **Paste** (within the deck or into another), **Duplicate** (`⇧⌘D`), or **Delete Slide** (at least one slide must remain). On the slide itself, clicking the trash button with no object selected also deletes the current slide.
- **Skip slides (⇧⌘H)** — Choose **Edit → Skip Slide**, or right-click in the **Slides** list and choose **Skip**, to leave the selected slides out of the talk without deleting them. The list marks them **Skipped**, and the arrow keys and the **Next** preview pass over them during a talk. A skipped slide still appears if you pick it from the slide list or start the talk on it. Choose **Skip Slide** again to bring the slides back. Skipped slides stay in exported PDF and HTML files.
- **Paste from other apps (⌘V)** — Paste cells from Excel, Numbers, or Google Sheets to add an editable table (double-click any cell to edit), paste shapes, charts, vector graphics, screenshots, copied Finder images, or a PDF page copied in Preview as pictures, with transparency preserved, or paste text and lists as a text box. You can also **Cut** (`⌘X`), **Copy** (`⌘C`), and **Paste** (`⌘V`) objects placed on the slide.
- **Text (⌥⌘T)** — Click or drag on the slide to place a text box, type, and press `Esc` or click outside when done. Text scales proportionally with the slide when the window resizes.
- **Picture (⌥⌘I)** — Embeds an image directly inside the file so your deck stays portable as a single file. Large photos are optimized automatically.
- **Video** — Choose **Edit → Add Video…** or drag an MP4, M4V, or MOV file from Finder onto the slide. Double-click to play it while editing. Videos up to 50 MB are embedded in the deck. For larger videos, send the linked files with the deck, keeping the same folder layout, including any `media` folder. PDFs show the first frame.
- **Placeholder (⌥⌘P)** — Drag out a dashed box and describe a figure or illustration you plan to add. Fill it yourself later or ask AI to replace it.
- **Table** — Click **Table** in the ribbon to put an empty table on the slide, then double-click a cell to fill it in (`Tab` moves to the next cell). To add or delete rows and columns, click a cell and choose a command from **Format → Table**. Ask the AI to change the rows and columns of a table with merged cells.
- **Shapes, lines, and arrows** — Click **Shapes** in the ribbon, choose what to draw, and drag on the slide, or click for a standard size. Hold `⇧` while dragging to draw a square, a circle, or a line in 45° steps. Double-click a shape to write in it, and click a line and drag either end to move that end. Change the fill, line color, line width, and arrowheads in the format bar or the **Format** menu.
- **Format (format bar and Format menu)** — Select an object to show the format bar above the slide. Change the text size (`⌘>`, `⌘<`), bold (`⌘B`), color, and alignment of the whole text box or table, bring the object to the front or send it to the back, or duplicate it (`⌘D`). The **Format** menu has the same commands.
- **Move, resize, and edit** — Drag objects to reposition them (they snap into line with the slide and with other objects; hold `⌘` to move freely), drag the lower-right handle to resize, double-click to edit text, and press `⌫` (Delete) or click the trash button to remove. Text that belongs to the slide’s own layout, such as a body the AI has written, is not an object, but it can still be edited in place: double-click it, type, and press `Return` or `Esc` or click outside when done. Press `⇧Return` to start a new line. Where bold words, links, or pictures stand in the text, double-click right on the letters you want to change: only the part between them is edited. To change links, buttons, code blocks, text that a script writes, or the layout and pictures of the body, ask the AI or edit the HTML source.
- **Work with several objects** — `⇧`-click objects, drag a frame that completely surrounds them from an empty spot on the slide, or click an empty spot on the slide and press `⌘A` to select them all. You can then move, format, copy, duplicate, or delete them together. Choose **Format → Align Objects** to line up their edges or space them evenly. Resize objects one at a time.
- **Find and replace (⌘F)** — Choose **Edit → Find and Replace…** to search the text on every slide and in the speaker notes. Press `Return` in the search box to go to the next match, then click **Replace** for that match or **Replace All** for every match. One `⌘Z` undoes **Replace All**. Text in links, buttons, code blocks, and drawings, and text that a script writes, is not searched.
- **Speaker notes (⌥⌘N)** — Type in the notes pane below the slide. Notes appear only in Presenter View and remain hidden from the audience screen and web browsers.

If OverPoint cannot match a dynamically generated slide to its HTML source, it leaves the file untouched and explains why—use the AI chat pane to modify those decks instead.

## 4. Create and edit with AI

You can create, edit, and present slides without connecting an AI service, or connect an AI coding agent to draft full talks from notes and refine layouts, diagrams, and animations through conversation.

### Set up Claude Code, Codex, or Antigravity

1. Press **⌘K** to focus the chat pane and choose [Claude Code](https://claude.com/claude-code), Codex, or [Antigravity CLI](https://antigravity.google). An account with the chosen service is required and its usage limits apply.
2. If the CLI is not installed yet, click **Install** and confirm to run the official installer (no Node.js or administrator password needed).
3. Click **Sign In** and finish authenticating in your browser (if given a code, paste it into the chat box and press `Return`). Once signed in, pick your preferred **model** and **reasoning effort**.

If you install or sign in from Terminal or a desktop app outside OverPoint, click the refresh (`↻`) button in the chat pane.

### Send requests and attach files

- **Context-aware prompts** — OverPoint automatically includes the current slide number, title, and step, so you can ask “Shorten this slide’s title to one line” or “Reveal this diagram one click at a time.” Select one or more objects first to target them directly (“Make this image twice as wide”).
- **Reference attachments** — Click the paperclip, drag files into chat, or paste images and screenshots into the input box. Attach **up to 6 files per request, up to 200 MB each**.
- **Switch AI tools or start over** — If you switch to another AI tool, it picks up your recent conversation about the open deck. To start without the earlier conversation, click the **New Conversation** button (a speech bubble with a plus sign) at the top of the chat. This clears the chat but keeps your deck and any unsent text.

| File type | What the AI receives |
| --- | --- |
| PDF | Per-page text and rendered page images (up to 80 pages) |
| PowerPoint (`.pptx`, `.ppt`) | Slide text, layout positions, tables, speaker notes, and embedded images |
| Word · RTF · ODT | Extracted document text |
| Images and text files | Original contents (HEIC, TIFF, and BMP convert to PNG automatically) |

Export Keynote, Pages, and Numbers files to PDF or `.pptx` before attaching.

> **Privacy check before sending:** Sending a request uploads a copy of the current presentation (including unsaved edits) and attached files to the selected AI provider. Attach any external CSS the agent needs and any pictures it has to see, including those already on a slide, and check for sensitive data before sending. If you switch AI tools and send a request, the newly selected provider also receives your recent conversation about the deck and the files you attached to it.

### Live preview and applying changes

- **Live preview** — As the AI writes or edits slides, updated slides appear live in the editor and slide list. Previewing does not alter your open document yet: saving or starting a talk mid-request uses your pre-request version.
- **Apply or undo** — When the request completes, OverPoint applies the update in one step—press **⌘Z** anytime to undo it. If you stop a long request early, click **Apply This Much** to keep the slides completed so far.

## 5. Present a deck

1. Connect an external display or projector if using one, and pick **Presenter View** or **Slide View** in the ribbon.
2. Click **Present** or press **⌘↩**. The timer starts and OverPoint prevents display sleep and screen savers automatically.
3. Advance with the arrow keys, `Space`, or a wireless clicker. The **Next** preview shows what pressing Right Arrow (`→`) once will reveal next, including intermediate steps on the current slide.
4. Any chart hover, slider drag, or button click on your live slide mirrors to the audience screen in real time, while video and audio play exclusively from the audience display.
5. Press **⌘↩** again—or press **Esc** when the pointer and pen are off—to end the presentation and return to the editor.

### Display layouts

Switch layouts anytime from the ribbon, the **Presentation** menu, or the bottom bar during a talk:

| Layout | Your display | External display |
| --- | --- | --- |
| Presenter View | Current slide, Next preview, speaker notes, and timer | Full-screen slides |
| Slide View | Full-screen slides | Full-screen slides |

- **Single display & video calls** — On a single screen, choose **Slide View** when sharing your screen on a video call so participants see only the slides.
- **Blank screen and display swap** — Press **⌘B** to blank the audience screen temporarily, and press **⌥⌘S** to swap presenter and audience displays. Presenter View temporarily disables macOS display mirroring during the talk and restores it afterward.
- **4K display tip** — On a 4K external monitor or projector, using macOS’s “Looks like 1920 × 1080” (HiDPI) display scaling keeps dual-view rendering smooth.

### Laser pointer and ink

![Presenter View with the drawing tools open, a red underline, and a yellow highlight](ink-en.png)

Highlight details live on both your screen and the audience display without modifying the presentation file:

- **Laser pointer (⌘L)** — Turns the cursor into a red laser dot with a brief motion trail while still allowing normal clicks on interactive slide controls.
- **Pen and highlighter (⌘P)** — Draw with a **pen**, **highlighter**, or **eraser** (stroke-level) across eight colors, or click the trash button to clear the current slide’s ink. Drawings stay on each slide as you move around the deck and clear automatically when the talk ends.
- While drawing mode is active, mouse drags draw ink rather than clicking slide elements; use the keyboard to advance slides, and press **⌘P** or **Esc** to put the pen away.

### Timer and appearance settings

![The editor in dark mode with the slide list, notes, and agent chat visible](editor-dark-en.png)

- **Target talk length** — Set a duration under **Presentation → Talk Length** (remembered per deck). The timer turns yellow with 3 minutes left and red if you run over.
- **Appearance (⌘,)** — In **OverPoint → Settings…**, choose **Match System**, **Light**, or **Dark**, and adjust chat font size (11–20 pt). **Dark presenter view during a talk** (on by default) dims surrounding presenter chrome in dark rooms without altering your slides’ own colors.
- **Language** — Automatically follows your macOS language across English, Korean, Japanese, Simplified Chinese, French, and German.

## 6. Shortcuts and example decks

### Keyboard shortcuts

When the slide has focus, ordinary keys (arrows, `Space`, etc.) go to the slide deck, while OverPoint uses `⌘` shortcuts and `Esc` during a talk.

#### Presentation controls

| Shortcut | Action |
| --- | --- |
| ⌘↩ | Start or end the presentation |
| Esc | Put away the laser pointer or pen (or end the talk when neither is active) |
| ⌘L | Toggle the laser pointer |
| ⌘P | Toggle pen and highlighter drawing |
| ⌘B | Blank or unblank the audience screen |
| ⌘G | Jump to any slide from the slide list |
| ⌘T / ⇧⌘T | Start or pause the timer / reset it |
| ⌘+ / ⌘− | Increase / decrease speaker notes text size |
| ⌥⌘S | Swap presenter and audience displays |

#### Files and editing

| Shortcut | Action |
| --- | --- |
| ⌘N / ⌘O / ⇧⌘O | New deck / open file / open web URL |
| ⇧⌘I | Import a PowerPoint (`.ppt`, `.pptx`) or PDF file |
| ⌘S / ⇧⌘S | Save / Save As… |
| ⌘Z / ⇧⌘Z | Undo / Redo (covers both manual and AI edits) |
| ⌘X / ⌘C / ⌘V | Cut / Copy / Paste objects, slides, tables, graphics, or text |
| ⌘A | Select every object on the slide |
| ⌘F | Find and replace text on slides and in speaker notes |
| ⇧⌘N / ⇧⌘D / ⇧⌘H | Insert a new slide / duplicate the selected slide / skip the selected slides |
| ⌥⌘T / ⌥⌘I / ⌥⌘P | Insert text box / picture / picture placeholder |
| ⌘> / ⌘< / ⌘B | Bigger text / smaller text / bold for the selected object |
| ⌘{ / ⌘\| / ⌘} | Align text left / center / right |
| ⇧⌘F / ⇧⌘B / ⌘D | Bring the selected object to the front / send it to the back / duplicate it |
| ⌥⌘N / ⌘K | Focus speaker notes / AI chat pane |
| ⌘R | Reload the deck at the current slide |
| ⌘, | Open Settings |
| ⌘W / ⌘Q | Close document window / quit OverPoint |

### Example decks and OPHTML authoring

Every example below is a single self-contained HTML file you can try in your browser or download and open in OverPoint:

| Example | English | 한국어 |
| --- | --- | --- |
| Starter deck with speaker notes and two step reveals | [starter.html](../examples/starter.html) | [starter.ko.html](../examples/starter.ko.html) |
| Interactive chart, slider, and button | [demo.html](../examples/demo.html) | [demo.ko.html](../examples/demo.ko.html) |
| Custom slide engine using `window.OverPointDeck` | [api.html](../examples/api.html) | [api.ko.html](../examples/api.ko.html) |
| 12-slide OverPoint tour with real-time 3D and live simulation | [Sample.en.html](../examples/Sample.en.html) | [Sample.html](../examples/Sample.html) |

The tour deck is also available in [日本語](../examples/Sample.ja.html) · [简体中文](../examples/Sample.zh-Hans.html) · [Français](../examples/Sample.fr.html) · [Deutsch](../examples/Sample.de.html).

To author HTML/CSS/JavaScript slides directly, integrate a custom slide engine (`window.OverPointDeck`), or generate `.ophtml` files with external AI tools, see the **[OPHTML format](ophtml.md)** specification.
