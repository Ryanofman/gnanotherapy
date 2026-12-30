"""Generates the five pages of the General Nanotherapeutics site from shared chrome."""
import io, os

# Pages are written to the repository root (this script lives in tools/).
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..600;1,6..72,300..600&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">'

def mark(mid, size):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 32 32" aria-hidden="true">'
            f'<mask id="{mid}"><rect width="32" height="32" fill="#fff"/>'
            f'<circle cx="20.2" cy="16" r="11.4" fill="#000"/></mask>'
            f'<circle cx="16" cy="16" r="15" fill="var(--accent)" mask="url(#{mid})"/>'
            f'<circle cx="19.4" cy="16" r="4.4" fill="var(--accent)"/></svg>')

NAV = [("platform.html", "Platform"), ("technology.html", "Technology"),
       ("about.html", "About"), ("contact.html", "Contact Us")]

def header(active):
    links = "".join(
        f'      <a href="{h}"{" class=\"on\"" if h == active else ""}>{t}</a>\n' for h, t in NAV)
    return f"""<header class="site">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="General Nanotherapeutics LLC, home">
      {mark("gn-mark", 34)}
      <span class="wm"><b>General Nanotherapeutics</b><span>LLC</span></span>
    </a>
    <button class="menu" id="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Primary">
{links}      <a class="btn" href="platform.html#figure">See Our Work</a>
    </nav>
  </div>
</header>
"""

FOOTER = f"""<footer>
  <div class="wrap">
    <div class="foot">
      <div class="who">
        <a class="brand" href="index.html" aria-label="General Nanotherapeutics LLC, home">
          {mark("gn-mark-foot", 40)}
          <span class="wm"><b>General Nanotherapeutics</b><span>LLC</span></span>
        </a>
        <span style="font-family:var(--mono);font-size:.9rem;color:var(--muted);user-select:all">Gnanotherapy@gmail.com</span>
      </div>
      <div>
        <h4>Our Work</h4>
        <ul>
          <li><a href="platform.html">Platform</a></li>
          <li><a href="about.html">About</a></li>
          <li><a href="technology.html">Technology</a></li>
          <li><a href="platform.html#figure">Read More</a></li>
        </ul>
      </div>
      <div>
        <h4>Follow</h4>
        <ul>
          <li><a href="https://twitter.com" target="_blank" rel="noopener">Twitter</a></li>
          <li><a href="https://linkedin.com" target="_blank" rel="noopener">LinkedIn</a></li>
          <li><a href="https://facebook.com" target="_blank" rel="noopener">Facebook</a></li>
        </ul>
      </div>
    </div>
    <p class="fine">&copy; <span id="year">2026</span> General Nanotherapeutics LLC</p>
  </div>
</footer>
<script src="app.js" defer></script>
"""

DESCS = {
 "index.html": "General Nanotherapeutics LLC develops tolerogenic nanoparticles that reproduce maternal-fetal tolerance for long term remission of immune-mediated disorders.",
 "platform.html": "A platform that restores immune tolerance instead of suppressing, targeting or editing cells, by inducing regulatory T cells and the tolerogenic NK cells that keep them stable.",
 "technology.html": "A patent-pending nanoparticle platform that functions as artificial acellular antigen-presenting cells to induce and expand regulatory CD4+ and CD8+ T cells and NK cells in vivo.",
 "about.html": "Dr. David Horwitz, Scientific Founder of General Nanotherapeutics, and two decades of work on the cytokines that generate and stabilize regulatory T cells.",
 "contact.html": "Contact General Nanotherapeutics LLC to learn more about our mission and work, or for general business inquiries.",
}

SEARCH = ('<meta name="claude:search" content="Multi-page website for General Nanotherapeutics LLC, '
          'a biotech company whose tolerogenic nanoparticle platform reproduces maternal-fetal tolerance '
          'to put immune-mediated disorders into long term remission. Home, platform with an interactive '
          'lymphoid cluster figure, patent-pending technology, founder Dr. David Horwitz, and contact pages. '
          'Cool paper ground, serif headlines, teal accent, journal-style figures.">')


def page(name, title, active, body, is_index=False):
    desc = DESCS.get(name, DESCS["index.html"])
    doc = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
           f'<title>{title}</title>\n'
           f'<meta name="description" content="{desc}">\n'
           f'<meta property="og:title" content="{title}">\n'
           f'<meta property="og:description" content="{desc}">\n'
           '<meta property="og:type" content="website">\n'
           '<meta property="og:image" content="img/scope.jpeg">\n'
           '<meta name="theme-color" content="#0A6F6B">\n'
           + FONTS + '\n<link rel="stylesheet" href="styles.css">\n'
           '</head>\n<body>\n' + header(active) + body + FOOTER + '</body>\n</html>\n')
    with io.open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)


# ----------------------------------------------------------------- home
page("index.html", "General Nanotherapeutics", "", """<main>
  <section class="hero">
    <div class="wrap">
      <div class="hero-copy">
        <span class="eyebrow">Tolerogenic nanoparticle platform</span>
        <h1>A platform built on the body's own mechanism of <em>tolerance</em></h1>
        <p class="lede">Not immunosuppression. Not cell targeting alone. Not genetic modification. GN tolerogenic nanoparticles reproduce the maternal-fetal tolerance that keeps a pregnancy from being rejected, for long term remission of immune-mediated disorders.</p>
        <div class="actions">
          <a class="btn" href="platform.html">The platform</a>
          <a class="btn ghost" href="platform.html#figure">See Our Work</a>
        </div>
      </div>
      <figure class="plates">
        <div class="plate"><img src="img/scope.jpeg" alt="Gloved hands adjusting a slide under a light microscope" width="280" height="196"></div>
        <div class="plate"><img src="img/sphere-blue.jpeg" alt="Rendering of blue spherical particles" width="280" height="196"></div>
        <div class="plate"><img src="img/syringe.jpeg" alt="Rendering of a syringe beside a spiked cell" width="308" height="168"></div>
        <figcaption>Illustrative imagery</figcaption>
      </figure>
    </div>
  </section>

  <section class="band tint">
    <div class="wrap mission">
      <span class="eyebrow">Our mission</span>
      <p>Instead of the standard broadly suppressive agents, our proprietary nanoparticles are designed to target specific immune cells and reprogram them to reverse and ultimately prevent immune-mediated diseases.</p>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <div class="head">
        <span class="eyebrow">Approach</span>
        <h2>What makes us different?</h2>
      </div>
      <div class="pair">
        <div>
          <span class="tag">Active disease</span>
          <h3>Terminate disease activity</h3>
          <p>In subjects with an active disease, our therapeutic nanoparticles target immune cells in lymphoid tissue, restore their ability to silence disease causing cells, and locally provide the therapeutics to terminate disease activity.</p>
        </div>
        <div>
          <span class="tag">High susceptibility</span>
          <h3>Prevent disease onset</h3>
          <p>In subjects highly susceptible to a disease, our nanoparticles will induce sufficient numbers of protective immune cells to prevent the onset of disease. Because of the high local concentration of therapeutic agents, our nanoproducts will not only greatly enhance their efficacy, but also reduce their adverse side effects and cost.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="band tint">
    <div class="wrap">
      <div class="head">
        <span class="eyebrow">Explore</span>
        <h2>Three ways in</h2>
      </div>
      <div class="routes">
        <a class="route" href="platform.html">
          <span class="tag">Platform</span>
          <h3>The mechanism</h3>
          <p>How a regulatory T cell and a tolerogenic NK cell hold each other stable, and why pregnancy is the model.</p>
          <span class="go">Read the mechanism</span>
        </a>
        <a class="route" href="technology.html">
          <span class="tag">Technology</span>
          <h3>The nanoparticle</h3>
          <p>Artificial acellular antigen-presenting cells, their payload, and the indications they address. Patent pending.</p>
          <span class="go">See the technology</span>
        </a>
        <a class="route" href="about.html">
          <span class="tag">About</span>
          <h3>The science behind it</h3>
          <p>Two decades of work on the cytokines that generate, stabilize, and sustain regulatory cells.</p>
          <span class="go">Meet the founder</span>
        </a>
      </div>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <figure class="quote">
        <blockquote>&ldquo;Creating novel nanoproducts for long term remission of immune-mediated disorders is the next frontier in treating autoimmune diseases&rdquo;</blockquote>
        <figcaption><cite>Dr. David Horwitz<span>Pioneer of Strategies to Cure Immune-Related Disorders by Repairing Immune Regulation</span></cite></figcaption>
      </figure>
    </div>
  </section>

  <section class="band tint rule">
    <div class="wrap" style="display:grid;gap:22px;justify-items:start">
      <span class="eyebrow">Contact us</span>
      <h2>Together, we can build a better future.</h2>
      <p class="lede">Contact us to learn more about our mission and work, or for general business inquiries.</p>
      <a class="btn" href="contact.html">Contact Us</a>
    </div>
  </section>
</main>
""", is_index=True)

# ------------------------------------------------------------- platform
page("platform.html", "Platform | General Nanotherapeutics", "platform.html", """<main>
  <section class="pagehead">
    <div class="wrap">
      <span class="eyebrow">The platform</span>
      <h1>Suppress, target, or edit. Or <em>restore tolerance</em>.</h1>
      <p class="lede">Our platform targets maternal-fetal tolerance, the process that keeps a mother's immune system from rejecting her baby, and reproduces it with GN tolerogenic nanoparticles.</p>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <div class="pair">
        <div>
          <span class="tag">Conventional approaches</span>
          <h3>Override the immune system</h3>
          <p>Current therapies broadly suppress immune cells, target them, or genetically modify them. They can halt the progression of disease, but rarely cure, and they carry serious adverse effects because they silence the cells that normally prevent autoimmunity along with the ones causing it.</p>
        </div>
        <div>
          <span class="tag">General Nanotherapeutics</span>
          <h3>Reproduce a natural mechanism</h3>
          <p>Our nanoparticles induce protective cells in the patient's own lymphoid tissue rather than suppressing the whole system. The biology is not invented for the drug; it is the biology that already protects every pregnancy.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="band tint" id="mechanism">
    <div class="wrap">
      <div class="head">
        <span class="eyebrow">Mechanism</span>
        <h2>Two cells, held stable by <em>each other</em></h2>
        <p class="lede">A regulatory T cell on its own is unstable. The platform induces the cell that supports it, and supplies the signals that let the pair sustain itself.</p>
      </div>
      <div class="steps">
        <div class="step">
          <span class="n">01</span>
          <h3>Inducing the regulatory T cell</h3>
          <p>Twenty years ago, Dr. David Horwitz identified the cytokines that take a conventional T cell and induce it to become a regulatory T cell, or Treg. Those induced cells turn out to be unstable: on their own, they do not hold.</p>
        </div>
        <div class="step">
          <span class="n">02</span>
          <h3>Recruiting natural killer cells</h3>
          <p>A Treg requires another cell to support it, a natural killer (NK) cell, which ordinarily works by killing other cells. Our nanoparticles induce NK cells to become tolerogenic instead, and to produce TGF-&beta; locally, providing the essential support the protective cell needs to become stable.</p>
        </div>
        <div class="step">
          <span class="n">03</span>
          <h3>Sustaining the population</h3>
          <p>Further cytokines were needed to stabilize these cells, and the platform induces them. One of them enables the Tregs to replicate themselves, so the protective population sustains itself rather than fading as a passing effect.</p>
        </div>
      </div>

      <div class="origin">
        <div class="prose">
          <span class="tag">Where the mechanism comes from</span>
          <h3>Maternal-fetal tolerance</h3>
          <p>In pregnancy, stromal cells make TGF-&beta;, which acts on immune cells migrating into the placenta. There, CD4+ cells and NK cells specialize into decidual NK cells and Tregs, and the two interact to ensure the baby is not rejected.</p>
          <p>The nanoparticles reproduce what happens in pregnancy. They mimic a natural biological mechanism rather than overriding one.</p>
        </div>
        <div class="flow">
          <div><span class="k">In the placenta</span><span>Stromal cells produce TGF-&beta;</span></div>
          <div><span class="k">Specialization</span><span>Migrating CD4+ and NK cells become Tregs and decidual NK cells</span></div>
          <div><span class="k">Result</span><span>The two interact and the fetus is not rejected</span></div>
          <div><span class="k">On the platform</span><span>Nanoparticles reproduce the same pairing in the patient's own lymphoid tissue</span></div>
        </div>
      </div>
    </div>
  </section>

  <section class="band" id="figure">
    <div class="wrap">
      <div class="head">
        <span class="eyebrow">Our work</span>
        <h2>Resetting the balance inside the <em>lymphoid cluster</em></h2>
        <p class="lede">Proprietary nanoparticles (NPs) are formulated to attach to specific T cells in lymphoid clusters. These NPs are loaded with growth factors that induce existing Tregs to proliferate and induce undifferentiated cells to become Tregs. They also induce NK cells to become tolerogenic and to produce TGF-&beta; locally, which stabilizes the new regulatory cells.</p>
      </div>
      <div class="fig">
        <figure class="stage">
          <svg id="cluster" viewBox="0 0 260 260" role="img" aria-labelledby="cluster-title"><title id="cluster-title">Schematic of a lymphoid cluster</title></svg>
          <div class="legend" aria-hidden="true">
            <span><i style="background:var(--treg)"></i>Protective Treg</span>
            <span><i style="background:var(--path)"></i>Pathologic T cell</span>
            <span><i style="background:var(--nk)"></i>Tolerogenic NK cell</span>
            <span><i style="background:var(--naive)"></i>Undifferentiated cell</span>
            <span><i style="background:var(--np);width:7px;height:7px"></i>Nanoparticle</span>
          </div>
          <figcaption class="cap">Fig. 1. Lymphocyte clusters before and after treatment with nanoparticles. Schematic, not experimental data.</figcaption>
        </figure>
        <div class="states" role="group" aria-label="Choose the state shown in figure 1">
          <button class="state" data-state="healthy" aria-pressed="false">
            <span class="tag">Healthy</span>
            <p>In healthy individuals protective Tregs, supported by tolerogenic NK cells, silence the rare self-reactive T cells in lymphoid clusters.</p>
          </button>
          <button class="state" data-state="disease" aria-pressed="false">
            <span class="tag">Autoimmune disease</span>
            <p>In subjects with autoimmune diseases, pathologic T cells multiply and become predominant.</p>
          </button>
          <button class="state" data-state="treated" aria-pressed="true">
            <span class="tag">After nanoparticle treatment</span>
            <p>Our therapeutic NPs reset the immune system and restore Treg predominance to terminate disease activity. Tolerogenic NK cells supply the local TGF-&beta; that holds the new Tregs stable, and repeated doses of NPs will maintain disease remission.</p>
          </button>
        </div>
      </div>
      <p style="margin-top:clamp(36px,5vw,56px)"><a class="next" href="technology.html">Next: the technology</a></p>
    </div>
  </section>
</main>
""")

# ----------------------------------------------------------- technology
page("technology.html", "Technology | General Nanotherapeutics", "technology.html", """<main>
  <section class="pagehead">
    <div class="wrap">
      <span class="eyebrow">Technology</span>
      <h1>Therapeutic <em>regulatory cells</em>, induced in vivo</h1>
      <p class="lede">A nanoparticle platform that induces and expands multiple populations of suppressive regulatory cells, without the toxic immunosuppressive and biological agents now in use.</p>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <div class="tech">
        <div class="prose">
          <span class="patent">Patent pending</span>
          <h2>Methods and Compositions for Treatment of Immune-Mediated Disorders</h2>
          <p>A novel nanoparticle platform has been developed that induces and expands multiple populations of suppressive regulatory cells <i>in vivo</i> for the prevention and termination of immune-mediated disorders. These include autoimmune diseases, graft-versus-host disease, and transplant rejection. The regulatory cells expanded include both CD4+ and CD8+ T cells and NK cells.</p>
          <p>The nanoparticles function as artificial acellular antigen-presenting cells (aAPC) that target T cells and NK cells and provide them the essential stimulation and cytokines they require for regulatory cell generation, function, and expansion. This is achieved without the use of the toxic immunosuppressive and biological agents now in use.</p>
        </div>
        <div class="spec" aria-label="Platform summary">
          <div><span class="k">Basis</span><span class="v">Maternal-fetal tolerance: decidual NK cells and Tregs in the placenta</span></div>
          <div><span class="k">Platform</span><span class="v">Artificial acellular antigen-presenting cells (aAPC)</span></div>
          <div><span class="k">Cells expanded</span><span class="v">CD4+ regulatory T cells, CD8+ regulatory T cells, NK cells</span></div>
          <div><span class="k">Payload</span><span class="v">IL-2 and TGF-&beta; growth factors, with newer products loaded with IL-2 only</span></div>
          <div><span class="k">Delivery</span><span class="v">Targeted to precursor cells in the subject's own lymphoid organs, 100 to 1000 times less growth factor than systemic injection</span></div>
          <div><span class="k">Indications</span><span class="v">Autoimmune diseases, graft-versus-host disease, transplant rejection</span></div>
        </div>
      </div>
      <figure class="strip">
        <div class="plate"><img src="img/violet.jpeg" alt="Rendering of violet cells against a dark field" width="280" height="196"></div>
        <div class="plate"><img src="img/lattice.jpeg" alt="Rendering of translucent teal lattice spheres" width="308" height="168"></div>
        <div class="plate"><img src="img/molecule.jpeg" alt="Rendering of a glass sphere surrounded by a molecular lattice" width="280" height="196"></div>
        <div class="plate"><img src="img/sphere-blue.jpeg" alt="Rendering of blue spherical particles" width="280" height="196"></div>
        <figcaption class="cap">Illustrative imagery</figcaption>
      </figure>
      <p style="margin-top:clamp(36px,5vw,56px)"><a class="next" href="about.html">Next: the science behind it</a></p>
    </div>
  </section>
</main>
""")

# ---------------------------------------------------------------- about
page("about.html", "About | General Nanotherapeutics", "about.html", """<main>
  <section class="pagehead">
    <div class="wrap">
      <span class="eyebrow">About</span>
      <h1>Expertise in the field from <em>years of experience</em></h1>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <div class="mission">
        <span class="tag">What's our goal?</span>
        <div class="prose" style="max-width:72ch">
          <p>Autoimmune diseases are presently treated with agents that suppress not only the disease-causing cells, but also the cells that normally prevent autoimmunity. These agents can halt the progression of disease, but rarely cure and have serious adverse side effects.</p>
          <p>Our proprietary nanoparticles instead specifically target and reprogram the immune cells that reverse established diseases. This should result in long term remission without the adverse consequences of suppressive agents. In addition, our targeted nanoparticles can be used to prevent autoimmune diseases in highly susceptible individuals.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="band tint">
    <div class="wrap">
      <span class="tag" style="display:block;margin-bottom:18px">Who are we?</span>
      <article class="person">
        <div class="id">
          <div class="mono" aria-hidden="true">DH</div>
          <h3>Dr. David Horwitz</h3>
          <span class="role">Scientific Founder</span>
        </div>
        <div class="prose">
          <p>Dr. Horwitz is a physician/scientist internationally recognized for his work in T cell biology, especially related to immune regulation. He characterized many abnormalities of the immune system in patients with systemic lupus erythematosus, the prototype of human autoimmune diseases. He was the first to recognize the role of the IL-2 and TGF-&beta; hormone-like growth factors that are required for the development of immune cells that prevent autoimmunity. These cells are regulatory/suppressor cells called Tregs and are deficient in numbers or function in autoimmune diseases. His primary objective has been to utilize our increasing understanding of the immune system to develop a therapy that is more effective, yet safer than the agents now used to treat chronic immune-mediated diseases. These include SLE and other autoimmune diseases, graft versus host disease, and organ graft rejection.</p>
          <p>Dr. Horwitz's approach to treat autoimmune disease has been to repair defects in Tregs. At first this was achieved by generating these cells from blood cells with IL-2 and TGF-&beta; outside the body. A more practical approach has been to generate Tregs with nanoparticles loaded with IL-2 and TGF-&beta; that target specific precursor cells in the subject's own lymphoid organs. The high concentrations of these growth factors in the local environment reduce the total amount delivered to 100 to 1000 times less than the amount injected systemically. This local delivery increases effectiveness, markedly reduces adverse side effects, and reduces the cost of therapy.</p>
          <p>Most recently Dr. Horwitz has developed two novel nanoproducts that induce multiple populations of therapeutic immune cells. Moreover, these nanoproducts induce their target cells to produce the TGF-&beta; needed so that the nanoparticles are loaded with IL-2 only. Thus, these new products reduce the possibility of adverse side effects even further. These products enable Treg precursor cells to receive the optimal amounts of IL-2 and TGF-&beta; needed to correct their defective function efficiently and safely.</p>
        </div>
      </article>
      <div class="note prose">
        <span class="tag">Where the work stands</span>
        <p>General Nanotherapeutics develops tolerogenic nanoparticles for indications across autoimmune disease, graft-versus-host disease, and transplant rejection, built on two decades of work on the cytokines that generate and stabilize regulatory cells. The platform is patent pending.</p>
      </div>
      <p style="margin-top:clamp(36px,5vw,56px)"><a class="next" href="contact.html">Next: contact us</a></p>
    </div>
  </section>
</main>
""")

# -------------------------------------------------------------- contact
page("contact.html", "Contact | General Nanotherapeutics", "contact.html", """<main>
  <section class="pagehead">
    <div class="wrap">
      <span class="eyebrow">Contact us</span>
      <h1>Together, we can build a <em>better future</em>.</h1>
    </div>
  </section>

  <section class="band">
    <div class="wrap contact">
      <div class="left">
        <p class="lede">Contact us to learn more about our mission and work, or for general business inquiries.</p>
        <div class="mail">
          <code id="email-text">gnanotherapy@gmail.com</code>
          <button class="copy" id="copy-email" type="button">Copy</button>
        </div>
      </div>
      <form id="contact-form" novalidate>
        <div class="row">
          <label for="first-name">First Name <input id="first-name" name="firstName" autocomplete="given-name" required></label>
          <label for="last-name">Last Name <input id="last-name" name="lastName" autocomplete="family-name" required></label>
        </div>
        <label for="email">Email <input id="email" name="email" type="email" autocomplete="email" required></label>
        <label for="message">Message <textarea id="message" name="message" required></textarea></label>
        <button class="btn" type="submit">Send</button>
        <p class="status" id="form-status" role="status"></p>
      </form>
    </div>
  </section>
</main>
""")

print("built")
