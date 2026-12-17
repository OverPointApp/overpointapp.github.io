# OverPoint user guide

**English** · [한국어](guide.ko.md)

Create, edit, and present HTML slides on a Mac. Your audience sees the slides full screen. You see the live slide, the next step, your speaker notes, and a timer. Hover over a chart or move a slider in Presenter View and the audience sees the same interaction.

**[Download OverPoint for Mac](https://overpoint.app/)** · Apple silicon · macOS 13 or later

[Installation and first launch](#installation-and-first-launch) · [Release notes](../releases) · [Report an issue (GitHub)](https://github.com/OverPointApp/overpointapp.github.io/issues) · Contact: [overpoint@overpoint.app](mailto:overpoint@overpoint.app)

![Presenter View with the live slide on the left, the next reveal and notes on the right, and the timer below](presenter-en.png)

[Present a deck](#present-a-deck) · [Keyboard shortcuts](#keyboard-shortcuts) · [Edit slides](#edit-slides) · [Author HTML decks](#author-html-decks) · [HTML format](html-format.md)

OverPoint is a native Swift and WebKit app. You can present and edit slides without installing any other tools. For help rewriting slides or changing layouts, you can optionally connect Claude Code or Codex.

## Installation and first launch

OverPoint requires an **Apple silicon Mac** (M1 or later) running **macOS 13 Ventura or later**.

### Install from a DMG

1. Download the DMG from [overpoint.app](https://overpoint.app/). The [release notes](../releases) explain how to check the SHA-256 checksum.
2. Open the DMG and drag **OverPoint** onto the **Applications** folder in the disk image window.
3. Wait for the copy to finish, then eject the disk image in Finder.

### If you used WebPoint

OverPoint was called WebPoint up to version 0.1.1. Quit WebPoint before you open OverPoint for the first time. OverPoint then copies your WebPoint settings and backups. After that, you can move `WebPoint.app` to the Trash. Decks made with WebPoint open and can be edited as before.

### Open OverPoint for the first time

Open **Applications** in Finder and double-click **OverPoint**. The app and DMG on overpoint.app are signed with Developer ID and notarized by Apple.

If macOS reports that the app is damaged or will harm your Mac, stop and follow [Apple’s guidance on opening apps safely](https://support.apple.com/en-us/102445).

### Updating OverPoint

OverPoint can update itself. WebPoint has no updater, so [install OverPoint from the DMG](#install-from-a-dmg) once.

Automatic updates are on by default. OverPoint checks [overpoint.app](https://overpoint.app/) the first time you open it, then daily while the app is running. In **OverPoint → Settings** (⌘,) you can change this to every hour, every 6 hours or weekly, or turn off **Automatically update OverPoint**. If a check falls during a presentation, it waits until the talk ends.

OverPoint downloads updates only from `https://overpoint.app/downloads/`. It checks the DMG size and SHA-256 digest against `latest.json` there, then verifies the app bundle, version, signature and compatibility. If the installed app is signed with Developer ID, the update must be signed by the same developer team.

- **Install on quit.** Keep `OverPoint.app` in `/Applications` or `~/Applications` with write access. OverPoint replaces the app only after you finish quitting, including any save prompts. Open OverPoint again to use the new version. macOS may ask you to [approve the first launch](#open-overpoint-for-the-first-time) again.
- **Check manually.** Choose **OverPoint → Check for Updates…** or **Check Now** in Settings. With automatic updates off, choose **Install on Quit** to download a single update. The × button cancels a pending installation. A build running from a DMG or a development folder can check for updates and link you to overpoint.app for manual installation.

## Present a deck

New presentations use **`.ophtml`** by default. After installing OverPoint, double-click an `.ophtml` file in Finder to open it. If you previously chose another app, use **Get Info → Open with → OverPoint → Change All** in Finder.

The file contains standard HTML. Use **⌘O** to open `.ophtml`, `.html`, or `.htm` files. **⌘S** keeps the existing extension. For a copy that opens in a browser, use **Save As** (⇧⌘S) and end the file name with `.html`.

1. Launch OverPoint. After the splash screen, the [editor](#edit-slides) opens with a single title slide. Start writing, press **⌘O** to open an HTML file, or drop the file onto the window. You can also open it from Finder with **Open With → OverPoint**. For an online deck, press **⇧⌘O**.
2. Connect a projector or second display if you have one. Choose **Presenter View** or **Slide View** in the ribbon. You can [change the display layout](#display-layouts) during your talk.
3. Click **Present** or press **⌘↩** (Command–Return). The timer starts and the slides appear full screen on the external display. A deck’s own full-screen control can also start the presentation.
4. Use the arrow keys, Space, or a clicker to advance. **Next** shows what one press of → will reveal, including intermediate steps on the current slide.
5. Press **⌘↩** again to end the talk. Local decks return to the editor. **Esc** also ends the talk once you have put away the laser pointer or pen.

Press **⌘W** or click the red close button to close the document window. OverPoint stays open. With no document open, click the Dock icon to start a new deck or choose **File → Open Recent** to return to a previous one. Press **⌘Q** to quit OverPoint.

### Keyboard shortcuts

When the slide has focus, the deck handles ordinary keys. OverPoint uses Command shortcuts for its controls and Esc during a presentation.

| Shortcut | Action |
| --- | --- |
| ⌘↩ | Start or end the presentation |
| Esc | Put away the laser pointer or pen, or end the presentation |
| ⌘L | Toggle the laser pointer |
| ⌘P | Toggle drawing on the slide |
| ⌘B | Blank the slides or show them again |
| ⌘G | Jump to a slide from the slide list |
| ⌘T / ⇧⌘T | Start or pause the timer / reset it |
| ⌘+ / ⌘− | Enlarge / shrink the text of your speaker notes |
| ⌥⌘S | Swap the presenter and audience displays |
| ⌘R | Reload the deck at the current slide |
| ⌘N / ⌘O / ⇧⌘O | Create a deck / open a file / open a web address |
| ⌘W / ⌘Q | Close the window / quit OverPoint |
| ⌘S / ⇧⌘S | Save / Save As |
| ⇧⌘N | Insert a slide after the current one |
| ⌥⌘T / ⌥⌘I / ⌥⌘P | Insert a text box / picture / picture placeholder |
| ⌥⌘N / ⌘K | Focus the notes field / agent chat |
| ⌘Z / ⇧⌘Z | Undo / redo a manual or agent edit |
| ⌘, | Open Settings |

### Display layouts

Choose a layout in the editor ribbon, in the **Presentation** menu, or in the bottom bar during a talk.

| Layout | Your display | External display |
| --- | --- | --- |
| Presenter View | Current slide, next step, notes, and timer | Full-screen slides |
| Slide View | Full-screen slides | Full-screen slides |

- **One display.** In Presenter View, **Presenter View Only** means the talk is running without separate slide output. For a video call, choose Slide View to share just the slides.
- **Slide output.** **Presenting** means the slides are visible on a separate display. Press ⌘B to turn that output black. The status changes to **Slides Hidden**. Press ⌘B again to restore the slides.
- **Mirroring.** Presenter View temporarily turns off display mirroring and restores it when the presentation ends. Slide View keeps mirroring as it is.
- **Multiple displays.** In Slide View, you can interact directly with the slide on your own display. With three or more displays, OverPoint uses your display and one audience display. It adapts when you connect or disconnect a display. Press ⌥⌘S to swap displays.
- **Sizing.** OverPoint lays out slides for the audience display. With no external display, it uses a 1920 × 1080 viewport except when Slide View fills your screen during a talk.

### Laser pointer and ink

![Presenter View with the drawing tools open, a red underline, and a yellow highlight](ink-en.png)

- Press **⌘L** to turn the pointer into a red dot. A short trail makes movement easier to follow.
- Press **⌘P** to draw. Choose a pen, highlighter, or eraser and one of eight colours. The trash button clears the ink on the current slide. The palette appears above the slide in Presenter View and at the lower left in Slide View. You can also use **Presentation → Pen** and **Ink Colour**.
- While drawing, the slide ignores clicks and hover events. You can still advance with the keyboard. Press ⌘P or Esc to put away the pen.
- Ink stays with its slide when you leave and return. Ending the talk clears all ink. The HTML file stays unchanged.
- Shortcut hints beneath your slide highlight the active tool. The audience sees the slide, pointer, and ink without these controls.

### Appearance, language, and timer

![The editor in dark mode with the slide list, notes, and agent chat visible](editor-dark-en.png)

Open **OverPoint → Settings** (⌘,) to change these options.

- **Appearance** defaults to **Match System**. Choose **Light** or **Dark** to keep a fixed appearance. You can also switch under **View → Appearance**.
- **Dark presenter view during a talk** is on by default. It dims the presenter interface for the talk and restores your usual appearance afterwards.
- **Chat text size** adjusts the conversation and input field together, from 11 to 20 pt. The default is 13 pt.
- **Updates** lets you [check for a new version](#updating-overpoint) or choose how often OverPoint checks for you.

The deck controls its own colours. If it uses `prefers-color-scheme`, all three views follow the app’s appearance. The dark presenter setting only affects the controls around the slides.

Set **Presentation → Talk Length** to give the timer a target. It turns yellow with three minutes or less remaining and red when you run over. OverPoint remembers the target for each deck.

The interface supports English, Korean, Japanese, Simplified Chinese, French, and German. OverPoint uses the first supported language in your macOS preferences and falls back to English. To set it for OverPoint alone, use **System Settings → General → Language & Region → Applications**.

## Edit slides

New decks and local files open in the editor. Pick a slide in the list on the left or use the arrow keys. The live slide and its notes appear in the centre, with the agent chat on the right. Web addresses open in Presenter View for presentation only.

![The editor with a title slide, a slide list, editable notes, and the agent chat](editor-en.png)

The ribbon groups commands by task.

| Group | Controls |
| --- | --- |
| File | Open (⌘O) and Save (⌘S). Save is available only when the deck has unsaved changes. |
| Edit | Undo, Redo, and the trash button. The trash button removes the selected object, or the current slide when nothing is selected. |
| Insert | New Slide, Text, Picture, and Placeholder. In a narrow window these tools show icons only. |
| Slide Show | Choose the view for your display and click Present. |

The ribbon shows a status message while a deck loads or if loading fails. The bottom bar with the clock, timer, and navigation buttons appears when you present.

### Notes, slides, text, and pictures

- **Notes.** Type below the slide. When you pause or click elsewhere, OverPoint updates that slide’s `<aside class="notes">` in the open document, creating it if needed.
- **New Slide** (⇧⌘N) inserts a slide after the current one and selects it. OverPoint uses the deck’s existing tag and shared classes, assigns a unique `id`, and adds a title. Double-click the title to edit it.
- **Delete Slide.** Deselect any object and click the trash button, or choose **Edit → Delete Slide**. Press ⌘Z to undo. At least one slide must remain.
- **Text** (⌥⌘T) lets you click or drag on a slide to place a text box. Type, then press Esc or click outside the box. The initial font size matches the slide’s body text. OverPoint uses the deck’s sizing units, such as `em` or `vw`, to keep text proportional as the window changes.
- **Picture** (⌥⌘I) inserts a file in the centre of the slide. OverPoint embeds it as a data URL so the HTML stays portable. Pictures keep their aspect ratio when resized.
- **Placeholder** (⌥⌘P) lets you drag out a dashed box and describe a picture you plan to add. Fill it later or ask the agent to draw the picture there.

Drag an object to move it. Resize it with the lower-right handle. Double-click to edit text or a placeholder description. Select an object and press ⌫ or click the trash button to remove it.

OverPoint embeds PNG, JPEG, and WebP files up to 700 KB unchanged. GIF and SVG files can be up to 6 MB and are also embedded unchanged. For larger photos and formats such as HEIC or TIFF, OverPoint limits the long edge to 2,048 pixels. It uses JPEG, or PNG for transparency when the PNG fits within 1.4 MB.

For each direct edit, OverPoint replaces the affected part of the HTML and reads the result back to verify it. If it cannot match a slide to its source, it explains why and leaves the document unchanged. This can happen with slides generated by JavaScript or notes supplied by `OverPointDeck.notes()`. An agent can help edit the source in these cases.

### Edit with an agent

Press **⌘K** and try “Shorten the title on this slide to one line” or “Merge slides 3 and 4.” OverPoint sends the current slide number, title, and step with your request. Select a text box, picture, or placeholder before sending to identify it for requests such as “Enlarge the text in this box.” The input prompt reflects the selection. The conversation lasts until you close the deck.

#### Set up Claude Code, Codex, or Antigravity

1. Choose [Claude Code](https://claude.com/claude-code) (`claude`), Codex (`codex`), or [Antigravity CLI](https://antigravity.google) (`agy`) in the chat pane. You need an account with the selected tool. Usage is charged to that account.
2. If the tool is missing, click **Install**. OverPoint shows the installer source and asks for confirmation before running the vendor’s script (`https://claude.ai/install.sh`, `https://chatgpt.com/codex/install.sh`, or `https://antigravity.google/cli/install.sh`). The installer uses `~/.local/bin` and may add it to your shell’s `PATH`. This setup requires neither Node.js nor an administrator password.
3. Click **Sign In** and complete the browser sign-in. If a code is shown, paste it in the input field and press Return. The model menu appears once you are signed in. Use the stop button to cancel setup. You can also sign in from Terminal with `claude auth login`, `codex login`, or `agy login`.

OverPoint runs the tools at launch to check versions and sign-in status. It searches your shell’s `PATH`, common installation folders, and the Claude and ChatGPT desktop apps, preferring the newest copy. If a sign-in expires, the next request brings the **Sign In** button back, and OverPoint returns your request to the input field once you have signed in. After an external installation or sign-in, return to OverPoint or click ↻ to search again. To select a specific executable, use `defaults write io.github.euiseong.OverPoint CodexPath /path/to/codex` or the equivalent `ClaudePath` or `AgyPath` setting.

**Model and effort.** Point to a model to see its supported effort levels. The menu reflects what the installed tool reports for your account. Choosing **Default** uses that tool’s settings. The button shows both choices, such as `Opus · high`. OverPoint remembers them for each agent. Changes take effect on the next request. To inspect the available tools and models, run `/Applications/OverPoint.app/Contents/MacOS/OverPoint --list-agents`.

#### Attach reference files

Use the paperclip, drop files into chat, or paste files or a screenshot into the input field. Remove an attachment with ×. You can attach **up to six files per request, 200 MB each**. Try “Turn the attached PowerPoint into slides for this deck.”

| File | What the agent receives |
| --- | --- |
| PDF | Text by page and pictures of up to 80 pages |
| PowerPoint (`.pptx`) | Slide text, tables, speaker notes, and embedded pictures. Include a PDF export if the layout or colours matter. |
| Word, RTF, OpenDocument text | Extracted text |
| Images and text files | File contents. OverPoint converts HEIC, HEIF, TIFF, and BMP images to PNG. |

Export Keynote, Pages, Numbers, and older `.ppt` files to PDF or `.pptx` first. OverPoint embeds pictures the agent uses from attachments into the deck.

**Before sending**, check the deck and attachments for private information. Their contents go to the selected agent’s service. OverPoint prepares a copy of the current HTML, including unsaved edits, and an `attachments/` folder under `~/Library/Application Support/OverPoint/Agent/`. It does not copy neighbouring files, so include any separate CSS or images the agent needs. OverPoint limits Claude and Antigravity to file tools in the staged folder and runs Codex in a workspace-write sandbox. It removes the attachment copies when you close the deck or quit the app.

**Progress.** While the agent works, the line above the message box shows the elapsed time and what it is doing. Claude also reports how much it has thought and written, as in `3:20 · Thinking · 12,400 tokens`, and the line says so when nothing has arrived for two minutes. Codex reports only its finished steps. When the number of slides changes, the count so far appears as well. For more than about ten slides, the agent is told to plan briefly and then write about five slides at a time.

**Live preview.** Each time the agent edits the file, the slides it has made so far appear in the editor and the slide list, and the view moves to the one it made or changed last. Pick another slide and the view stays there for the rest of the request. The preview changes after each finished batch (about five slides in long work), so the first slides can take a while to appear. It is only a preview: if you save before the agent finishes, OverPoint saves the deck as it was before the request, and a talk you start shows the audience that deck too.

**Applying changes.** Direct editing pauses during a request. When the agent finishes, OverPoint updates the open document in one step and stays on the slide you are viewing. A stopped or failed request leaves the deck unchanged, and the original slides return to the screen. If the agent had already written part of the work, **Apply This Much** puts that part into the deck. If you do this after a stop, your next message continues the same conversation. If a request finishes during a talk, OverPoint waits until the talk ends to apply it.

### Save, undo, and recover changes

- **Save** (⌘S) writes the open document to disk. Until then the title bar shows **Edited**. A new deck prompts for a location on its first save. **Save As** (⇧⌘S) switches to the new file. Before closing a changed deck, opening or creating another, or quitting, OverPoint offers **Save**, **Don’t Save**, and **Cancel**.
- **Undo** (⌘Z) and **Redo** (⇧⌘Z) cover manual edits and agent edits. The Edit menu names the change. The history survives saving and ends when you close the deck.
- **Backups.** Before the first save of an existing file, OverPoint copies the original to `~/Library/Application Support/OverPoint/Backups/`. It keeps the 30 most recent backups.
- **External edits.** When you return to OverPoint with no unsaved changes, it reloads an externally modified file and clears undo history. If you have unsaved edits, OverPoint keeps them and asks before saving over a changed or missing file. When you overwrite an external change, it saves that version in the backup folder.
- If another editor reorders slides while you type, OverPoint uses the slide’s unique HTML `id` to locate the note. For a slide without an ID, it looks for a unique, unchanged title. If it cannot identify the slide or the original note changed, OverPoint keeps your text as a draft. When leaving the deck, choose **Copy the Notes and Go On** to keep a copy on the clipboard.

## Author HTML decks

Copy the starter deck to make an editable presentation. Each example is a self-contained HTML file you can open in OverPoint or a browser.

| Example | English | 한국어 |
| --- | --- | --- |
| Starter deck with speaker notes and two reveals | [starter.html](../examples/starter.html) | [starter.ko.html](../examples/starter.ko.html) |
| Interactive chart, slider, and button | [demo.html](../examples/demo.html) | [demo.ko.html](../examples/demo.ko.html) |
| Custom navigation with the JavaScript API | [api.html](../examples/api.html) | [api.ko.html](../examples/api.ko.html) |
| Twelve-slide OverPoint tour with real-time 3D scenes, step animations, and a live price simulation | [Sample.en.html](../examples/Sample.en.html) | [Sample.html](../examples/Sample.html) |

The tour is also available in [Japanese](../examples/Sample.ja.html), [Simplified Chinese](../examples/Sample.zh-Hans.html), [French](../examples/Sample.fr.html) and [German](../examples/Sample.de.html).

The [OverPoint HTML slide format (draft 1.0)](html-format.md) covers speaker notes, navigation, editing, compatibility, and a preflight checklist.

| Feature | Authoring rule |
| --- | --- |
| Slides | Write one `<section class="slide">` per slide in document order, each with a unique `id`. Apply `is-active` only to the current slide. |
| Steps | Set `data-steps` to the number of additional reveals and `data-at` on each element to the step at which it appears. Update `data-step` from 0 as the slide advances. |
| Speaker notes | Put at most one `<aside class="notes" hidden>` in each slide. Hide `.notes` with CSS as well. |
| Title and section | Use `data-title` or the first `h1`, `h2` or `h3`. Use `data-section` for the optional label in the slide list. |
| Editable objects | Preserve `data-overpoint="text"` for text boxes, `data-overpoint="picture"` for embedded pictures, `data-overpoint="image"` for placeholders, and each object's unique `data-overpoint-id`. |
| Navigation | Handle Right Arrow and Left Arrow in the deck script. Move one step at a time and stop at both ends. |
| Direct links | Keep the slide number in the URL, starting at `#1`. Handle `hashchange` so OverPoint can jump directly to a slide. |
| Version and growth | Declare `data-overpoint-version="1.0"` on `<html>`. Later features use only names that begin with `data-overpoint-`. Keep the ones you do not recognize. |

If OverPoint cannot identify the slides, it still synchronizes the two live views. Speaker notes and the Next preview will be empty.

When generating a deck with an AI tool, attach the starter file and include this prompt.

> Create a single UTF-8 HTML file that runs in a browser. Keep the starter deck's navigation script. Use one `<section class="slide">` per slide, each with a unique `id`, and mark only the current slide with `is-active`. Put speaker notes in one `<aside class="notes" hidden>` per slide and hide them with CSS. Track the number of reveals in `data-steps`, the step at which each element appears in `data-at` and the zero-based current step in `data-step`. Support both arrow keys and slide links starting at `#1`.

### Custom decks with `OverPointDeck`

If your deck uses its own slide structure, expose `window.OverPointDeck`. Implement the functions you need. For the rest, OverPoint falls back to its [HTML detection rules](html-format.md#6-compatibility-with-existing-decks). See the [working API example](../examples/api.html).

```js
window.OverPointDeck = {
  count: () => 24,                                // Total number of slides
  state: () => ({ index: 3, step: 1, steps: 7 }), // Fourth slide, first of seven reveals
  goto: (index, step) => { /* Move to this position */ },
  next: () => { /* Advance one step */ },
  prev: () => { /* Go back one step */ },
  title: index => 'Slide title',
  notes: index => 'Speaker notes',
};
```

`state()` returns the current position synchronously. Without `count()`, OverPoint checks `state().count` and then counts the slides in the HTML. If `goto()`, `next()`, or `prev()` is asynchronous, return a Promise that resolves when the new position is available. The preview waits for the move to finish.

## How OverPoint works

OverPoint opens the same HTML document in three WebKit views.

| View | Where it appears | What it does |
| --- | --- | --- |
| `presenter` | Current slide | Receives your live input |
| `audience` | Audience display | Replays the input and supplies the audio |
| `next` | Next preview | Stays one step ahead |

- **Layout.** OverPoint renders the presenter’s slide at the audience viewport size, then scales the result to fit. Line breaks and object positions match across displays.
- **Input.** A script in each page captures keyboard, mouse, pointer, and wheel events, form values, scrolling, and focus. OverPoint replays them in the other live view. Input on the audience display travels back to Presenter View as well.
- **Position.** After each input or slide change, OverPoint compares the slide index and step. If they differ, it moves the audience view to the presenter’s position.
- **Loading.** The presentation can start once both live views are ready. OverPoint queues early input. Press ⌘R to retry a failed load.
- **Dialogs.** Both live views use the same answer to a `confirm()` dialog triggered by a key or click. OverPoint dismisses independent requests in the preview.
- **Display sleep.** During a presentation, OverPoint keeps the display awake and inhibits the screen saver.

### Practical limits

- CSS `:hover` effects alone do not transfer between views. Use JavaScript pointer handlers for effects such as tooltips.
- Time-dependent content and random numbers can differ across views. Use a fixed sequence for reproducible charts.
- Audio plays only in the audience view. The presenter and preview views are muted.
- Input inside a cross-origin `<iframe>` does not transfer.
- From a local deck, external links open in your default browser and links to other HTML files open as decks. During a presentation, OverPoint follows links in place and returns to the original deck afterwards.
- A native 3840 × 2160 audience viewport requires another full-resolution rendering for the presenter. On a 4K display, try the “Looks like 1920 × 1080” setting to reduce the load.
