"""Build static pages from shared chrome and editable tools/pages/*.html bodies."""
from pathlib import Path
from html import escape
ROOT = Path(__file__).resolve().parent.parent
PAGES = {
    'index': ('General Nanotherapeutics', 'Developing nanoparticle therapies to restore immune tolerance. A preclinical platform with a lead program in lupus nephritis.'),
    'platform': ('Platform | General Nanotherapeutics', 'The science of coordinated NK and regulatory T cells, inspired by maternal-fetal tolerance.'),
    'technology': ('Evidence | General Nanotherapeutics', 'Published preclinical research, preliminary lupus findings, and the next formulation question.'),
    'development': ('Development | General Nanotherapeutics', 'A focused lupus nephritis program, milestone-led development, and a path toward potential partnerships.'),
    'about': ('Team | General Nanotherapeutics', 'Scientific leadership and the envisioned team for General Nanotherapeutics. Proposed engagements are identified.'),
    'contact': ('Contact | General Nanotherapeutics', 'Discuss investment, scientific diligence, or potential collaboration with General Nanotherapeutics.'),
}
NAV = [('platform', 'Platform'), ('technology', 'Evidence'), ('development', 'Development'), ('about', 'Team')]
def brand():
    return '<a class="brand" href="index.html" aria-label="General Nanotherapeutics home"><span class="brand-symbol" aria-hidden="true">g<span>n</span></span><span class="wm"><b>General Nanotherapeutics</b><span>Immune tolerance by design</span></span></a>'
# Light is the default theme. This runs before the stylesheet so a saved dark
# choice is applied before first paint, avoiding a flash of the light theme.
THEME_SCRIPT = ('<script>try{var t=localStorage.getItem("gn-theme");'
                'if(t==="dark")document.documentElement.setAttribute("data-theme","dark")}'
                'catch(e){}</script>')

# Hidden until app.js unhides it, so no-JS visitors never see a dead control.
THEME_TOGGLE = (
    '<button class="theme-toggle" id="theme-btn" type="button" hidden aria-label="Switch to dark theme">'
    '<svg class="t-moon" width="15" height="15" viewBox="0 0 24 24" aria-hidden="true" fill="none"'
    ' stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M20.5 14.3A8.6 8.6 0 0 1 9.7 3.5a8.6 8.6 0 1 0 10.8 10.8Z"/></svg>'
    '<svg class="t-sun" width="15" height="15" viewBox="0 0 24 24" aria-hidden="true" fill="none"'
    ' stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="12" cy="12" r="4.1"/>'
    '<path d="M12 2.5v2.3M12 19.2v2.3M4.3 12H2M22 12h-2.3M6.6 6.6 5 5M19 19l-1.6-1.6M17.4 6.6 19 5M5 19l1.6-1.6"/>'
    '</svg><span class="t-label">Dark</span></button>')

for slug, (title, description) in PAGES.items():
    links = ''.join(f'<a href="{key}.html"' + (' class="on" aria-current="page"' if key == slug else '') + f'>{label}</a>' for key, label in NAV)
    body = (ROOT / 'tools' / 'pages' / f'{slug}.html').read_text()
    page = f'''<!doctype html>
<html lang="en" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">{THEME_SCRIPT}
<title>{escape(title)}</title><meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"><meta property="og:type" content="website">
<meta name="theme-color" content="#0A6F6B"><link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..600;1,6..72,300..600&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="styles.css"></head><body class="page-{slug}">
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">{brand()}{THEME_TOGGLE}<button class="menu" id="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button><nav class="nav" id="nav" aria-label="Primary">{links}<a class="btn" href="contact.html">Get in touch</a></nav></div></header>
<main id="main">{body}</main>
<footer><div class="wrap"><div class="foot"><div class="who">{brand()}<p>Developing a new approach to immune regulation.</p><a href="mailto:gnanotherapy@gmail.com">gnanotherapy@gmail.com</a></div><div><h2>Explore</h2><ul><li><a href="platform.html">Our platform</a></li><li><a href="technology.html">Research &amp; evidence</a></li><li><a href="about.html">Leadership &amp; collaborators</a></li></ul></div><div><h2>Connect</h2><ul><li><a href="development.html">Development strategy</a></li><li><a href="contact.html?topic=investor">Investor inquiries</a></li><li><a href="contact.html?topic=research">Scientific collaboration</a></li></ul></div></div><p class="fine">Preclinical development. Safety and efficacy in patients have not been established. No GN product is approved for clinical use.<br>&copy; <span id="year">2026</span> General Nanotherapeutics, LLC</p></div></footer>
<script src="app.js" defer></script></body></html>'''
    (ROOT / f'{slug}.html').write_text(page)
print(f'Generated {len(PAGES)} pages.')
