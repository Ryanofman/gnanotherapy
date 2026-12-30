# General Nanotherapeutics website

Six-page static site using the existing HTML/CSS/JavaScript architecture. No framework, package installation, or build toolchain is required to serve it.

## Editing

- Edit page bodies in `tools/pages/*.html`.
- Edit shared navigation, metadata, and footer in `tools/build.py`.
- Run `python3 tools/build.py` to regenerate the root HTML pages.
- Edit appearance in `styles.css` and behavior in `app.js`.
- The root HTML files are generated output; keep them committed for static hosting.

Pages: home (`index.html`), platform (`platform.html`), evidence (`technology.html`, preserving the existing URL), development (`development.html`), team (`about.html`), and contact (`contact.html`).

## Preview

Run `python3 -m http.server 8000 --bind 127.0.0.1` from this directory, then open http://127.0.0.1:8000. The existing GitHub Pages hosting approach remains supported. No deployment was performed as part of the content revision.

## Content principles

The website explains the company and development strategy; the financing ask and detailed budget belong in private investor materials. The user's corrected team roster supersedes the supplied deck. Pending appointments and external relationships must stay visibly qualified. Do not restore people excluded from that roster.

The December 2026 deck supplies the development plan and preliminary combination findings. Published research links are provided on the site. Animal findings, human-cell findings, and clinical objectives must remain distinct. The free-peptide combination results do not establish performance of the proposed peptide-loaded nanoparticle formulation. Lupus-specific antigen tolerance and patient efficacy are unproven.

The mechanism graphic is conceptual, with no invented cell counts or quantitative efficacy visualization. The contact form prepares a mailto draft; it neither stores nor sends messages. Generic social-network homepage links were removed.

## Before public release

Confirm company approval of public descriptions of the submitted manuscript. Confirm named collaborators' titles, permission to be listed, and appointment wording. The site deliberately makes no granted-patent, license-exclusivity, manufacturing-cost, profitability, or clinical-readiness claim: obtain appropriate supporting documentation before adding one. Review the scientific phrasing with the founder.

The deck's proposed funding is for candidate selection, not a funded clinical trial. The first envisioned safety study in non-renal SLE is distinct from the lead lupus nephritis indication.
