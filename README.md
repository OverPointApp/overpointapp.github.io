# OverPoint for Mac

**[Download OverPoint](https://overpoint.app/)** · [User guide](https://overpoint.app/guide/) · [OPHTML format](https://overpoint.app/ophtml/) · [Release notes](https://overpoint.app/releases/) · [Issues and suggestions](https://overpoint.app/support/) · [License](https://overpoint.app/license/)

**[OverPoint 다운로드](https://overpoint.app/ko/)** · [사용 설명서](https://overpoint.app/ko/guide/) · [OPHTML 규격](https://overpoint.app/ko/ophtml/) · [릴리즈 노트](https://overpoint.app/ko/releases/) · [문제 신고 및 제안](https://overpoint.app/ko/support/) · [라이선스](https://overpoint.app/ko/license/)

This repository hosts the OverPoint website, its documentation and its downloads. GitHub Pages serves the root of `main` over HTTPS. It needs no build tools or external scripts.

## Preview

Run `python3 -m http.server 8080 --bind 127.0.0.1` from this directory. Open [the home page](http://127.0.0.1:8080/) and choose a language in the header. The site reads both preview frames from the same origin, so use a local HTTP server for development.

The root page uses the browser’s primary locale. For example, `fr-CA` opens `/fr/` and `zh-CN` opens `/zh-Hans/`. Redirects preserve the query string and fragment. Unsupported locales (including Traditional Chinese) and browsers with JavaScript disabled stay on the English page. To skip detection, open a language-specific path or [select English](https://overpoint.app/?lang=en).

## Live demo

Each page shows its own [standalone OPHTML deck](docs/ophtml.md) in a single slide-show window (`OverPoint.ophtml`) with step navigation, a laser pointer (`⌘L`), and a drawing pen (`⌘P`). The same file opens in a new tab and downloads as `Sample.html`.

| Language | Page | Deck |
| --- | --- | --- |
| English | [/](index.html) | [Sample.en.html](examples/Sample.en.html) |
| 한국어 | [/ko/](ko/index.html) | [Sample.html](examples/Sample.html) |
| 日本語 | [/ja/](ja/index.html) | [Sample.ja.html](examples/Sample.ja.html) |
| 简体中文 | [/zh-Hans/](zh-Hans/index.html) | [Sample.zh-Hans.html](examples/Sample.zh-Hans.html) |
| Français | [/fr/](fr/index.html) | [Sample.fr.html](examples/Sample.fr.html) |
| Deutsch | [/de/](de/index.html) | [Sample.de.html](examples/Sample.de.html) |

Each home page shows the introduction video first. The demo button pauses the video and opens the deck in the page’s language. Press the same button to resume the video. Link to `#demo` to open the deck directly.

## Feedback

The six home pages and documentation footers link to the same language’s `support/` page. Edit the form text in `scripts/support.json` and run `python3 scripts/build-docs.py`. The form sends only the fields shown to the visitor after they consent to a public issue. Private inquiries go to the contact address. Do not put a GitHub credential in the website, the form, or the receiver.

A separate Sites worker accepts reports at `/api/feedback`. It queues them in D1, limits submissions and suppresses duplicate reports. The `Publish website feedback` workflow checks the queue every ten minutes and can also run manually on `main`. Its GitHub OIDC token authorizes only the publishing endpoint. Its job-scoped GitHub token creates the issues. The receiver removes a report’s text after acknowledgement. The next poll removes delivered records older than a day.

If the workflow stops, check Actions and run it manually to resume. Schedules can be delayed or disabled by GitHub after 60 days of repository inactivity. The receiver declines new reports after 12 hours without a poll. Keep the repository, workflow path, branch, OIDC audience and receiver settings in sync if moving this service.

## Editing

- Keep all six pages, including the language menu and alternate links, in sync. They share `assets/site.css` and `assets/site.js`.
- The app’s release workflow publishes each new version here. It adds the DMG and its checksum to `downloads/` and the notes to `releases/`, copies the app’s sample decks to `examples/`, runs `scripts/build-docs.py` to build the release note web pages, then updates the DMG links, version label and release notes links on every page. Keep the form of those links and the label, because the workflow looks for them.
- `downloads/latest.json` tells installed copies of OverPoint which version to download. Do not edit it or a published DMG by hand.
- The user guide, OPHTML format, privacy notice and license sources are in `docs/`, across all six languages (`en`, `ko`, `ja`, `zh-Hans`, `fr`, `de`), with the pictures they use. Edit the languages together, then run `python3 scripts/build-docs.py` to regenerate the web pages under `support/`, `privacy/`, `license/`, `guide/`, `ophtml/`, `html-format/`, `releases/`, and `<lang>/`. Run `python3 scripts/build-docs.py --check` to verify that generated pages and internal links are up to date.
- Maintain the six `Sample*.html` files in the app’s `Examples/` directory. Copy them into `examples/` when updating the demo between releases. Keep the slide IDs, step counts and `OverPointDeck` methods consistent across languages.
- Social previews in `assets/sample-<language>.jpg` are 1200 × 675 captures of each cover with reduced motion enabled.
- The Korean page uses `assets/film-ko.mp4` and `assets/film-ko.jpg`. All other languages share `assets/film-en.mp4` and `assets/film-en.jpg`. Desktop and mobile use the same 16:9 videos. The player loads the video on demand, and the demo frame loads when opened.

## Before publishing

Check all six languages on a phone and a desktop. Try the slider, slide controls, annotations, screenshot viewer and downloads. After pushing to `main`, check the Pages deployment in [Actions](https://github.com/OverPointApp/overpointapp.github.io/actions).

## License

Copyright © 2026 OverPoint. All rights reserved. See [`LICENSE.txt`](LICENSE.txt) and [overpoint.app/license](https://overpoint.app/license/) for full terms:

- **OverPoint for Mac (`downloads/*.dmg`)**: Proprietary software, free to use for each distributed version under the version-specific terms in [`LICENSE.txt`](LICENSE.txt) (future versions or updates may be offered under different or paid terms).
- **OPHTML specification (`docs/ophtml*.md`, `ophtml/`)**: Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Starter & example decks and spec code snippets (`examples/*.html`)**: Licensed under [MIT-0](LICENSE.txt) (excluding OverPoint trademarks and brand assets).
- **Website content, media, and trademarks**: Copyright © 2026 OverPoint. All rights reserved.
