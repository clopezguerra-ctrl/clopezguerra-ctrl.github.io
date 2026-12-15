#!/usr/bin/env python3
"""Builds the static HTML pages of the website.

The shared header, footer and photo credit live here once; each page's
content lives in the PAGES table below. Run `python3 build.py` after any
change and commit the regenerated .html files (GitHub Pages serves them as-is).
"""
from pathlib import Path
import hashlib

ROOT = Path(__file__).parent
# changes whenever the stylesheet changes, so browsers never keep an old copy
CSS_VERSION = hashlib.md5((ROOT / "assets/css/style.css").read_bytes()).hexdigest()[:8]
NAME = "Claudio López-Guerra"
SITE_DESC = ("Claudio López-Guerra is a political philosopher at the University of Richmond "
             "working on democratic theory, political ethics, and institutional design.")

NAV = [
    ("index.html", "Home"),
    ("research.html", "Research"),
    ("equal-subjection.html", "Equal Subjection"),
    ("teaching.html", "Teaching"),
    ("writing.html", "Public Writing"),
    ("contact.html", "Contact"),
]

OUP_ES = "https://global.oup.com/academic/product/equal-subjection-9780198981633"
OUP_DD = "https://global.oup.com/academic/product/democracy-and-disenfranchisement-9780198705789"
OPT = "https://global.oup.com/academic/content/series/o/oxford-political-theory-opt/?cc=us&lang=en&"
PPE_JOURNAL = "https://journals.sagepub.com/home/ppe"
CREDIT = "Photograph © Claudio López-Guerra"
DISCOUNT_CODE = "AUFLY30"


def discount(dark=False):
    cls = "promo dark" if dark else "promo"
    return (f'<p class="{cls}">Get <em>Equal Subjection</em> at a discount from Oxford University Press '
            f'with the code <code>{DISCOUNT_CODE}</code> '
            f'<button type="button" class="copy" data-code="{DISCOUNT_CODE}">Copy code</button></p>')


def head(title, desc=SITE_DESC):
    full = NAME if title == "Home" else f"{title} · {NAME}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta name="author" content="{NAME}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/portrait.jpg">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,300..600;1,6..72,300..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={CSS_VERSION}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(active):
    items = "\n".join(
        f'      <li><a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a></li>'
        for href, label in NAV)
    return f"""<header class="site-header">
  <div class="inner">
    <a class="brand" href="index.html">{NAME}</a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Main">
    <ul>
{items}
    </ul>
    </nav>
  </div>
</header>
"""


def band(img, title, color=False, position="center"):
    cls = "band color" if color else "band"
    return f"""<div class="{cls}">
  <img src="assets/img/{img}" alt="" style="object-position:{position}">
  <span class="credit">{CREDIT}</span>
  <div class="title"><h1>{title}</h1></div>
</div>
"""


FOOTER = f"""<div class="contact-sheet" aria-hidden="true">
  <img src="assets/img/thumb-fence.jpg" alt="" loading="lazy">
  <img src="assets/img/thumb-bricks.jpg" alt="" loading="lazy">
  <img src="assets/img/thumb-glass.jpg" alt="" loading="lazy">
  <img src="assets/img/thumb-cactus.jpg" alt="" loading="lazy">
</div>
<footer class="site-footer">
  <div class="inner">
    <p class="foot-copy">© 2026 {NAME} · University of Richmond</p>
    <p class="foot-mail"><a href="mailto:clopezgu@richmond.edu">clopezgu@richmond.edu</a></p>
  </div>
</footer>
<dialog class="lightbox" id="lightbox" aria-label="Enlarged image">
  <button class="close" type="button">Close ✕</button>
  <img src="" alt="">
</dialog>
<script>
  // photographs: no right-click or drag-to-save
  document.addEventListener('contextmenu', e => {{ if (e.target.closest('.band, .contact-sheet, .shelf, .hero .bg, .feature .bg')) e.preventDefault(); }});
  document.addEventListener('dragstart', e => {{ if (e.target.closest('.band, .contact-sheet, .shelf')) e.preventDefault(); }});
  // mobile menu
  const t = document.querySelector('.menu-toggle'), n = document.getElementById('nav');
  t.addEventListener('click', () => {{ const o = n.classList.toggle('open'); t.setAttribute('aria-expanded', o); }});
  // lightbox for book images
  const lb = document.getElementById('lightbox'), li = lb.querySelector('img');
  document.querySelectorAll('[data-full]').forEach(b => b.addEventListener('click', () => {{
    li.src = b.dataset.full; li.alt = b.querySelector('img').alt; lb.showModal();
  }}));
  lb.addEventListener('click', () => lb.close());
  // copy the discount code
  document.querySelectorAll('.copy').forEach(btn => btn.addEventListener('click', async () => {{
    try {{ await navigator.clipboard.writeText(btn.dataset.code); btn.textContent = 'Copied'; }}
    catch (e) {{ btn.textContent = 'Select the code to copy'; }}
    setTimeout(() => btn.textContent = 'Copy code', 2200);
  }}));
</script>
</body>
</html>
"""

# ------------------------------------------------------------------ pages

HOME = f"""<main id="main">
<section class="hero">
  <div class="bg" style="background-image:url('assets/img/photo-fence-blur.jpg')"></div>
  <div class="wrap grid">
    <div class="prose">
      <h1>Claudio <span style="white-space:nowrap">López-Guerra</span></h1>
      <p class="lede">I am a political philosopher at the University of Richmond in the United States.
      My work focuses on democratic theory, political ethics, and institutional design.</p>
      <p>I have published two monographs with Oxford University Press, the most recent one titled
      <a href="equal-subjection.html"><em>Equal Subjection: What Justice Demands of Political Leaders</em></a>.</p>
      <p>In 2027 I will join Avia Pasternack, Ryan Pevnick, and David Wiens as Co-Editor of
      <a href="{PPE_JOURNAL}"><em>Politics, Philosophy &amp; Economics</em></a>.</p>
      <p>Before joining the University of Richmond, I was <em>profesor-investigador</em> at CIDE in
      Mexico City, and held a Laurance S. Rockefeller Fellowship at Princeton’s University Center for
      Human Values (2015–16).</p>
      <p>My Ph.D. is from Columbia University in New York. You can find more details in my <a href="assets/docs/Lopez-Guerra_CV.pdf">CV</a>.</p>
    </div>
    <figure class="portrait-fig">
      <div class="portrait">
        <img src="assets/img/portrait.jpg" alt="Portrait of Claudio López-Guerra" width="900" height="900">
      </div>
      <figcaption>Photo by Christian Hommel: <a href="https://www.christianhommel.com">www.christianhommel.com</a></figcaption>
    </figure>
  </div>
</section>

<section class="feature">
  <div class="bg" style="background-image:url('assets/img/feature-glass.jpg')"></div>
  <div class="wrap grid">
    <a href="equal-subjection.html" class="cover"><img src="assets/img/equal-subjection-front.jpg" alt="Cover of Equal Subjection: What Justice Demands of Political Leaders" width="900" height="1358"></a>
    <div>
      <p class="eyebrow">New from Oxford University Press</p>
      <h2>Equal Subjection</h2>
      <p class="sub">What Justice Demands of Political Leaders</p>
      <p>Politicians like to claim that they are “in it together” or “in the same boat” with their subjects.
      In fact, they are not. Should they be? If so, in what way and to what extent? This book makes the case
      that justice requires high public officials to have much more skin in the game.</p>
      <div class="btns">
        <a class="btn solid" href="equal-subjection.html">About the book</a>
        <a class="btn ghost" href="{OUP_ES}">Oxford University Press ↗</a>
      </div>
      {discount(dark=True)}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap news">
    <div class="item">
      <p class="eyebrow">Research</p>
      <h3>Decision-making and decision-bearing</h3>
      <p>Who should have the right to vote, and should political leaders be required to bear the
      consequences of their own decisions? <a href="research.html">Read about my research →</a></p>
    </div>
    <div class="item">
      <p class="eyebrow">Editorship</p>
      <h3><em>Politics, Philosophy &amp; Economics</em></h3>
      <p>Co-Editor from 2027, with Avia Pasternack, Ryan Pevnick, and David Wiens.
      <a href="{PPE_JOURNAL}">Visit the journal →</a></p>
    </div>
    <div class="item">
      <p class="eyebrow">Teaching</p>
      <h3>The personal trainer model</h3>
      <p>Undergraduate courses in Political Science and PPEL at the University of Richmond.
      <a href="teaching.html">See courses →</a></p>
    </div>
  </div>
</section>
</main>
"""

RESEARCH = band("bookshelf.jpg", "Research", color=True, position="50% 50%") + f"""<main id="main">
<section class="section">
  <div class="wrap"><div class="prose">
    <p class="lede">I have focused on two fundamental questions in political philosophy. The first concerns
    decision-<em>making</em>: how should the right to vote for representatives be allocated? The second concerns
    decision-<em>bearing</em>. Politicians love to say that they are “in it together” with citizens, yet they
    typically escape the consequences of their own pitfalls in office. Should political leaders be required to
    have more skin in the game?</p>
    <p>My contributions to these questions have appeared as chapters in several edited volumes and as articles in
    journals such as
    <a href="https://doi.org/10.1111/papa.12101"><em>Philosophy &amp; Public Affairs</em></a>;
    <a href="https://doi.org/10.1111/j.1467-9760.2005.00221.x"><em>The Journal of Political Philosophy</em></a>;
    <a href="https://doi.org/10.1177/1470594X09372206"><em>Politics, Philosophy &amp; Economics</em></a>; and
    <a href="https://doi.org/10.5840/soctheorpract20123815"><em>Social Theory and Practice</em></a>.
    I have published two books with Oxford University Press, co-edited one with Cambridge University Press, and
    co-authored one in Spanish.</p>
  </div></div>
</section>

<section class="section" aria-labelledby="books">
  <div class="wrap">
    <p class="eyebrow" id="books">Books</p>

    <article class="book">
      <a class="cover" href="equal-subjection.html"><img src="assets/img/equal-subjection-front.jpg" alt="Cover of Equal Subjection" loading="lazy" width="900" height="1358"></a>
      <div class="prose">
        <h3>Equal Subjection: What Justice Demands of Political Leaders</h3>
        <p class="meta">Oxford University Press · <a href="{OPT}">Oxford Political Theory</a></p>
        <p>This is my latest book. I have dedicated a <a href="equal-subjection.html">section</a> of this website to it.</p>
        <div class="links"><a href="equal-subjection.html">About the book →</a><a href="{OUP_ES}">Publisher’s page ↗</a></div>
      </div>
    </article>

    <article class="book">
      <a class="cover" href="{OUP_DD}"><img src="assets/img/democracy-and-disenfranchisement.jpg" alt="Cover of Democracy and Disenfranchisement" loading="lazy" width="700" height="1057"></a>
      <div class="prose">
        <h3>Democracy and Disenfranchisement: The Morality of Electoral Exclusions</h3>
        <p class="meta">Oxford University Press, 2014</p>
        <p>This book defends a set of principles, called the Critical Suffrage Doctrine, that defy conventional
        beliefs about who ought to have the right to vote. In some realistic circumstances it is morally acceptable
        to adopt an alternative to universal suffrage—what I call the <em>enfranchisement lottery</em>—that would
        exclude the vast majority of sane adults for being largely uninformed. Thus, current controversies on the
        franchise are not about exploring the limits of a basic moral right. The Critical Suffrage Doctrine
        establishes that, in polities with universal suffrage, the blanket disenfranchisement of minors and the
        mentally impaired cannot be justified; that noncitizen residents should be allowed to vote; that excluding
        nonresident citizens is permissible; and that criminal offenders should not be disenfranchised.</p>
        <p class="small muted">Reviews appeared in:</p>
        <ul class="reviews">
          <li><a href="https://philpapers.org/rec/SAUBRD-2"><em>Political Theory</em></a></li>
          <li><a href="https://ndpr.nd.edu/reviews/democracy-and-disenfranchisement-the-morality-of-electoral-exclusions/"><em>Notre Dame Philosophical Reviews</em></a></li>
          <li><span>Social Theory and Practice</span></li>
          <li><span>Journal of Applied Philosophy</span></li>
          <li><a href="https://link.springer.com/article/10.1057/cpt.2015.53"><em>Contemporary Political Theory</em></a></li>
          <li><a href="https://open-journals.uni-tuebingen.de/ojs/index.php/igjr/article/view/725"><em>Intergenerational Justice Review</em></a></li>
          <li><a href="https://revistas.ucm.es/index.php/FOIN/article/view/50756"><em>Foro Interno</em></a></li>
          <li><a href="https://www.nexos.com.mx/el-juego-del-voto/"><em>Nexos</em></a></li>
        </ul>
        <p class="small">The podcast <em>New Books in Philosophy</em> dedicated an
        <a href="https://www.everand.com/podcast/418744850/Claudio-Lopez-Guerra-Democracy-and-Disenfranchisement-The-Morality-of-Electoral-Exclusions-Oxford-UP-2014-Modern-democracy-is-build-around-a-c">episode</a> to the book.</p>
        <div class="links"><a href="{OUP_DD}">Publisher’s page ↗</a></div>
      </div>
    </article>

    <article class="book">
      <a class="cover" href="https://www.cambridge.org/9781107065239" aria-label="Rationality, Democracy, and Justice at Cambridge University Press">
        <img src="assets/img/rationality-democracy-justice.jpg" alt="Cover of Rationality, Democracy, and Justice: The Legacy of Jon Elster" loading="lazy" width="429" height="648">
      </a>
      <div class="prose">
        <h3>Rationality, Democracy, and Justice: The Legacy of Jon Elster</h3>
        <p class="meta">Cambridge University Press, 2014 · Co-edited with Julia Maskivker</p>
        <p>This volume features studies in five topics in political and social theory connected to the work of
        Jon Elster: rationality and collective action, political and social norms, democracy and constitution
        making, transitional justice, and the explanation of social behavior. The book includes essays by Jon
        Elster, Diego Gambetta, Roberto Gargarella, Pablo Kalmanovitz, Daniel Little, Claudio López-Guerra,
        Gerry Mackie, Julia Maskivker, Claus Offe, Félix Ovejero, Pasquale Pasquino, John E. Roemer, and
        Cass R. Sunstein.</p>
        <div class="links"><a href="https://www.cambridge.org/9781107065239">Publisher’s page ↗</a></div>
      </div>
    </article>

    <article class="book">
      <a class="cover" href="https://www.polifemo.com/libros/por-que-leer-a-tocqueville-hoy-lectura-contemporanea-de-los-clasicos/300530/" aria-label="¿Por Qué Leer a Tocqueville Hoy?">
        <img src="assets/img/por-que-leer-a-tocqueville-hoy.jpg" alt="Cover of ¿Por qué leer a Tocqueville hoy?" loading="lazy" width="348" height="522">
      </a>
      <div class="prose">
        <h3 lang="es">¿Por Qué Leer a Tocqueville Hoy?</h3>
        <p class="meta">Fontamara/Montaber, 2024, 3rd edition · Co-authored with Roberto Breña and Jesús Silva-Herzog Márquez</p>
        <p>This short book in Spanish focuses on one question: Why read Tocqueville today? I argue that
        Tocqueville has valuable lessons to teach to those who are interested in the normative study of concrete
        political institutions—what Dennis Thompson calls “institutional political theory,” or what Jeremy
        Waldron calls “political political theory.”</p>
      </div>
    </article>
  </div>
</section>

<section class="section" aria-labelledby="articles">
  <div class="wrap">
    <p class="eyebrow" id="articles">Selected articles</p>
    <ul class="pubs">
      <li><span class="yr">2020</span><div><div class="ttl"><a href="https://www.law.georgetown.edu/public-policy-journal/in-print/volume-18-special-issue-2020/democrats-epistocrats-and-the-enfranchisement-lottery/">Democrats, Epistocrats, and the Enfranchisement Lottery</a></div><div class="ven"><em>Georgetown Journal of Law &amp; Public Policy</em> 18, special issue</div></div></li>
      <li><span class="yr">2017</span><div><div class="ttl"><a href="https://doi.org/10.1111/papa.12101">Equal Subjects</a></div><div class="ven"><em>Philosophy &amp; Public Affairs</em> 45 (4): 321–355</div></div></li>
      <li><span class="yr">2012</span><div><div class="ttl"><a href="https://doi.org/10.5840/soctheorpract20123815">Enfranchising Minors and the Mentally Impaired</a></div><div class="ven"><em>Social Theory and Practice</em> 38 (1): 115–138</div></div></li>
      <li><span class="yr">2011</span><div><div class="ttl"><a href="https://doi.org/10.1177/1470594X09372206">The Enfranchisement Lottery</a></div><div class="ven"><em>Politics, Philosophy &amp; Economics</em> 10 (2): 211–233</div></div></li>
      <li><span class="yr">2005</span><div><div class="ttl"><a href="https://doi.org/10.1111/j.1467-9760.2005.00221.x">Should Expatriates Vote?</a></div><div class="ven"><em>The Journal of Political Philosophy</em> 13 (2): 216–234</div></div></li>
    </ul>
  </div>
</section>
</main>
"""

CHAPTERS = [
    ("Equality", "This chapter clarifies the nature and significance of the problem that the book seeks to solve. It also explains the content and appeal of the proposed solution."),
    ("Institutions", "If a society were to realize equal subjection, what would its institutions look like? This chapter lays the groundwork for a proper response to this question. The answers offered here are ecumenical. Rather than a detailed blueprint to realize equal subjection, the chapter focuses on its general requirements and flags the central tasks to be confronted in any exercise of institutional design."),
    ("Alignment", "This chapter argues that justice requires equal subjection on instrumental grounds. The interests of rulers and subjects must be aligned for political power to be exercised properly. Representative democracy promised to do this by holding public officials accountable at the polls. For well-known reasons, however, this mechanism is flawed. This chapter contends that equal subjection, by requiring rulers to directly internalize the consequences of their decisions, would achieve an effective form of built-in accountability. Equal subjection represents a novel, promising solution to the principal-agent problem in politics."),
    ("Fairness", "Even under perfectly designed political institutions, public officials will often, if not most of the time, exercise power in wrongful ways. In light of this fact, this chapter argues that fairness requires equal subjection. Political institutions are unfair if they allow public officials to evade the costs of decisions they make in violation of their duties. And equal subjection is necessary, this chapter claims, to properly ensure that rulers internalize those costs."),
    ("Standing", "This chapter continues the defense of equal subjection. It advances two central claims. The first is that the ideal of a society of equals, or relational equality, is important and requires the realization of equal subjection. The second claim is that, contrary to what most democratic theorists believe, democratic institutions are not necessary for achieving relational equality."),
    ("Reason-Giving", "Public officials not only have a duty to act in justified ways, but also to provide adequate reasons to show that they are indeed acting in such ways. This chapter argues that rulers cannot fulfill this duty unless they become equal subjects. By casting their lot with the ruled as equal subjection requires, public officials would engage in a non-discursive form of reason-giving that is necessary to comply with the duty of public justification."),
]

chapters_html = "\n".join(
    f'      <li><span class="num">CHAPTER {i}</span><h3>{t}</h3><p>{d}</p></li>'
    for i, (t, d) in enumerate(CHAPTERS, 1))

GALLERY = [
    ("equal-subjection-front.jpg", "Front cover of Equal Subjection", "Front cover"),
    ("equal-subjection-back.jpg", "Back cover of Equal Subjection, with the book description", "Back cover"),
    ("toc-1.jpg", "Table of contents, chapters 1 to 5", "Contents, i"),
    ("toc-2.jpg", "Table of contents, chapter 6 to index", "Contents, ii"),
]
gallery_html = "\n".join(
    f'    <figure><button type="button" data-full="assets/img/{f}"><img src="assets/img/{f}" alt="{a}" loading="lazy"></button><figcaption>{c}</figcaption></figure>'
    for f, a, c in GALLERY)

EQUAL = band("band-glass.jpg", "<em>Equal Subjection</em>", color=True) + f"""<main id="main">
<section class="section">
  <div class="wrap es-intro">
    <div class="prose">
      <p class="eyebrow">What Justice Demands of Political Leaders · Oxford University Press</p>
      <p class="lede">What, if anything, does justice require of political leaders in terms of experiencing or
      internalizing the consequences of their own decisions? This is the problem of decision-<em>bearing</em>
      justice, which political philosophers, focused on the problem of decision-<em>making</em> justice, have
      overlooked.</p>
      <p>The thesis of the book is that justice requires high public officials to have much more skin in the game.
      Specifically, it demands the realization of a novel kind of political equality—equal subjection. Under equal
      subjection, those who have ruled would become full and equal participants in the political community as users
      of the goods and services that constitute the reason for the existence of governments. Mere “equality under
      the law” falls short of the requirements of justice.</p>
      <p>The book contributes to the search for innovations to improve the performance of governments. It expands
      the menu of solutions to current political problems, such as the crisis of democracy.</p>
      <p><em>Equal Subjection</em> is the most recent addition to the <a href="{OPT}">Oxford Political Theory</a>
      series, edited by Will Kymlicka and David Miller.</p>
      <figure class="shelf">
        <img src="assets/img/bookshelf.jpg" alt="Equal Subjection on a shelf among other books in the Oxford Political Theory series" width="1600" height="534" loading="lazy">
      </figure>
      <p class="callout">A forthcoming episode of the podcast
      <a href="https://podcasts.apple.com/us/podcast/friction/id1872543472">Friction Philosophy</a>
      will be dedicated to <em>Equal Subjection</em>.</p>
      <div class="btns"><a class="btn ink" href="{OUP_ES}">Order from Oxford University Press ↗</a></div>
      {discount()}
    </div>
    <div class="front has-credit">
      <button type="button" data-full="assets/img/equal-subjection-front.jpg" style="all:unset;cursor:zoom-in;display:block">
        <img src="assets/img/equal-subjection-front.jpg" alt="Front cover of Equal Subjection: What Justice Demands of Political Leaders" width="900" height="1358">
      </button>
      <p class="small muted" style="margin-top:.8rem">Cover photograph by the author.</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="look">
  <div class="wrap">
    <p class="eyebrow" id="look">Look inside · click to enlarge</p>
    <div class="gallery">
{gallery_html}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="overview">
  <div class="wrap">
    <h2 id="overview">Here is an overview of the chapters.</h2>
    <ol class="chapters">
{chapters_html}
    </ol>
  </div>
</section>
</main>
"""

TEACHING = band("band-cactus.jpg", "Teaching") + """<main id="main">
<section class="section">
  <div class="wrap"><div class="prose">
    <p class="lede">I teach undergraduate courses at the University of Richmond for the Political Science and PPEL
    (Philosophy, Politics, Economics, and Law) programs.</p>
    <p>Learning <em>about</em> political philosophy is not the same as learning <em>to do</em> political philosophy.
    My primary goal as a teacher is to help my students do both. I encourage them to think of me as a personal
    trainer—of their minds. My job is to challenge and motivate them to become more rigorous, critical thinkers.
    Getting fit, both physically and intellectually, requires stepping out of our comfort zones. To that end, I
    treat the classroom as a laboratory of ideas: we run experiments, we make mistakes, and we learn from the
    process. This often involves tackling the most divisive political issues of our time, which I believe can be
    discussed in an open, honest, and civil way, giving every viewpoint a fair, respectful hearing.</p>
    <p>Here are descriptions of some of the courses I teach. The syllabi are available upon
    <a href="mailto:clopezgu@richmond.edu?subject=Syllabus%20request">request</a>.</p>
  </div></div>
</section>
<section class="section">
  <div class="wrap"><div class="prose">
    <article class="course">
      <span class="code">PPEL 262</span>
      <h3>Law and Social Order: Property Rights</h3>
      <p>PPEL 262 is one of the core courses of the PPEL program at the University of Richmond. Its purpose is to
      apply the program’s distinctive interdisciplinary framework to the analysis of a particular area of law. This
      specific version of the course focuses on property rights. Property is a legal institution. Is it also a
      natural right? If so, what are the moral foundations of this right? What are its limits? How is the right to
      property related to other rights? What is the relationship between property rights and social justice? Is
      taxation theft? Do we have full ownership rights over our bodies? Can patents be justified on the basis of a
      right to intellectual property? Is the right to bequeath or inherit property more limited than the right to
      use property in other ways? These are some of the questions explored in this course.</p>
    </article>
    <article class="course">
      <span class="code">PLSC 400 · Senior Seminar</span>
      <h3>Reimagining Political Institutions</h3>
      <p>Political institutions can and sometimes should be revised, reimagined, and redesigned. At the time of
      their creation or adoption, a certain institutional framework might have been the right option given the
      circumstances. But circumstances change, and so does our capacity to imagine and conceive better
      alternatives. The predominant political institutions in our world, both at the national and international
      levels, seem to be malfunctioning. What should we do about this? How can our institutions be improved to
      solve old and new political problems? The goal of this course is to provide an opportunity for students to
      think creatively and carefully about these questions. Combining the insights of empirical political science
      and normative political theory, scholars have recently proposed interesting institutional innovations. The
      purpose of this class is to examine them critically.</p>
    </article>
  </div></div>
</section>
</main>
"""

WRITING = band("band-bricks.jpg", "Public Writing") + """<main id="main">
<section class="section">
  <div class="wrap"><div class="prose">
    <p class="lede">I occasionally write op-eds and essays for newspapers and magazines. This work has appeared in
    venues such as <em>La Diaria</em>, <em>Nexos</em>, <em>Reforma</em>, <em>The Guardian</em>, and
    <em>The Hill</em>. My research has also been mentioned in the
    <a href="https://www.nytimes.com/2016/04/25/opinion/should-everybody-vote.html"><em>New York Times</em></a>
    and in the
    <a href="https://insurancenewsnet.com/oarticle/williams-democracy-is-under-assault-and-not-just-in-ukraine-we-need-to-stand-our-ground-here"><em>Richmond Times-Dispatch</em></a>.</p>
  </div></div>
</section>
</main>
"""

CONTACT = band("band-contact.jpg", "Contact") + f"""<main id="main">
<section class="section">
  <div class="wrap contact-grid">
    <div>
      <p class="eyebrow">Office</p>
      <address>
        Claudio López-Guerra<br>
        202 Weinstein Hall<br>
        231 Richmond Way<br>
        University of Richmond, VA 23173<br>
        <a href="mailto:clopezgu@richmond.edu">clopezgu@richmond.edu</a>
      </address>
    </div>
    <div>
      <p class="eyebrow">Elsewhere</p>
      <ul class="elsewhere">
        <li><a href="https://ppel.richmond.edu/faculty/index.html"><span>University of Richmond PPEL Faculty</span><span>↗</span></a></li>
        <li><a href="https://scholar.google.ca/citations?user=FoIkAd0AAAAJ&amp;hl=en"><span>Google Scholar</span><span>↗</span></a></li>
      </ul>
    </div>
  </div>
</section>
</main>
"""

PAGES = [
    ("index.html", "Home", "", HOME),
    ("research.html", "Research", "", RESEARCH),
    ("equal-subjection.html", "Equal Subjection",
     "Equal Subjection: What Justice Demands of Political Leaders (Oxford Political Theory), by Claudio López-Guerra.", EQUAL),
    ("teaching.html", "Teaching", "", TEACHING),
    ("writing.html", "Public Writing", "", WRITING),
    ("contact.html", "Contact", "", CONTACT),
]

if __name__ == "__main__":
    for fname, title, desc, body in PAGES:
        html = head(title, desc or SITE_DESC) + header(fname) + body + FOOTER
        (ROOT / fname).write_text(html, encoding="utf-8")
        print("wrote", fname)
