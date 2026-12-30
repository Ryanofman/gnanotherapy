# General Nanotherapeutics website

Static multi-page site. Five HTML pages, one stylesheet, one script, no framework, no build
step required to deploy.

## Conventions

- Plain HTML, CSS and vanilla JS. Do not introduce a framework, a bundler or npm.
- All colors come from CSS custom properties defined in the `:root` block of `styles.css`.
  Never hard-code a color in a component rule: it will break one of the two themes. Light values
  live on bare `:root`; dark values are redefined in the `prefers-color-scheme: dark` block and
  the `[data-theme="dark"]` block, and both must be kept in sync.
- Two typefaces: Newsreader for headings, IBM Plex Sans for body, IBM Plex Mono for labels and
  captions. They load from Google Fonts with real fallback stacks.
- No em dashes in site copy.
- Keep pages responsive to 400px wide, and keep the horizontal scrollbar off the body.

## Shared header and footer

They are duplicated across the five pages. `tools/build.py` is the generator that produced them:
it holds the chrome and each page body, and writes the five files at the repository root.
If you change the header, the footer or the nav, prefer editing `tools/build.py` and running
`python3 tools/build.py`. If you edit the HTML directly instead, apply the change to all five
pages and port it back into `build.py`, since the next run overwrites the files.

## The Fig. 1 figure

`app.js` draws the lymphoid cluster on `platform.html` as SVG, using phyllotaxis placement with a
fixed seed so the layout is stable across reloads. Three states (healthy, disease, treated) are
chosen by the buttons; `kind()` maps a per-cell random value to a cell type for each state. It is
a schematic and is labeled as such. It is not experimental data, so do not present it as results.

## Content accuracy

The scientific copy was written with the founder and reflects his description of the platform:
regulatory T cells induced by cytokines are unstable, tolerogenic NK cells supply local TGF-beta
that stabilizes them, and the mechanism mirrors maternal-fetal tolerance in the placenta. Do not
rewrite the mechanism, add claims, add efficacy or trial language, or name indications beyond
autoimmune disease, graft-versus-host disease and transplant rejection without the founder's input.
