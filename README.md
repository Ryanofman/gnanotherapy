# General Nanotherapeutics LLC

Static website for General Nanotherapeutics LLC, a biotech company developing tolerogenic
nanoparticles that reproduce maternal-fetal tolerance for long term remission of
immune-mediated disorders.

No build step is required to deploy. Every page is plain HTML that can be opened directly.

## Structure

```
index.html        Home: hero, mission, differentiators, routes into the site, quote, contact CTA
platform.html     Positioning, three-step mechanism, maternal-fetal tolerance, interactive figure (#figure)
technology.html   Patent-pending summary, platform specification table, image strip
about.html        Goal statement and Dr. David Horwitz biography
contact.html      Contact form and email address
styles.css        All styling: design tokens, light and dark themes, layout
app.js            Nav toggle, the Fig. 1 lymphoid cluster figure, email copy, contact form
img/              Photography and renders used across the site
tools/build.py    Optional generator (see "Editing shared chrome")
```

## Local preview

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

Opening the files directly with `file://` works too, but a local server is closer to production.

## Editing

- **Page copy**: edit the HTML file for that page.
- **Colors, type, spacing**: edit the `:root` token block at the top of `styles.css`.
  Dark theme values are redefined in the two blocks directly below it; change both.
- **The Fig. 1 figure**: the cluster is generated in `app.js`. `kind()` sets the mix of cell
  types per state; the colors come from the `--treg`, `--path`, `--nk`, `--naive` and `--np`
  tokens in `styles.css`.

### Editing shared chrome

The header and footer are duplicated in all five pages. To change them, either edit all five
files, or edit `tools/build.py` and regenerate:

```bash
python3 tools/build.py
```

`build.py` holds the shared header, footer and the body of every page, and writes the five HTML
files at the repository root. It overwrites them, so if you have been editing the HTML directly,
port those changes into `build.py` first.

## Deploying with GitHub Pages

1. Create a repository on GitHub and push this folder to it.
2. In the repository, go to Settings, then Pages.
3. Under "Build and deployment", set Source to "Deploy from a branch", branch `main`, folder `/ (root)`.
4. For a custom domain such as gnanotherapy.com, enter it under "Custom domain". GitHub writes a
   `CNAME` file into the repository. Point the domain's DNS at GitHub Pages as the setup screen
   describes.

`.nojekyll` is included so GitHub serves the files as they are.

## Open items

- Social links in the footer point at twitter.com, linkedin.com and facebook.com. Replace with
  the real profile URLs.
- The About page uses a "DH" monogram. Drop a photograph into `img/` and swap it in.
- The six images in `img/` are small (around 280px wide) and will look soft on high-resolution
  screens. Replace with larger originals using the same filenames.
- The contact form opens the visitor's email app with the message drafted. For a real submission
  endpoint, replace the submit handler in `app.js` with a POST to a form service.
