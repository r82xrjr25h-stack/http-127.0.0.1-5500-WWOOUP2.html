# Bayinnaung thumbnail poster

- `Bayinnaung-thumbnail-16x9.jpg` (1920×1080) for the YouTube custom thumbnail, `Bayinnaung-thumbnail-9x16.jpg` (1080×1920) for the Short's cover.
- `web/poster.js` draws the 3D battlefield and the drawn hero; it runs inside the film engine of `films/alaungpaya` with the three small `web/*.patch` changes (free picture size, sharper drawings, sharper crowd).
- `daemon.mjs W H PORT` keeps the scene open and saves the background or a cut-out figure per request; `comp.mjs OUT wide|tall` lays hero, scroll, headline and name plate over it (`web/compose.html`).
