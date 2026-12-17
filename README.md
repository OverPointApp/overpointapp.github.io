# OverPoint for Mac

[English site](https://overpointapp.github.io/) · [한국어 사이트](https://overpointapp.github.io/ko/) · [Mac app repository](https://github.com/OverPointApp/OverPoint)

This repository hosts the OverPoint project site. GitHub Pages serves the root of `main` over HTTPS. It needs no build tools or external scripts.

## Preview

Run `python3 -m http.server 8080 --bind 127.0.0.1` from this directory. Open [the home page](http://127.0.0.1:8080/) or [the Korean page](http://127.0.0.1:8080/ko/). The site reads both preview frames from the same origin, so use a local HTTP server for development.

## Editing

- Edit `index.html` and `ko/index.html` together. Both use `assets/site.css` and `assets/site.js`.
- Update the two DMG links, version label and release notes links in each page for a new app release. The installer and checksums live in [GitHub Releases](https://github.com/OverPointApp/OverPoint/releases).
- The two files in `examples/` are standalone, editable [OverPoint decks](https://github.com/OverPointApp/OverPoint/blob/main/docs/html-format.md). They include their own cover art and work offline. The preview runs the same file twice for the presenter and the audience. It only loads the example files in this repository.
- App icons and screenshots come from the [OverPoint project](https://github.com/OverPointApp/OverPoint). The original artwork for the sample deck is in `assets/beyond-earth.png`, also used for social previews. The chart models the [inverse-square relationship between solar flux and distance](https://ntrs.nasa.gov/citations/20205004141).

## Before publishing

Check both languages on a phone and a desktop. Try the slider, slide controls, annotations, screenshot viewer and downloads. After pushing to `main`, check the Pages deployment in [Actions](https://github.com/OverPointApp/overpointapp.github.io/actions).
