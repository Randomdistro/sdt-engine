# Convergence Lattice Toy

A WebGL prototype of the convergence lattice shown on
`Release/HTML_SDT_Website/st_00_primitives.html`. Six Fibonacci-distributed spherical shells of
points surround a central displacement, with an inward pulse that can be replayed. It is a
visual prototype only. It computes no pressure, force or particle interaction.

## Run

Open `index.html` in a browser with WebGL.

- Drag to orbit; use the wheel or trackpad to zoom.
- **Replay influx**, `Space`, or choosing a primitive runs the inward pulse.
- **Reset view** or `R` restores the camera.
- Reduced-motion preferences are respected.

## Relation to the release page

The release page draws with a hand-written 2D canvas projection. The prototype's `index.html`
replaces it with a self-contained WebGL renderer. The other files (`style.css`, `sdt-shell.*`,
`i18n*.js`, icons, manifest) were copied from the release site, and the release site was not
changed.

When the copy was made, the hashes of the release files were recorded. On 2026-12-28, eight of
those ten release files no longer match the recorded hashes. Only `favicon.ico` and
`apple-touch-icon.png` still do. The prototype therefore reflects an older state of the site and
does not track the current page.
