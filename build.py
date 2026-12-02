#!/usr/bin/env python3
"""Builds the static CGSC site. Run: python3 build.py  (writes *.html next to this file)."""
import os
ROOT=os.path.dirname(os.path.abspath(__file__))
REGENA="https://regena-systems.com/"
CGSC_EMAIL="bamadei@gmail.com"
PETER_EMAIL="peter.Nzabanita@gmail.com"

def ic(name):
    P={"compass":'<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
       "layers":'<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
       "people":'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
       "chart":'<path d="M3 3v18h18"/><path d="m7 14 3-3 3 3 5-6"/>',
       "shield":'<path d="M12 3 4 6v6c0 5 3.4 8.5 8 9 4.6-.5 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
       "book":'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M20 17v4H6.5A2.5 2.5 0 0 1 4 19.5"/>',
       "leaf":'<path d="M12 22V12"/><path d="M12 12c0-4 2-7 6-8 0 4-2 7-6 8z"/><path d="M12 14c0-3-2-5-6-6 0 3 2 5 6 6z"/>',
       "heart":'<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.6 1-1a5.5 5.5 0 0 0 0-7.8z"/>',
       "globe":'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
       "scale":'<path d="M12 3v18M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/>',
       "link":'<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
       "eye":'<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
       "mail":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
       "phone":'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 10a16 16 0 0 0 6 6l1.4-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
       "pin":'<path d="M12 21s-7-6.2-7-11a7 7 0 1 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>'}
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'

MARK='<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#123D2A"/><circle cx="16" cy="20" r="8.5" fill="none" stroke="#F0A15F" stroke-width="2"/><circle cx="24" cy="20" r="8.5" fill="none" stroke="#fff" stroke-width="2"/></svg>'
RINGS='<svg class="rings" viewBox="0 0 400 400" fill="none" stroke="#fff" stroke-width="1" aria-hidden="true"><circle cx="200" cy="200" r="60"/><circle cx="200" cy="200" r="100"/><circle cx="200" cy="200" r="140"/><circle cx="200" cy="200" r="180"/><circle cx="200" cy="200" r="220"/></svg>'

FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,500;0,8..60,600;1,8..60,500&display=swap" rel="stylesheet">'

def header(cur):
    about_active=' active' if cur in ('about.html','approach.html','partnership.html') else ''
    return f'''<a class="sr" href="#main">Skip to content</a>
<header class="top"><div class="wrap in">
<a class="brand" href="index.html" aria-label="Common Ground Solutions Center, home">{MARK}<span><b>Common Ground</b><span>Solutions Center</span></span></a>
<nav class="main" id="main-nav" aria-label="Primary">
<a href="index.html"{" aria-current=page" if cur=='index.html' else ""}>Home</a>
<details class="nav-drop{about_active}"><summary>About</summary><div class="nav-menu">
<a href="about.html"{" aria-current=page" if cur=='about.html' else ""}>About CGSC</a>
<a href="about.html#leadership">Leadership</a>
<a href="approach.html"{" aria-current=page" if cur=='approach.html' else ""}>Our approach</a>
<a href="partnership.html"{" aria-current=page" if cur=='partnership.html' else ""}>CGSC &amp; Regena</a>
<a href="{REGENA}" target="_blank" rel="noopener">Visit Regena Systems</a>
</div></details>
<a href="services.html"{" aria-current=page" if cur=='services.html' else ""}>Services</a>
<a class="btn btn-gold contact-btn" href="contact.html#enquire"{" aria-current=page" if cur=='contact.html' else ""}>Contact</a>
</nav>
<button class="menu-btn" id="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="main-nav"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div></header>'''

def footer():
    return f'''<footer class="foot"><div class="wrap"><div class="cols">
<div><a class="brand" href="index.html">{MARK}<span><b>Common Ground</b><span>Solutions Center</span></span></a>
<p style="margin-top:20px;max-width:320px;font-size:.93rem">Systems thinking, community engineering, and the discipline to stay until what we build is still working.</p></div>
<div><h4>Explore</h4><a href="about.html">About</a><a href="approach.html">Approach</a><a href="services.html">Services</a><a href="partnership.html">Partnership</a></div>
<div><h4>Engage</h4><a href="contact.html#enquire">Work with us</a><a href="contact.html">Contact</a><a href="{REGENA}" target="_blank" rel="noopener">Regena Systems Africa</a></div>
<div><h4>Contact</h4><a href="mailto:{CGSC_EMAIL}">{CGSC_EMAIL}</a><a href="tel:+13039298167">+1 303-9298167</a><a href="mailto:{PETER_EMAIL}">{PETER_EMAIL}</a><a href="tel:+256784290258">+256-784290258</a></div>
</div>
<p class="legal">&copy; 2026 Common Ground Solutions Center, LLC &middot; United States. In partnership with <a href="{REGENA}" target="_blank" rel="noopener">Regena Systems Africa Ltd</a> (Uganda), a separate company. CGSC does not build, install or operate infrastructure; delivery in Africa is by Regena under separate contracts.</p></div></footer>'''

def page(fname,title,desc,body,hero=""):
    html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<meta name="theme-color" content="#123D2A">{FONTS}<link rel="stylesheet" href="assets/styles.css?v=20261202-4"></head>
<body>{header(fname)}<main id="main">{hero}{body}</main>{footer()}<script src="assets/site.js?v=20261202-4"></script></body></html>'''
    open(os.path.join(ROOT,fname),"w").write(html)

def phero(eb,h,lead):
    return f'<section class="page-hero"><div class="wrap"><p class="eyebrow">{eb}</p><h1>{h}</h1><p class="lead">{lead}</p></div></section>'
def head(eb,h,lead=""):
    return f'<div class="sec-head rv"><p class="eyebrow">{eb}</p><h2>{h}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'
def card(i,t,d,cls=""):
    return f'<div class="card rv {cls}"><div class="ico">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>'
def cta(h,p,btns):
    return f'<section class="sec tight"><div class="wrap"><div class="band-cta rv"><div><h2>{h}</h2><p>{p}</p></div><div class="cta-row" style="margin:0">{btns}</div></div></div></section>'
WORK='<a class="btn btn-gold" href="contact.html#enquire">Work with us</a>'
ALSO='<a class="btn btn-line" href="partnership.html">The partnership</a>'

STAGES=[("Defining the situation space","Pre-appraisal; project identification and initiation"),
("Defining the community baseline","Community appraisal, participatory action research, data analysis"),
("Defining the problem space","Identify key issues and formulate project hypotheses"),
("Understanding landscape dynamics","Identify root causes, impacts, and relationships"),
("Modeling landscape dynamics","Reproduce scenarios and underlying structures"),
("Exploring alternative scenarios","Rank and select intervention scenarios"),
("Decisions &amp; theory of change","Leverage hypotheses and impact; building blocks"),
("Intervention strategy &amp; operation","Planning/design, logical framework, M&amp;E, scaling"),
("Implementation &amp; exit strategy","Deliver the intervention and plan the handover"),
("Reflective practice on action","Learn from what happened and feed it forward")]

def step(n,t,d): return f'<div class="step rv"><div class="num">{n:02d}</div><h3>{t}</h3><p>{d}</p></div>'

# ---------------- HOME
def home():
    hero=f'''<section class="hero">{RINGS}<div class="wrap">
<p class="hero-kicker">Common Ground Solutions Center</p>
<h1><em>Transformative</em>, <em>Systemic</em>, and <em>Compassionate</em> Solutions for Development and Peace</h1>
<div class="cta-row"><a class="btn btn-gold" href="approach.html">Our approach</a><a class="btn btn-line" href="#why">Learn more</a></div>
<div class="partner-strip"><span>In partnership with</span><a href="{REGENA}" target="_blank" rel="noopener">Regena Systems Africa Ltd</a><span class="sep">|</span><strong>CGSC models it. Regena proves it.</strong></div>
</div></section>'''
    b=f'''<section class="sec" id="why"><div class="wrap why-layout">
<div class="section-intro rv"><h2>A System-Based Approach</h2><p class="lead">CGSC and Regena Systems Africa Ltd employ a systems-aware methodology to help decision-makers and practitioners develop scenarios for community development at the community scale. We use system dynamics tools and transdisciplinary collaboration to model complex problems and identify leverage points for long-term synergistic impact.</p></div>
<figure class="system-graphic rv"><img src="assets/cgsc-system-graphic.png" alt="Human development, human security and peacebuilding combine to create resilient communities"></figure>
</div></section>

<section class="mission-band"><div class="wrap mission-grid">
<div class="rv"><h2 class="mission-title">Our mission</h2></div>
<div class="rv"><p class="mission-copy">To help communities, governments and allies co-create integrated solutions that are defined, owned and led locally—and still working when anyone checks back.</p>
<ul class="mission-points"><li>Community-defined</li><li>Locally owned</li><li>Built to last</li></ul>
<a class="link light-link" href="about.html">Our purpose and leadership &rarr;</a></div>
</div></section>

<section class="sec" id="four-rs"><div class="wrap">
<div class="section-intro rv"><h2>The 4Rs Approach</h2><p class="lead">Our framework for integrated, community-led development and peacebuilding.</p></div>
<ol class="four-r rv">
<li><span>R1</span><div><h3>The right solutions</h3><p>Designed with clarity of purpose and minimum adverse impact on people and ecosystems.</p></div></li>
<li><span>R2</span><div><h3>Rightly done</h3><p>Co-created with communities in ways that honor their knowledge, culture, and lived experience.</p></div></li>
<li><span>R3</span><div><h3>For the right reasons</h3><p>Driven by ethical intent and grounded in long-term thinking, not short-term expediency.</p></div></li>
<li><span>R4</span><div><h3>With the right mindset</h3><p>Based on the right mindset and respectful of context and scale.</p></div></li>
</ol></div></section>

<section class="sec alt"><div class="wrap method-layout">
<div class="rv"><h2>Listen. Model. Learn.</h2><p class="lead" style="margin-top:18px">We combine local knowledge with systems tools, then adapt as evidence emerges.</p><p style="margin-top:24px"><a class="link" href="approach.html">Explore our full approach &rarr;</a></p></div>
<ol class="method-flow rv"><li><span>1</span><div><h3>Listen</h3><p>Start with people, priorities and place.</p></div></li><li><span>2</span><div><h3>Model</h3><p>Make relationships and leverage points visible.</p></div></li><li><span>3</span><div><h3>Learn</h3><p>Measure, adapt and strengthen ownership.</p></div></li></ol>
</div></section>

<section class="sec"><div class="wrap">
<div class="section-intro rv"><h2>Support from first diagnosis to lasting results.</h2></div>
<div class="grid g4 service-cards">{card("compass","Strategic Design &amp; Planning","Community diagnostics, participatory assessment, and feasibility studies designed to identify leverage points for long-term synergistic impact.")}{card("chart","Modeling &amp; Analytics","System dynamics modeling, nexus mapping, and resilience forecasting tools to support data-driven decision-making and future-proof development.")}{card("layers","Project Implementation","Full-cycle project design, management, and adaptive learning to ensure technical excellence and community ownership throughout the project lifecycle.")}{card("book","Capacity Building &amp; Education","Custom training programs and professional education in systems thinking and peace-sustainability leadership for governments and communities.")}</div>
</div></section>

<section class="sec partnership-home"><div class="wrap">
<div class="section-intro rv"><h2>CGSC models it. Regena proves it.</h2><p class="lead">One systems practice, with clear roles on each side.</p></div>
<div class="partnership-flow rv">
<div><span>United States</span><h3>Common Ground Solutions Center</h3><p>Diagnostics, strategy, peacebuilding and capacity development.</p></div>
<div class="partnership-arrow" aria-hidden="true">&#8594;</div>
<div><span>Uganda</span><h3><a href="{REGENA}" target="_blank" rel="noopener">Regena Systems Africa</a></h3><p>Engineering, delivery, operation and measured field performance.</p></div>
</div><p style="margin-top:32px" class="rv"><a class="link light-link" href="partnership.html">How the partnership works &rarr;</a></p>
</div></section>
'''+cta("Turn complexity into a practical way forward","Tell us about the challenge, the community and the partners involved.",WORK+ALSO)
    page("index.html","Common Ground Solutions Center | Transformative, systemic and compassionate solutions","Systems thinking, community engineering and locally owned solutions for development and peace.",b,hero)

# ---------------- ABOUT
def about():
    b=f'''<section class="sec"><div class="wrap split">
<div class="rv"><p class="eyebrow">Mission</p><h2 style="margin-top:12px">Community-defined, community-owned, built to last</h2></div>
<div class="rv"><p class="lead">To help communities, governments and allied organisations co-create integrated, participatory, systems-aware solutions to complex development and peacebuilding challenges, defined, owned and led by the communities themselves, and built to still be working when anyone checks back.</p></div></div></section>
<section class="sec alt"><div class="wrap split">
<div class="rv"><p class="eyebrow">Vision: the next 15 years</p><h2 style="margin-top:12px">A world where communities lead</h2></div>
<div class="rv"><p class="lead">A world where communities are resilient, resourceful and just, able to address internal and external challenges through collective intelligence, long-term vision and regenerative systems. Development that is not imposed from outside, but emerges from within.</p></div></div></section>

<section class="sec"><div class="wrap">
{head("Vision in practice","Communities with the capacity to lead")}
<div class="grid g3">{card("compass","Solve their challenges","Diagnose and resolve problems using local knowledge and collective intelligence.")}{card("leaf","Sustain livelihoods","Secure well-being for current and future generations.")}{card("shield","Adapt to risk","Absorb and respond to ecological and political shocks.")}{card("heart","Cultivate peace","Build shared purpose and social cohesion from within.")}{card("globe","Live in harmony","Balance the needs of people and planet over the long term.")}</div>
</div></section>

<section class="sec mist"><div class="wrap">
{head("Operating principles","The 4Rs: what makes a solution succeed")}
<div class="grid g4">
<div class="card rv"><span class="num">R1</span><h3 style="margin-top:12px">The right ones</h3><p>Designed with clarity of purpose and minimum adverse impact on people and ecosystems.</p></div>
<div class="card rv"><span class="num">R2</span><h3 style="margin-top:12px">Rightly done</h3><p>Co-created with communities in ways that honour their knowledge, culture and lived experience.</p></div>
<div class="card rv"><span class="num">R3</span><h3 style="margin-top:12px">For the right reasons</h3><p>Driven by ethical intent and long-term thinking, not short-term expediency.</p></div>
<div class="card rv"><span class="num">R4</span><h3 style="margin-top:12px">With the right mindset</h3><p>Respectful of context and scale, and of what each community actually needs.</p></div></div>
</div></section>

<section class="sec"><div class="wrap split">
<div class="rv"><p class="eyebrow">Solution characteristics</p><h2 style="margin-top:12px">What our solutions look like in practice</h2><p class="lead" style="margin-top:16px">Continuous engagement among community members, governments, and outsiders is the thread running through all of these.</p></div>
<ul class="checks rv">
<li><strong>The 5Ps, integrated.</strong> People, planet, prosperity, partnership, and peace are built into every community project.</li>
<li><strong>Explicit about trade-offs.</strong> Benefits and costs of each decision are surfaced, not buried.</li>
<li><strong>Adaptive by design.</strong> Practical, inclusive, reflective, systemic, scalable, and context-specific.</li>
<li><strong>Complete in scope.</strong> We address the what, why, who, where, when, and how of every project.</li>
<li><strong>Rooted in local decision-making.</strong> We work with a community&rsquo;s own cultural and practical models of choosing.</li>
<li><strong>Grounded in human rights.</strong> Empathy, compassion, and core human rights guide the work throughout.</li></ul></div></section>

<section class="sec alt" id="leadership"><div class="wrap">
{head("Leadership","Led by practitioners with two decades in engineering for development")}
<div class="grid g2 leadership-grid">
<article class="person-card rv"><img class="person-photo" src="assets/bernard-amadei.jpg" alt="Dr. Bernard Amadei"><div class="person-content"><h3>Dr. Bernard Amadei</h3><span class="pill">Co-Founder and Co-CEO</span><div class="bio" id="bernard-bio" data-expanded="false"><p><span class="bio-preview">Dr. Bernard Amadei is a Distinguished Emeritus Professor of Civil Engineering at the <strong>University of Colorado Boulder</strong>, where he founded the <strong>Mortenson Center in Global Engineering</strong>. A <strong>University of California, Berkeley</strong> graduate, he earned his Ph.D. in 1982 and has dedicated his career to community development and global engineering challenges.</span><span class="bio-rest"> His work connects engineering, systems thinking, human development and peacebuilding. He is the founding president of <strong>Engineers Without Borders-USA</strong> and co-founder of the <strong>EWB International Network</strong>. Dr. Amadei is a member of the <strong>US National Academy of Engineering</strong> and the <strong>National Academy of Construction</strong>. He is also a Senior Ashoka Fellow and an ASEE Hall of Fame inductee. His contributions have been recognised through seven honorary doctorates and the <strong>2026 ACEC Award of Merit</strong>.</span></p><p class="bio-rest">He served as a US Science Envoy to Pakistan and Nepal and is the author of <em>Engineering for Peace and Diplomacy</em> (2025), with <em>Engineering With Soul</em> forthcoming in 2027.</p></div><button class="bio-toggle" type="button" aria-expanded="false" aria-controls="bernard-bio">Read more</button></div></article>
<article class="person-card rv"><img class="person-photo" src="assets/peter-nzabanita.png" alt="Peter S. Nzabanita"><div class="person-content"><h3>Peter S. Nzabanita</h3><span class="pill">Co-Founder and Co-CEO</span><div class="bio" id="peter-bio" data-expanded="false"><p><span class="bio-preview">Peter S. Nzabanita is a Ugandan civil engineer and development expert with more than 20 years of experience in water, sanitation and sustainable infrastructure across East Africa. His leadership roles with <strong>World Vision</strong>, <strong>IOM</strong> and <strong>Engineers Without Borders</strong> have focused on community-led development, resilient services and locally owned solutions.</span><span class="bio-rest"> He is a co-founder and former Executive Director of <strong>Engineers Without Borders East Africa</strong> and served on the <strong>EWB International Board of Directors</strong> for the 2024&ndash;2026 term. Peter is also the Founder and Managing Director of <strong>Regena Systems Africa Ltd</strong>, where he leads project delivery, including the Nakifuuma site.</span></p><p class="bio-rest">His work focuses on locally owned infrastructure, circular economy practices, resilient food systems and renewable energy, with an emphasis on solutions that communities can sustain and manage over time.</p></div><button class="bio-toggle" type="button" aria-expanded="false" aria-controls="peter-bio">Read more</button></div></article>
</div>
</div></section>
'''+cta("Do development differently","Tell us about the community, the challenge and the partners involved.",WORK+'<a class="btn btn-line" href="approach.html">Our approach</a>')
    page("about.html","About | Common Ground Solutions Center","Mission, vision, the 4Rs and the leadership behind Common Ground Solutions Center.",b,phero("About us","Progress emerges from within communities","A mission-driven consultancy and capacity-building platform for systems-aware, community-led development."))

# ---------------- APPROACH
def approach():
    ph=lambda title,rng: f'<div class="phase"><h3>{title}</h3><div class="grid g{len(rng)}">'+"".join(step(i,*STAGES[i-1]) for i in rng)+'</div></div>'
    stake='''<svg class="stake rv" viewBox="0 0 560 480" role="img" aria-label="Development projects sit at the intersection of governments (top-down), community (bottom-up) and outsiders">
<polygon points="280,60 90,410 470,410" fill="#EEF2F5" stroke="#C9D2DB" stroke-width="2"/>
<circle cx="280" cy="62" r="58" fill="#0E2238"/><text x="280" y="58" text-anchor="middle" fill="#fff" font-size="14" font-weight="700">Governments</text><text x="280" y="78" text-anchor="middle" fill="#E3C170" font-size="12">(G)</text>
<circle cx="90" cy="410" r="58" fill="#1E6B73"/><text x="90" y="406" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">Community</text><text x="90" y="426" text-anchor="middle" fill="#fff" font-size="12">(C)</text>
<circle cx="470" cy="410" r="58" fill="#B98B2E"/><text x="470" y="406" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">Outsiders</text><text x="470" y="426" text-anchor="middle" fill="#fff" font-size="12">(O)</text>
<text x="280" y="268" text-anchor="middle" fill="#0E2238" font-size="17" font-weight="700" font-family="Source Serif 4,Georgia,serif">Development</text><text x="280" y="290" text-anchor="middle" fill="#0E2238" font-size="17" font-weight="700" font-family="Source Serif 4,Georgia,serif">projects</text>
<text x="132" y="215" fill="#4F5D6B" font-size="12" transform="rotate(-60 132 215)">Top-down</text>
<text x="395" y="140" fill="#4F5D6B" font-size="12" transform="rotate(60 395 140)">Support</text>
<text x="280" y="474" text-anchor="middle" fill="#4F5D6B" font-size="12">Bottom-up</text></svg>'''
    b=f'''<section class="sec"><div class="wrap">
{head("How we work","Peace, sustainability, and climate security are inseparable")}
<div class="grid g3">
<div class="card rv"><span class="pill">A sustainable community</span><p style="margin-top:12px">must be peaceful and climate-resilient.</p></div>
<div class="card rv"><span class="pill">A peaceful community</span><p style="margin-top:12px">must promote environmental stewardship and social inclusion.</p></div>
<div class="card rv"><span class="pill">A climate-secure community</span><p style="margin-top:12px">must be geopolitically stable and committed to sustainable development.</p></div></div>
<div class="grid g2" style="margin-top:40px"><p class="lead rv">We use system dynamics tools, transdisciplinary collaboration, and adaptive management to help stakeholders model complex problems, explore feedback loops, and identify leverage points for long-term synergistic impact.</p><p class="lead rv">Community development is both a technical and a moral undertaking. We value empathy, compassion, and shared governance as much as infrastructure, data, or finance.</p></div>
</div></section>

<section class="sec alt"><div class="wrap split">
<div class="rv"><p class="eyebrow">How solutions get owned</p><h2 style="margin-top:12px">Three stakeholder groups, one continuous conversation</h2><p class="lead" style="margin-top:16px">Tailored solutions, community ownership, commitment, and long-term benefit come from sustained collaboration among all three groups. Continuous engagement is what turns a project into a community&rsquo;s own.</p>
<ul class="checks" style="margin-top:24px"><li><strong>Governments (G):</strong> top-down.</li><li><strong>Community (C):</strong> bottom-up.</li><li><strong>Outsiders (O):</strong> NGOs, donors, industry, diaspora, professional organizations.</li></ul></div>
<div>{stake}</div></div></section>

<section class="sec" id="method"><div class="wrap">
{head("Methodology","A ten-stage, systems-aware process","Used to help decision-makers and practitioners develop community-scale development scenarios. Later stages feed back into earlier ones as understanding deepens.")}
{ph("Understand the situation",range(1,5))}{ph("Model and explore",range(5,8))}{ph("Design, deliver and learn",range(8,11))}
</div></section>
'''+cta("See the method at work","The method is CGSC&rsquo;s. The building and the proof are Regena&rsquo;s.",WORK+'<a class="btn btn-line" href="partnership.html">The partnership</a>')
    page("approach.html","Approach | Common Ground Solutions Center","A ten-stage, systems-aware method that treats peace, sustainability and climate security as inseparable.",b,phero("Approach","Systems thinking, in service of communities","How CGSC helps stakeholders model complex problems, explore feedback loops and find the leverage points that matter."))

# ---------------- SERVICES
def services():
    def svc(i,t,items): return f'<div class="card rv">{"<div class=ico>"+ic(i)+"</div>"}<h3 style="font-size:1.3rem;font-family:var(--serif)">{t}</h3><ul class="checks" style="margin-top:16px">'+"".join(f"<li>{x}</li>" for x in items)+"</ul></div>"
    b=f'''<section class="sec"><div class="wrap">
{head("Our services","Support across the full project lifecycle","From ideation to evaluation.")}
<div class="grid g2">
{svc("compass","Strategic design &amp; planning",["Community diagnostics and participatory assessment","Feasibility studies and dynamic scenario planning","Multi-stakeholder engagement processes"])}
{svc("layers","Project implementation",["Full-cycle project design and management","Monitoring, evaluation, and adaptive learning","Project re-design and systems re-alignment"])}
{svc("chart","Modeling &amp; analytics",["System dynamics modeling for policy and decision support","Nexus mapping and leverage point identification","Resilience and impact forecasting tools"])}
{svc("book","Capacity building &amp; education",["Custom training for governments, NGOs, and communities","Professional education in systems thinking and peace-sustainability leadership","Toolkits, playbooks, and open knowledge platforms"])}</div></div></section>

<section class="sec alt"><div class="wrap">
{head("Who we work with","Partners ready to embrace systemic, inclusive, and future-oriented approaches")}
<div class="grid g4">{card("people","Non-profit organizations","Aiming to implement holistic, sustainable programs.")}{card("scale","Governments &amp; public institutions","Seeking long-term resilience and peace strategies.")}{card("globe","Foundations &amp; donors","Committed to profound and lasting impact.")}{card("heart","Communities &amp; grassroots networks","Ready to lead their own development paths.")}</div>
</div></section>

<section class="sec"><div class="wrap">
{head("What gets built","Community engineering across the systems a place needs","Delivered in Africa by our partner Regena Systems Africa. These are not separate service lines: waste from one becomes the input to another, and the income from that is what makes the service affordable.")}
<div class="grid g4">
<div class="card rv"><h3>Water systems</h3><p>Boreholes, solar pumping, storage, distribution, and water quality.</p></div>
<div class="card rv"><h3>Sanitation</h3><p>Toilets, handwashing, faecal sludge handling and safe reuse.</p></div>
<div class="card rv"><h3>Renewable energy</h3><p>Solar generation, productive-use energy, efficiency and backup.</p></div>
<div class="card rv"><h3>Resource recovery</h3><p>Organic waste into compost, protein feed and fuel briquettes.</p></div>
<div class="card rv"><h3>Shelter and construction</h3><p>Interlocking blocks pressed from local subsoil. No firing, no trees.</p></div>
<div class="card rv"><h3>Food systems</h3><p>Irrigation, livestock water, soil health and farm infrastructure.</p></div>
<div class="card rv"><h3>Fabrication</h3><p>Poultry systems, filters, dryers, stalls, tanks, made and repaired locally.</p></div>
<div class="card rv"><h3>Training and certification</h3><p>Masons, welders, technicians, operators and producers.</p></div></div>
<p style="margin-top:32px" class="rv"><a class="link" href="{REGENA}" target="_blank" rel="noopener">See the work at Regena Systems Africa &rarr;</a></p>
</div></section>
'''+cta("Let&rsquo;s work together","We are looking for partners who want to do development differently.",WORK+ALSO)
    page("services.html","Services | Common Ground Solutions Center","Strategic design, modeling and analytics, project implementation, and capacity building, from ideation to evaluation.",b,phero("Services","Support across the full project lifecycle","Four service lines that take a project from a first diagnostic to published evidence."))

# ---------------- PARTNERSHIP
def partnership():
    L=[("Diagnose","c","CGSC"),("Model","c","CGSC"),("Design","j","Joint"),("Viability test","r","Regena"),("Build &amp; commission","r","Regena"),("Maintain &amp; report","r","Regena"),("Publish evidence","j","Joint")]
    life='<div class="life rv">'+"".join(f'<div class="{c}"><small>{n}</small>{t}</div>' for (t,c,n) in L)+'</div>'
    b=f'''<section class="sec"><div class="wrap">
{head("Who we are","Two complementary organizations. One systems practice.")}
<div class="grid g2">
<div class="org cg rv"><p class="where">United States</p><h3>Common Ground Solutions Center, LLC</h3><ul><li>Mission-driven consultancy and capacity-building platform</li><li>Ten-stage, systems-aware diagnostic methodology</li><li>Two decades of leadership in engineering for development</li><li>Convening reach across governments, foundations and global partners</li><li>Does not build, install or operate infrastructure</li></ul></div>
<div class="org rg rv"><p class="where">Uganda</p><h3><a href="{REGENA}" target="_blank" rel="noopener" style="text-decoration:none">Regena Systems Africa Ltd</a></h3><ul><li>Community engineering: design, build, commission, maintain</li><li>Water, sanitation, energy, resource recovery, shelter and food systems</li><li>Three operating sites; building first delivered contracts</li><li>Paid service contracts with measured, published uptime</li></ul></div></div>
<p class="lead rv" style="margin-top:32px;max-width:760px">We present together because the work is complementary. We are separate companies, with separate contracts and separate accountability, and we do not intend to become one entity.</p>
</div></section>

<section class="sec alt"><div class="wrap">
{head("How we work together","CGSC models it. Regena proves it.","Most consultancies recommend. Most contractors build. Between us, we do both, and we stay to prove it worked.")}
{life}
<div class="key rv"><span><i style="background:var(--navy)"></i>CGSC leads</span><span><i style="background:var(--gold)"></i>Joint</span><span><i style="background:var(--regena)"></i>Regena leads</span></div>
<div class="callout rv"><h3>The stage that belongs to Regena alone: can this system fund its own upkeep?</h3><p>If it cannot, we say so and do not build it, whatever the model recommends. Declining unviable work protects the community from a stranded asset, and protects the credibility of everything we do build.</p></div>
</div></section>

<section class="sec"><div class="wrap split">
<div class="rv"><p class="eyebrow">Where the evidence comes from</p><h2 style="margin-top:12px">Nakifuuma: a working site, not a rendering</h2><p class="lead" style="margin-top:16px">A five-acre farm in Mukono, Uganda, operated by Regena and used by the partnership as a shared coordination and learning centre. Connected water, sanitation, energy, resource recovery and food systems, built, measured, and maintained under paid service contract.</p></div>
<div class="grid g2">
<div class="card rv"><h3>A working demonstration</h3><p>Visitors stand in it, not a slide.</p></div>
<div class="card rv"><h3>A field data source</h3><p>Real numbers feed the modeling, not estimates.</p></div>
<div class="card rv"><h3>A training ground</h3><p>Methodology training includes a field day.</p></div>
<div class="card rv"><h3>A case study told with, not about</h3><p>The host community&rsquo;s account, their words, their sign-off.</p></div></div></div></section>

<section class="sec mist"><div class="wrap">
{head("Evidence and accountability","We measure what we build, and publish how it performs","Most infrastructure has no performance record after handover. We create one as a condition of doing the work.")}
<div class="grid g4">{card("eye","Commissioning baseline","Flow, quality, energy and output measured on the day of handover, never reconstructed later.")}{card("chart","Service log","Every visit and every fault, with response time and downtime hours recorded.")}{card("shield","Published uptime","Performance against a 95% target, reported to the customer twice a year.")}{card("heart","Household evidence","Hours returned, money kept, fuel and feed displaced: the numbers a household feels.")}</div>
</div></section>

<section class="sec"><div class="wrap">
{head("Sector alignment","Where our practice meets the continental agenda","In water and sanitation, the Kigali Symposium 2026 set four pillars for Africa&rsquo;s systems transformation. Our model was built independently, and maps directly onto them. Comparable alignments hold in energy access and circular economy.")}
<div class="grid g4">
<div class="card rv"><span class="pill">CGSC</span><h3 style="margin-top:14px">Leadership</h3><p>Convening, advocacy and systems framing.</p></div>
<div class="card rv"><span class="pill" style="background:#E3F1EA;color:var(--regena)">Regena</span><h3 style="margin-top:14px">Regulation &amp; accountability</h3><p>Measured baselines and published uptime.</p></div>
<div class="card rv"><span class="pill" style="background:#E3F1EA;color:var(--regena)">Regena</span><h3 style="margin-top:14px">Professionalisation</h3><p>Certified makers, trained operators, engineers formed on site.</p></div>
<div class="card rv"><span class="pill" style="background:#E3F1EA;color:var(--regena)">Regena</span><h3 style="margin-top:14px">Strategic public finance</h3><p>A viability test before construction.</p></div></div>
<p class="muted rv" style="margin-top:20px;font-size:.88rem">Africa Water Vision 2063 &middot; Kigali Communiqu&eacute; on Systems Transformation, August 2026.</p>
</div></section>

<section class="sec alt"><div class="wrap split">
<div class="rv"><p class="eyebrow">The deeper why</p><h2 style="margin-top:12px">Infrastructure that works is also stability infrastructure</h2></div>
<div class="rv"><p class="lead">Water scarcity, land pressure, energy poverty and climate variability move people and strain communities. We do not claim to build peace. We claim that systems which keep working remove some of the pressures that make life unstable, and we measure it alongside everything else.</p><ul class="checks" style="margin-top:24px"><li><strong>Human development:</strong> conditions that let people realise their full potential.</li><li><strong>Human security:</strong> localised risks to well-being and stability, identified and addressed.</li><li><strong>Peacebuilding:</strong> inclusive, systems-aware processes that address root causes.</li></ul></div></div></section>
'''+cta("We are not asking you to fund a concept","We are asking you to fund the next proof point, using a model already being tested, with real data behind it. Come and see the site before you decide anything.",WORK+f'<a class="btn btn-line" href="{REGENA}" target="_blank" rel="noopener">Visit Regena</a>')
    page("partnership.html","Partnership with Regena Systems Africa | Common Ground Solutions Center","CGSC models it. Regena proves it. How two separate companies share one systems practice, from diagnosis to published evidence.",b,phero("Partnership","CGSC models it. Regena proves it.","Two companies, two countries, one systems practice: the model from CGSC, the build and the proof from Regena Systems Africa."))

# ---------------- CONTACT
def contact():
    b=f'''<section class="sec"><div class="wrap contact-layout">
<div class="card contact-summary rv"><p class="eyebrow">Get in touch</p><h2>Start a conversation</h2><p>Contact the team directly or use the enquiry form.</p>
<div class="contact-people">
<div class="contact-line">{ic("people")}<div><small>Contact</small><strong>Bernard Amadei, PhD, NAE</strong><br><a href="tel:+13039298167">+1 303-9298167</a><br><a href="mailto:{CGSC_EMAIL}">{CGSC_EMAIL}</a></div></div>
<div class="contact-line" style="border-bottom:1px solid var(--line)">{ic("people")}<div><small>Contact</small><strong>Peter Nzabanita, MS</strong><br><a href="tel:+256784290258">+256-784290258</a><br><a href="mailto:{PETER_EMAIL}">{PETER_EMAIL}</a></div></div></div></div>
<div class="card rv" id="enquire" style="padding:36px"><h3 style="font-family:var(--serif);font-size:1.5rem">Work with us</h3><p style="margin-bottom:20px">Tell us about the community, the challenge and who is involved.</p>
<form class="f" id="enquiry">
<div class="row2"><label>Full name<input name="name" required autocomplete="name"></label><label>Organisation <span class="muted">(optional)</span><input name="org" autocomplete="organization"></label></div>
<label>I am a&hellip;<select name="who" required><option value="" disabled selected>Choose one</option><option>Government or public institution</option><option>Foundation or donor</option><option>Non-profit organization</option><option>Community or grassroots network</option><option>University or researcher</option><option>Other</option></select></label>
<label>Message<textarea name="msg" required placeholder="What you have in mind"></textarea></label>
<button class="btn btn-navy" type="submit">Send message</button><p id="fs" role="status" class="muted" style="font-size:.88rem" hidden></p></form></div>
</div></section>'''
    page("contact.html","Contact | Common Ground Solutions Center","Contact Common Ground Solutions Center to explore a partnership.",b,phero("Contact","Let&rsquo;s work together","Navigate complexity with clarity, compassion, and rigor."))

for f in (home,about,approach,services,partnership,contact): f()
print("built")
