# OverPoint for Mac

**[Download OverPoint](https://overpoint.app/)** · [User guide](docs/guide.md) · [HTML slide format](docs/html-format.md) · [Release notes](releases) · [Report an issue](https://github.com/OverPointApp/overpointapp.github.io/issues)

**[OverPoint 다운로드](https://overpoint.app/ko/)** · [사용 설명서](docs/guide.ko.md) · [HTML 슬라이드 규격](docs/html-format.ko.md) · [릴리즈 노트](releases) · [문제 신고](https://github.com/OverPointApp/overpointapp.github.io/issues)

This repository hosts the OverPoint website, its documentation and its downloads. GitHub Pages serves the root of `main` over HTTPS. It needs no build tools or external scripts.

## Preview

Run `python3 -m http.server 8080 --bind 127.0.0.1` from this directory. Open [the home page](http://127.0.0.1:8080/) or [the Korean page](http://127.0.0.1:8080/ko/). The site reads both preview frames from the same origin, so use a local HTTP server for development.

## Editing

- Edit `index.html` and `ko/index.html` together. Both use `assets/site.css` and `assets/site.js`.
- The app’s release workflow publishes each new version here. It adds the DMG and its checksum to `downloads/` and the notes to `releases/`, copies the app’s sample decks to `examples/`, then updates the DMG links, version label and release notes links in both pages. Keep the form of those links and the label, because the workflow looks for them.
- `downloads/latest.json` tells installed copies of OverPoint which version to download. Do not edit it or a published DMG by hand.
- The user guide and the HTML slide format are in `docs/`, each in English and Korean, with the pictures they use. Edit both languages together.
- The two `beyond-earth` files in `examples/` are standalone, editable [OverPoint decks](docs/html-format.md) for the live preview. They include their own cover art and work offline. The preview runs the same file twice for the presenter and the audience. It only loads the example files in this repository.
- The original artwork for the sample deck is in `assets/beyond-earth.png`, also used for social previews. The chart models the [inverse-square relationship between solar flux and distance](https://ntrs.nasa.gov/citations/20205004141).

## Before publishing

Check both languages on a phone and a desktop. Try the slider, slide controls, annotations, screenshot viewer and downloads. After pushing to `main`, check the Pages deployment in [Actions](https://github.com/OverPointApp/overpointapp.github.io/actions).
