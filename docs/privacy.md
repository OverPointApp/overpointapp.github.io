# Privacy

**English** · [한국어](privacy.ko.md) · [日本語](privacy.ja.md) · [简体中文](privacy.zh-Hans.md) · [Français](privacy.fr.md) · [Deutsch](privacy.de.md)

Your presentations and speaker notes stay on your Mac. OverPoint collects only minimal, anonymous usage statistics.

## 1. Your presentations and files

Your `.ophtml` and `.html` slide decks, speaker notes, backups, recovery copies, and exported PDFs are stored and processed locally on your Mac. OverPoint never uploads your presentation files or notes to an OverPoint server.

AI features are optional. Only when you send a request in the chat pane does OverPoint pass a local copy of the open presentation and any files you attached to the AI tool you chose and signed in to (Claude Code, Codex, or Antigravity CLI). If you switch to another AI tool and send a request, it also receives your recent conversation about that presentation and the files attached to it. Those requests are governed by the privacy policy and account terms of your chosen AI provider.

## 2. Updates and anonymous app statistics

To check for updates, the Mac app periodically fetches the public release metadata (`latest.json`) from `overpoint.app`.

To count active installations and completed updates, the app sends minimal anonymous events (`app_open` at most once per day, first launch, and version upgrade) to Google Analytics without cookies. These requests include only a randomly generated local identifier (UUID), the OverPoint version, and the macOS version—never file names, slide text, speaker notes, account details, or hardware serial numbers.

## 3. Website and feedback

The `overpoint.app` website uses Google Analytics (`gtag.js`, including cookies) to measure page visits, interactive demo usage, and installer downloads. You can block cookies or analytics scripts at any time through your browser settings or content blockers.

If you send a report through [Issues and suggestions](https://overpoint.app/support/) or email [overpoint@overpoint.app](mailto:overpoint@overpoint.app), the information you submit is used only to reply to you and improve OverPoint.
