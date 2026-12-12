# Living Mathematics

Eight interactive studies in generative art. The gallery runs in a browser using Canvas 2D and SVG, with no build step or external dependencies.

## View locally

Open index.html in a modern browser. Select a work to view its animation and mathematical notes. Use the arrow keys or swipe to change works. Space pauses playback. Escape returns to the gallery.

## Publish on GitHub Pages

Place these files directly at the root of the main branch. Under Settings → Pages, select Deploy from a branch, choose main and /(root), then save. GitHub Pages normally makes this site public.

## Source

- index.html contains the artwork order and captions.
- art.js draws the animations. Each work keeps its original numeric identifier.
- math.js contains formulas and notes.
- gallery.js handles playback, navigation and the slideshow.
- main.css styles the gallery and animates the logo.

The layout adapts [Multiverse by HTML5 UP](https://html5up.net/multiverse) by AJ under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Changes include the gallery layout, artwork viewer, animated mark, mathematical notes and navigation. Keep the template attribution and LICENSE.txt.
