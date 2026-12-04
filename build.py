import datetime
import json
YEAR = datetime.date.today().year
FP = "https://discover.ekasa.life/fp"
DOST = "https://discover.ekasa.life/dost"
OG_IMAGE = "img/ekasa-wordmark.png"
SITE_URL = "https://www.ekasa.life"
SESSIONS_COUNT = "1000+"
SESSIONS_VALUE = "1000"
MAP_EMBED = "https://www.google.com/maps?q=92/64+Patel+Marg+Sector+9+Mansarovar+Jaipur+302020&output=embed"
AR = '<i class="ar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i>'

def btn(t, href, cls="btn-primary", ar=True):
    return f'<a class="btn {cls}" href="{href}">{t}{AR if ar else ""}</a>'

PAGES = [("index", "Home"), ("about", "About"), ("faq", "FAQ"), ("resources", "Resources"), ("testimonials", "Testimonials"), ("contact", "Contact")]

BL = '<div class="blobs" aria-hidden="true"><i class="blob b1" data-speed=".07"></i><i class="blob b2" data-speed="-.05"></i><i class="blob b3" data-speed=".09"></i></div>'
BLB = '<div class="blobs" aria-hidden="true"><i class="blob b1" data-speed=".05"></i><i class="blob b2" data-speed="-.04"></i></div>'

def ic(p):
    return f'<span class="ico"><svg viewBox="0 0 24 24">{p}</svg></span>'
LOCK = '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>'
TARGET = '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3.5"/>'
LOOP = '<path d="M4 12a8 8 0 0114-5.3L20 9M20 12a8 8 0 01-14 5.3L4 15M20 4v5h-5M4 20v-5h5"/>'

def shell(fn, title, desc, body, ctaTitle=None, scripts=""):
    links = "".join(f'<li><a href="{p}.html"{" aria-current=page" if p==fn else ""}>{n}</a></li>' for p, n in PAGES)
    canonical = f"{SITE_URL}/" if fn == "index" else f"{SITE_URL}/{fn}.html"
    og_title = "EKASA | Personality Development & Self-Discovery" if fn == "index" else title
    og_desc = "Holistic wellness, rooted in tradition and made for modern life. Personality assessments, counselling and workshops."
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canonical}">
<meta property="og:site_name" content="EKASA">
<meta property="og:type" content="website">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc if fn == "index" else desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{OG_IMAGE}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="theme-color" content="#FAF6EF">
<link rel="icon" href="img/ekasa-wordmark.png">
<link rel="preload" href="fonts/InterTight-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tiro+Devanagari+Hindi&display=swap">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav" id="top"><div class="nav-in">
<a class="logo" href="index.html" aria-label="EKASA home"><img src="img/ekasa-wordmark.png" alt="EKASA" width="103" height="30"></a>
<nav aria-label="Primary"><ul>{links}</ul></nav>
<div class="nav-cta">{btn("Book assessment", FP, "btn-primary btn-sm")}<button class="menu-btn" aria-label="Menu" aria-expanded="false"><span></span></button></div>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="foot">
<div class="fgrid">
<div class="fcell"><img class="flogo" src="img/ekasa-logo.png" alt="EKASA"><p>Guided self-discovery and confidential counselling, in one place. Know yourself, heal what hurts.</p>{btn("Book assessment", FP)}</div>
<div class="fcell"><h4>Not sure where to start? <em>Say hello.</em></h4><p>Tell us what feels off. We reply within a day.</p>{btn("Contact us", "contact.html", "btn-ghost")}</div>
<div class="fcell"><div class="flinks"><ul><li><b>Explore</b></li><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li><a href="faq.html">FAQ</a></li></ul><ul><li><b>More</b></li><li><a href="resources.html">Resources</a></li><li><a href="testimonials.html">Testimonials</a></li><li><a href="contact.html">Contact</a></li><li><a href="ekasa-report.html">EKASA Report</a></li><li><a href="{BROCHURE}" download>Download brochure</a></li></ul><ul><li><b>Book</b></li><li><a href="{DOST}">EKASA Dost</a></li><li><a href="{FP}">EKASA Seed</a></li><li><a href="{FP}">EKASA Flower</a></li></ul></div></div>
<div class="fcell"><a class="ph" href="tel:+919694300555">+91 96943 00555</a><a href="https://wa.me/919694300555">WhatsApp</a><a href="mailto:contact@ekasa.in">contact@ekasa.in</a><p>Arch Point Wellness Pvt. Ltd., 92/64, Patel Marg, Sector 9, Mansarovar, Jaipur 302020</p><a class="chip" href="https://instagram.com/archpoint_wellness">Instagram &middot; archpoint_wellness</a></div>
<div class="fcell emerg"><b>Not for crisis situations.</b> Tele-MANAS: 14416 (24/7). Emergency: 112.</div>
</div>
<div class="fbar"><span>&copy; {YEAR} EKASA (powered by Arch Point Wellness Pvt. Ltd.). All rights reserved.</span><span class="ap"><img src="img/arch-point-wellness-logo.png" alt="Arch Point Wellness"></span></div>
</div></footer>
<script src="js/main.js"></script>{scripts}
</body>
</html>'''

ACRO_WORDS = ["Emotional", "Knowledge", "Aptitude", "Strength", "Awareness"]
def acro(cls=""):
    words = "".join(f'<span class="aw" style="--i:{i}"><b>{w[0]}</b>{w[1:]}</span>' for i, w in enumerate(ACRO_WORDS))
    return f'<p class="acro {cls}" aria-label="EKASA: Emotional, Knowledge, Aptitude, Strength, Awareness">{words}</p>'

def head(eb, h, lead):
    return f'<section class="page-head glassy">{BL}<div class="wrap"><span class="eyebrow fade-up d1">{eb}</span><h1 class="fade-up d2">{h}</h1><p class="lead fade-up d3">{lead}</p></div></section>'

def band(h, extra=""):
    return f'<section class="band-sec"><div class="wrap"><div class="band rv zoom">{BLB}<div class="gpanel tilt"><h2>{h}</h2><div class="row">{btn("Book assessment", FP, "btn-light")}{btn("Start counselling", DOST, "btn-gold", False)}</div>{extra}</div></div></div></section>'

def quote(q, n, r, cls="", av=None):
    a = f'<img src="img/{av}" alt="">' if av else n[0]
    return f'<div class="card {cls}"><span class="qm">&ldquo;</span><q>{q}</q><div class="by"><span class="av">{a}</span><span><b>{n}</b><small>{r}</small></span></div></div>'


# ---------------- TESTIMONIAL SLIDER
# Add a photo as img/testimonials/<file> and fill "quote" to show a person. Entries with an empty quote stay hidden.
TESTIMONIALS = [
 {"name": "Tanya Maniktala", "role": "Actress", "photo": "tanya.jpg", "quote": "EKASA helped me uncover my strengths, gain valuable personal insights, and truly understand my capabilities. Now I feel more empowered than ever to take on bigger things in life."},
 {"name": "Sh. Suresh Singh Rawat", "role": "EKASA member", "photo": "testimonials/suresh-singh-rawat.jpg", "quote": ""},
 {"name": "Bhim Singh Kasnia", "role": "State Coordinator, Pravasi Sangh Rajasthan", "photo": "testimonials/bhim-singh-kasnia.jpg", "quote": ""},
 {"name": "Ms. Pratima Naithani", "role": "Ex President, Laghu Udyog Bharti, Jaipur", "photo": "testimonials/pratima-naithani.jpg", "quote": "From HRV and brain tapping to diet reading, the sessions were deeply enriching. I highly recommend EKASA."},
 {"name": "Capt. Vineet Ranawat", "role": "Manager, Kanha Shanti Vanam", "photo": "testimonials/vineet-ranawat.jpg", "quote": "I was impressed by the blend of science, technology, and holistic techniques used for healing."},
 {"name": "Anushka Srivastava", "role": "HR Executive", "photo": "testimonials/anushka-srivastava.jpg", "quote": "I went in overwhelmed and left with a much clearer mind and a sense of calm. It genuinely helped me."},
 {"name": "Dhanshree", "role": "Interior Designer", "photo": "testimonials/dhanshree.jpg", "quote": "I left the session feeling heard, understood, and lighter than when I walked in."},
 {"name": "Khusbu", "role": "Design Expert", "photo": "testimonials/khusbu.jpg", "quote": "I finally have a space where I don't have to explain myself before being understood."},
]
import os as _os
def _initials(n):
    parts = [p for p in n.replace("Sh.", "").replace("Ms.", "").replace("Capt.", "").split() if p[:1].isalpha()]
    return (parts[0][0] + (parts[-1][0] if len(parts) > 1 else "")).upper()
def tslider():
    slides = []
    for t in TESTIMONIALS:
        if not t["quote"]:
            continue
        has = _os.path.exists("img/" + t["photo"])
        pic = f'<img src="img/{t["photo"]}" alt="{t["name"]}" loading="lazy">' if has else f'<span class="ts-init">{_initials(t["name"])}</span>'
        slides.append(f'<figure class="ts"><div class="ts-ph{" has" if has else ""}">{pic}</div><blockquote><span class="qm">&ldquo;</span>{t["quote"]}</blockquote><figcaption><b>{t["name"]}</b><small>{t["role"]}</small></figcaption></figure>')
    dots = "".join(f'<button class="ts-dot" aria-label="Show testimonial {i+1}"></button>' for i in range(len(slides)))
    arrow = lambda d, p: f'<button class="ib ts-{d}" aria-label="{"Previous" if d=="prev" else "Next"} testimonial"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="{p}"/></svg></button>'
    return f'<div class="tslider rv"><div class="ts-track" tabindex="0" aria-label="Testimonials">{"".join(slides)}</div><div class="ts-nav">{arrow("prev","M15 5l-7 7 7 7")}<div class="ts-dots">{dots}</div>{arrow("next","M9 5l7 7-7 7")}</div></div>'


BROCHURE = "brochure/EKASA-Brochure.pdf"
BRO_PAGES = ["Cover", "Why EKASA", "EKASA Plans", "EKASA Dost", "Your personal blueprint", "One place, two paths"]
def brochure_block(cls=""):
    pages = "".join(f'<button class="bro-pg" data-i="{i}" aria-label="Open brochure page {i+1}: {t}"><img src="brochure/b-{i+1}.jpg" alt="EKASA brochure page {i+1}: {t}" loading="lazy" width="620" height="877"><span>{i+1:02d} · {t}</span></button>' for i, t in enumerate(BRO_PAGES))
    return f'''<section class="bro-sec {cls}" id="brochure"><div class="wrap">
<div class="head rv"><span class="eyebrow">EKASA brochure</span><h2>Everything in <em>one</em> brochure</h2><p class="lead">Plans, who EKASA is for, EKASA Dost and what your report reveals. Flip through it here or download the PDF.</p>
<div class="report-links">{btn("Download brochure (PDF)", BROCHURE, "btn-primary").replace('<a ', '<a download ', 1)}</div></div>
<div class="bro-row rv">{pages}</div>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Brochure viewer"><button class="ib lb-x" aria-label="Close">&times;</button><button class="ib lb-p" aria-label="Previous page">&lsaquo;</button><img alt=""><button class="ib lb-n" aria-label="Next page">&rsaquo;</button><p class="lb-c"></p></div>
</div></section>'''

# ---------------- HOME
tags = ["Get Clear", "Feel Heard", "Decide Better", "Move Forward"]
chips = "".join(f'<span class="chip{" gold" if i%2 else ""}">{t}</span>' for i,t in enumerate(tags*2))
report_sec = f'''<section class="alt report-sec" id="report"><div class="wrap">
<div class="head rv"><span class="eyebrow">Our signature</span><h2>The EKASA <em>Flower</em> report</h2><p class="lead">The report every member receives, page for page. Drag, swipe or tap to turn a page, or open any page full size.</p><div class="report-links">{btn("Open the report on its own page", "ekasa-report.html", "btn-ghost btn-sm")}{btn("Download brochure", BROCHURE, "btn-primary btn-sm", True).replace('<a ', '<a download ', 1)}</div></div>
<div class="bookwrap rv zoom">
<div id="book" tabindex="0" role="region" aria-label="3D EKASA Flower sample report. Use the left and right arrow keys to turn pages.">
<div class="loading" id="loading"><div>Preparing the report<i id="prog"></i></div></div>
<div class="hint" id="hint">Tap the right page to open the book</div>
</div>
<div class="bar">
<button class="ib" id="prev" aria-label="Previous page"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M15 5l-7 7 7 7"/></svg></button>
<span class="pg" id="pg" aria-live="polite">Cover</span>
<button class="ib" id="next" aria-label="Next page"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M9 5l7 7-7 7"/></svg></button>
<select id="toc" aria-label="Go to a section"></select>
<button class="btn btn-primary btn-sm" id="readBtn" type="button">Read page{AR}</button>
<button class="ib" id="fsBtn" aria-label="Full screen"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button>
</div>
</div>
<p class="note" style="text-align:center;margin-top:14px">Personal details in the sample are replaced by "Name". Every member's report is private.</p>
<div class="grid g4 stag report-inside">
<div class="card"><h3>Personality</h3><p>Type, twelve core traits and leadership style</p></div>
<div class="card"><h3>Learning</h3><p>Brain dominance, learning type and how you take in knowledge</p></div>
<div class="card"><h3>Strengths</h3><p>IEACQ score, hobby and subject skills, handwriting</p></div>
<div class="card"><h3>Inner balance</h3><p>7 chakras, astrology, numerology and a growth direction</p></div>
</div>
</div>
<div class="reader" id="reader" role="dialog" aria-modal="true" aria-label="Report reader">
<div class="rt">
<button class="ib" id="rPrev" aria-label="Previous"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M15 5l-7 7 7 7"/></svg></button>
<b id="rTitle">Page</b>
<span class="rt-r">
<button class="ib" id="rZoom" aria-label="Zoom"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4M11 8v6M8 11h6"/></svg></button>
<button class="ib" id="rNext" aria-label="Next"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M9 5l7 7-7 7"/></svg></button>
<button class="ib" id="rClose" aria-label="Close reader"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
</span>
</div>
<div class="rs" id="rs"></div>
</div>
</section>

'''
brochure_sec = brochure_block()
home = f'''
<section class="hero glassy">{BL}<div class="wrap">
<span class="eyebrow fade-up d1">EKASA &middot; Arch Point Wellness</span>
<h1><span class="ln"><span>Discover who you <em class="mark">really are.</em></span></span></h1>
{acro("fade-up d2")}
<p class="lead fade-up d3">Holistic wellness, rooted in tradition and made for modern life.</p>
<p class="hero-support fade-up d3">Science, Soul &amp; Self in Harmony. Personality development, self-discovery and counselling for anyone aged 5 and above.</p>
<p class="hindi fade-up d3" lang="hi">सबका अपना पथ, सबकी अपनी मंज़िल।</p>
<div class="hero-actions fade-up d4">{btn("Begin Your Journey", FP)}{btn("Talk to EKASA Dost", DOST, "btn-ghost", False)}</div>
<div class="proof glass fade-up d5"><span>{SESSIONS_COUNT} sessions conducted</span></div>
<p class="trust-line fade-up d5">Private. Practical. Designed for everyday life.</p>
<div class="marq fade-up d6" aria-hidden="true"><div class="marq-track">{chips}{chips}</div></div>
<div class="tiles rv zoom">
<div class="tile photo"><img src="img/tanya.jpg" alt="Tanya Maniktala"><div class="cap"><b>Tanya Maniktala</b><small>Actress</small></div></div>
<div class="tile quote notch tilt">{BLB}<span class="qm">&ldquo;</span><p>EKASA helped me uncover my <b class="hl">strengths</b>, gain valuable personal insights, and truly understand my capabilities. Now I feel more empowered than ever to take on bigger things in life.</p><div class="who"><b>Tanya Maniktala</b><small>Actress</small></div></div>
</div>
<div class="stats glass rv"><div class="stat"><b data-to="{SESSIONS_VALUE}" data-suf="+">{SESSIONS_COUNT}</b><span>Sessions conducted</span></div><div class="stat"><b data-to="100" data-suf="%">100%</b><span>Confidential</span></div><div class="stat"><b data-to="98" data-suf="%">98%</b><span>Satisfaction rate</span></div></div>
</div></section>

{report_sec}
{brochure_sec}
<section><div class="wrap">
<div class="head rv"><span class="eyebrow">About EKASA</span><h2>Know yourself, <em>grow</em> every day</h2></div>
<p class="about-statement rv"><b>EKASA</b>, Emotional Knowledge, Aptitude &amp; Strength Awareness, is an innovative initiative by Arch Point Wellness that empowers individuals of all ages to discover their unique strengths, overcome limitations, understand themselves better and unlock their true potential through personalised assessments and expert guidance.</p>
<div class="pillars stag" style="margin-top:40px">
{"".join(f'<div class="pillar"><b>{a}</b><span>{b}</span></div>' for a,b in zip("EKASA",["Emotional","Knowledge","Aptitude","Strength","Awareness"]))}
</div>
<div class="grid vm stag" style="margin-top:16px">
<div class="card vm-card"><span class="eyebrow" style="align-self:flex-start">Our vision</span><p class="vm-text">To bring a positive and progressive change in the world by empowering every individual to become a better version of themselves and lead a happier, healthier, more productive and fulfilling life.</p></div>
<div class="card accent vm-card"><span class="eyebrow" style="align-self:flex-start;color:var(--ink)">Our mission</span><p class="vm-text">To unlock human potential through self-awareness and personalised guidance, empowering every individual to live happier, grow stronger and become better every day.</p></div>
</div>
</div></section>

<section class="alt"><div class="wrap">
<div class="head rv"><span class="eyebrow">Why choose EKASA</span><h2>Why choose <em>EKASA</em></h2><p class="lead">A thoughtful path to understanding yourself, built on ancient wisdom and modern science.</p></div>
<div class="grid g3 why-grid stag">
<div class="card"><span class="num">1</span><h3>Ancient wisdom, modern science</h3><p>We blend ancient sciences with modern psychological and neurological tools for a fuller picture of who you are.</p></div>
<div class="card"><span class="num">2</span><h3>For every stage of life</h3><p>Designed for anyone aged 5 and above: school students, college students, working professionals and parents.</p></div>
<div class="card"><span class="num">3</span><h3>{SESSIONS_COUNT} sessions conducted</h3><p>Individuals and families have used EKASA to find clarity in studies, career, relationships and everyday life. <!-- VERIFY: "individuals and families" is a soft estimate; adjust or remove --></p></div>
<div class="card"><span class="num">4</span><h3>Clear, practical reports</h3><p>A guided assessment of about one hour, with your personalised report ready in 2 to 3 working days.</p></div>
<div class="card"><span class="num">5</span><h3>Private and confidential</h3><p>Your sessions and results stay between you and EKASA (and a parent or guardian for a child).</p></div>
<div class="card"><span class="num">6</span><h3>Online and in person</h3><p>EKASA Dost counselling is available both online and in person, so support fits your life.</p></div>
</div>
<div style="text-align:center;margin-top:36px">{btn("Book your EKASA session", FP, "btn-primary")}</div>
</div></section>

<section><div class="wrap">
<div class="head rv"><span class="eyebrow">How it works</span><h2>Three steps, start to <em>finish</em></h2></div>
<div class="grid g3 steps stag">
<div class="card step"><span class="num">1</span><h3>Discover</h3><p>Book a one-hour assessment. Your report arrives in two to three working days.</p></div>
<div class="card step"><span class="num">2</span><h3>Talk</h3><p>Book a session with a trained counsellor whenever life needs more than a report can give.</p></div>
<div class="card step"><span class="num">3</span><h3>Grow</h3><p>Walk away with real clarity, decisions made from self-knowledge instead of guesswork.</p></div>
</div></div></section>

<section class="alt"><div class="wrap">
<div class="head rv"><span class="eyebrow">Programs</span><h2>Pick where you <em>start</em></h2><p class="lead">Two assessments, one counselling service. Every price is shared on enquiry.</p></div>
<div class="grid g3 stag m-swipe">
<div class="card prog"><span class="tag">Assessment</span><h3>EKASA Seed</h3><p>Personality, brain dominance, learning style, and career fit. The foundation.</p><dl><div><dt>Duration</dt><dd>1 hour</dd></div><div><dt>Report</dt><dd>2&ndash;3 days</dd></div><div><dt>Price</dt><dd>On enquiry</dd></div></dl>{btn("Book EKASA Seed", FP, "btn-primary")}</div>
<div class="card prog accent"><span class="tag">Assessment</span><h3>EKASA Flower</h3><p>Everything in Seed, plus Astrology, Numerology, and Chakra Assessment.</p><dl><div><dt>Duration</dt><dd>1 hour</dd></div><div><dt>Report</dt><dd>2&ndash;3 days</dd></div><div><dt>Price</dt><dd>On enquiry</dd></div></dl>{btn("Book EKASA Flower", FP, "btn-light")}</div>
<div class="card prog"><span class="tag">Counselling</span><h3>EKASA Dost</h3><p>Confidential counselling for stress, relationships, career, and family.</p><dl><div><dt>Format</dt><dd>Online or in-person</dd></div><div><dt>Confidentiality</dt><dd>100%</dd></div><div><dt>Price</dt><dd>On enquiry</dd></div></dl>{btn("Start counselling", DOST, "btn-primary")}</div>
</div>
<p class="m-swipe-hint">Swipe to see more →</p></div></section>

<section><div class="wrap">
<div class="head rv"><span class="eyebrow">Who it's for</span><h2>Who this is <em>for</em></h2></div>
<ul class="who-list stag">
<li><div>Students choosing a stream<span>- get it right the first time.</span></div></li>
<li><div>Professionals stuck in a role that drains them<span>- find out why.</span></div></li>
<li><div>Anyone burning out quietly<span>- talk before it breaks you.</span></div></li>
<li><div>Couples stuck in the same fight<span>- understand the pattern.</span></div></li>
</ul></div></section>

<section class="alt"><div class="wrap">
<div class="head rv"><span class="eyebrow">Recognition</span><h2>Recognised and <em>trusted</em></h2><p class="lead">Awards for the work, and some of the people who have experienced it.</p></div>
<div class="grid g3 stag m-swipe">
<div class="card award"><span class="ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="9" r="6"/><path d="M8.5 13.5L7 21l5-3 5 3-1.5-7.5"/></svg></span><h3>National Icon Award 2025</h3><p>Honoured as a pioneer in Quantum Architecture and EKASA.</p></div>
<div class="card award"><span class="ico"><svg viewBox="0 0 24 24"><path d="M7 4h10v5a5 5 0 01-10 0V4zM7 6H4c0 3 1.5 4.5 3.5 4.8M17 6h3c0 3-1.5 4.5-3.5 4.8M12 14v4M8 21h8"/></svg></span><h3>3rd Asia's Leadership Award 2025</h3><p>Recognised for leadership in wellness and self-discovery.</p></div>
<div class="card award"><span class="ico"><svg viewBox="0 0 24 24"><path d="M12 20s-7-4.5-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.5-7 10-7 10z"/></svg></span><h3>Certified Heartfulness Trainer</h3><p>Founder Ar. Poonam Jain brings Heartfulness meditation into EKASA.</p></div>
</div>
<p class="m-swipe-hint">Swipe to see more →</p>
<div class="names rv">
<span class="chip"><b>Tanya Maniktala</b>&nbsp;&middot; Actress</span>
<span class="chip"><b>Mr. Kamalakannan</b>&nbsp;&middot; CEO, Wellness by Heartfulness</span>
<span class="chip"><b>Capt. Vineet Ranawat</b>&nbsp;&middot; Kanha Shanti Vanam</span>
<span class="chip"><b>Ms. Pratima Naithani</b>&nbsp;&middot; Laghu Udyog Bharti, Jaipur</span>
<span class="chip gold"><b>Divisha Bapna</b>&nbsp;&middot; M.G.D. School</span>
<span class="chip gold"><b>Gauransh Sharma</b>&nbsp;&middot; St. Anselm's School</span>
<span class="chip gold"><b>Satvik Gupta</b>&nbsp;&middot; Cambridge Court School</span>
</div>
</div></section>

<section class="glassy" id="stories">{BL}<div class="wrap">
<div class="head rv"><span class="eyebrow">Kind words</span><h2>What people <em>say</em></h2><p class="lead">Members, parents and professionals on what changed for them.</p></div>
{tslider()}
<div style="text-align:center;margin-top:28px" class="rv">{btn("Read more stories", "testimonials.html", "btn-ghost")}</div>
</div></section>

<section class="alt"><div class="wrap">
<div class="head rv"><span class="eyebrow">Founder's message</span><h2>The people behind <em>EKASA</em></h2><p class="lead">Emotional &middot; Knowledge &middot; Aptitude &middot; Strength &middot; Awareness - the five words behind the name.</p></div>
<div class="grid g2 stag founders" style="max-width:820px;margin:0 auto">
<div class="person"><img src="img/founder-poonam.jpg" alt="Ar. Poonam Jain"><div class="cap"><i class="role">Founder</i><b>Ar. Poonam Jain</b><span>Guided by emotional strength and purposeful clarity.</span></div></div>
<div class="person"><img src="img/founder-amit.png" alt="Ar. Amit Khandelwal"><div class="cap"><i class="role">Founder</i><b>Ar. Amit Khandelwal</b><span>Helps people reconnect with themselves through guided assessments and healing.</span></div></div>
</div></div></section>

<section class="glassy">{BL}<div class="wrap"><div class="mood glass tilt rv zoom">
<span class="eyebrow">A small check-in</span><h2>How are you <em>feeling</em> today?</h2><p class="lead">No wrong answer. Just a starting point for a conversation.</p>
<div class="moods" role="group" aria-label="Mood">{"".join(f'<button class="mood-btn" data-mood="{m.lower()}" aria-pressed="false">{m}</button>' for m in ["Calm","Overwhelmed","Stressed","Confused","Hopeful","Low"])}</div>
<div class="mood-resp" id="mood-resp" aria-live="polite"><div><p id="mood-text"></p>{btn("Talk to EKASA Dost", DOST)}</div></div>
</div></div></section>

{band("Your clarity <em>starts</em> today.")}
'''

# ---------------- REPORT PAGE (e-version)
report_page = head("EKASA Report", "The EKASA <em class=\"mark\">Flower</em> report", "Our signature report, as an e-book. Turn every page in 3D, read any page full size, and download the EKASA brochure.") + report_sec.replace('<section class="alt report-sec" id="report">', '<section class="report-sec report-page" id="report" style="padding-top:8px">', 1) + brochure_block("alt") + band("Get <em>your</em> own EKASA report.")

# ---------------- ABOUT
about = head("About us", "Why people <em class=\"mark\">choose</em> EKASA", "Self-discovery and confidential counselling, from Jaipur.").replace('</h1>', '</h1>' + acro("fade-up d3 acro-sm"), 1) + f'''
<section style="padding-top:0"><div class="wrap">
<p class="about-statement rv" style="margin-bottom:48px"><b>EKASA</b>, Emotional Knowledge, Aptitude &amp; Strength Awareness, is an innovative initiative by Arch Point Wellness that empowers individuals of all ages to discover their unique strengths, overcome limitations, understand themselves better and unlock their true potential through personalised assessments and expert guidance.</p>
<p class="hindi rv" lang="hi" style="text-align:center;margin:-24px 0 48px">सबका अपना पथ, सबकी अपनी मंज़िल।</p>
<div class="about-photos rv zoom"><div class="tile photo"><img src="img/founder-poonam.jpg" alt="Ar. Poonam Jain, founder" style="object-position:center 30%"><div class="cap"><b>Ar. Poonam Jain</b><small>Founder</small></div></div><div class="tile quote notch tilt">{BLB}<span class="qm">&ldquo;</span><p>EKASA was built on the belief that every individual already carries <b class="hl">powerful potential</b> within.</p><div class="who"><b>Ar. Poonam Jain</b><small>Founder</small></div></div></div>
<div class="stats rv"><div class="stat"><b data-to="2">2</b><span>Programs, one ecosystem</span></div><div class="stat"><b data-to="100" data-suf="%">100%</b><span>Confidential counselling</span></div><div class="stat"><b>Jaipur</b><span>Local practice in Mansarovar</span></div></div>
</div></section>

<section class="alt glassy">{BL}<div class="wrap">
<div class="grid vm stag">
<div class="card vm-card"><span class="eyebrow" style="align-self:flex-start">Our vision</span><p class="vm-text">To bring a positive and progressive change in the world by empowering every individual to become a better version of themselves and lead a happier, healthier, more productive and fulfilling life.</p></div>
<div class="card accent vm-card"><span class="eyebrow" style="align-self:flex-start;color:var(--ink)">Our mission</span><p class="vm-text">To unlock human potential through self-awareness and personalised guidance, empowering every individual to live happier, grow stronger and become better every day.</p></div>
</div></div></section>

<section><div class="wrap">
<div class="head rv"><span class="eyebrow">The name</span><h2>Five words, one <em>method</em></h2></div>
<div class="pillars stag">
{"".join(f'<div class="pillar"><b>{a}</b><span>{b}</span></div>' for a,b in zip("EKASA",["Emotional","Knowledge","Aptitude","Strength","Awareness"]))}
</div></div></section>

<section class="alt"><div class="wrap">
<div class="head rv"><span class="eyebrow">Founder's message</span><h2>The people behind <em>EKASA</em></h2><p class="lead">Emotional &middot; Knowledge &middot; Aptitude &middot; Strength &middot; Awareness - the five words behind the name.</p></div>
<div class="grid g2 stag founders" style="max-width:820px;margin:0 auto">
<div class="person"><img src="img/founder-poonam.jpg" alt="Ar. Poonam Jain"><div class="cap"><i class="role">Founder</i><b>Ar. Poonam Jain</b><span>Guided by emotional strength and purposeful clarity.</span></div></div>
<div class="person"><img src="img/founder-amit.png" alt="Ar. Amit Khandelwal"><div class="cap"><i class="role">Founder</i><b>Ar. Amit Khandelwal</b><span>Helps people reconnect with themselves through guided assessments and healing.</span></div></div>
</div>
<div class="head rv" style="margin-top:72px"><span class="eyebrow">Our experts</span><h2>The guides behind your <em>report</em></h2></div>
<div class="grid g2 stag" style="max-width:820px;margin:0 auto">
<div class="card expert"><span class="init-sm">AS</span><div><h3>Anil Sinha</h3><p>Quantum Healer</p></div></div>
<div class="card expert"><span class="init-sm">VG</span><div><h3>Vijay Goyal</h3><p>Astrologer &amp; Numerologist</p></div></div>
</div>
</div></section>

<section><div class="wrap">
<div class="head rv"><span class="eyebrow">Find us</span><h2>Where we <em>are</em></h2></div>
<div class="grid g2 rv" style="align-items:stretch"><div class="map"><iframe title="EKASA location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAP_EMBED}" style="width:100%;height:100%;min-height:260px;border:0;border-radius:inherit;"></iframe></div>
<div class="card"><h3>Arch Point Wellness Pvt. Ltd.</h3><p>92/64, Patel Marg, Sector 9, Mansarovar, Jaipur 302020</p><p>Use the map to find the clinic and book your visit with confidence.</p><div style="margin-top:auto">{btn("Get directions", "https://maps.google.com/?q=92/64+Patel+Marg+Sector+9+Mansarovar+Jaipur+302020", "btn-primary")}</div></div></div>
</div></section>
''' + band("Ready to <em>begin?</em>")

# ---------------- FAQ
with open("faq.json", encoding="utf-8") as faq_file:
    faqs = json.load(faq_file)
def faq_item(item, index):
    verify = f'<!-- VERIFY: {item["verify"]} -->' if item.get("verify") else ""
    return f'<details class="faq-item"{" open" if index == 0 else ""}><summary>{item["question"]}</summary><div><p>{item["answer"]}</p>{verify}</div></details>'
items = "".join(faq_item(item, i) for i, item in enumerate(faqs))
faq_schema = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": item["question"], "acceptedAnswer": {"@type": "Answer", "text": item["answer"]}} for item in faqs]}, ensure_ascii=False)
faq = head("FAQ", "Questions, <em>answered.</em>", "Everything about assessments and counselling. Tap a question to open it.") + f'''
<section style="padding-top:24px"><div class="wrap"><div class="faq-wrap">
<div class="faq-side rv left"><div class="card accent"><h3 style="font-size:30px;letter-spacing:-.03em">Still have questions?</h3><p>We reply within a day.</p><div style="margin-top:8px">{btn("Contact us", "contact.html", "btn-light")}</div></div></div>
<div class="faq-list stag">{items}</div></div></div></section>
<script type="application/ld+json">{faq_schema}</script>
'''

# ---------------- RESOURCES
def post(ic_, t, excerpt, cls=""):
    return f'<article class="card post {cls}"><div class="top"><svg viewBox="0 0 24 24">{ic_}</svg></div><div class="txt"><div class="meta">{"<span class=tag>Featured</span>" if cls else ""}<span class="tag" style="opacity:.8">Guide</span></div><h3>{t}</h3><p>{excerpt}</p></div></article>'
PEN = '<path d="M4 20l4-1L19 8a2.1 2.1 0 00-3-3L5 16l-1 4zM14 7l3 3"/>'
SEED = '<path d="M12 21v-9M12 12c0-4-3-6-7-6 0 4 3 6 7 6zM12 14c0-3 2.5-5 6-5 0 3-2.5 5-6 5z"/>'
FLAME = '<path d="M12 3c1 4 5 5 5 10a5 5 0 01-10 0c0-2 1-3 2-4 0 2 1 3 2 3 0-4-1-6 1-9z"/>'
CHAT = '<path d="M4 5h16v11H9l-5 4V5z"/>'
res = head("Resources", "Notes on getting <em>clear.</em>", "Practical reads on self-discovery, counselling, burnout, and decision-making.") + f'''
<section style="padding-top:24px"><div class="wrap"><div class="grid g3 stag">
{post(PEN, "What Your Report Actually Tells You", "A plain-language guide to reading the insights in your assessment and deciding what to do next.", "feature")}
{post(SEED, "Seed or Flower: How to Choose", "A simple comparison for people who want the right starting point for self-discovery.")}
{post(FLAME, "Burnout Doesn't Look Like You Think", "Early signs, hidden patterns, and the point where a conversation helps more than silence.")}
{post(CHAT, "Talking to Your Teenager About Strengths, Not Grades", "A better way to open a strengths-first conversation at home.")}
</div></div></section>
''' + band("Rather talk it <em>through?</em>")

# ---------------- TESTIMONIALS
tm = head("Stories", "Real people. <em>Real results.</em>", "Stories from people who used EKASA Seed, Flower, and Dost to find clarity.") + f'''
<section class="glassy" style="padding-top:24px">{BL}<div class="wrap"><div class="masonry stag">
{quote("EKASA helped me uncover my strengths and gain real clarity on my own capabilities. Now I feel more empowered to take on bigger things.", "Tanya Maniktala", "Actress", "accent", "tanya.jpg")}
{quote("From HRV and brain tapping to diet reading, the sessions were deeply enriching. I highly recommend EKASA.", "Ms. Pratima Naithani", "Ex President, Laghu Udyog Bharti, Jaipur")}
{quote("I was impressed by the blend of science, technology, and holistic techniques used for healing.", "Capt. Vineet Ranawat", "Manager, Kanha Shanti Vanam")}
{quote("I went in overwhelmed and left with a much clearer mind and a sense of calm. It genuinely helped me.", "Anushka Srivastava", "HR Executive")}
{quote("I left the session feeling heard, understood, and lighter than when I walked in.", "Dhanshree", "Interior Designer")}
{quote("I finally have a space where I don't have to explain myself before being understood.", "Khusbu", "Design Expert")}
</div></div></section>
''' + band("Your story could <em>start</em> here.")

# ---------------- CONTACT
IC = {
 "ph": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>',
 "ml": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "pin": '<path d="M12 21s7-6.5 7-12a7 7 0 10-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 "clk": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'}
contact = head("Contact", "Talk to <em>EKASA.</em>", "Call, WhatsApp, or send an enquiry. We reply within a day.") + f'''
<section style="padding-top:24px"><div class="wrap"><div class="contact-grid">
<div class="card rv left" style="padding:40px"><h3 style="font-size:30px;letter-spacing:-.03em">Book a consultation in Jaipur</h3>
<form id="enquiry">
<div class="frow"><label>Name<input name="name" required autocomplete="name"></label><label>Email<input type="email" name="email" required autocomplete="email"></label></div>
<div class="frow"><label>Phone number<input type="tel" name="phone" autocomplete="tel"></label><label>I'm interested in<select name="interest"><option>EKASA Assessment</option><option>EKASA Dost</option><option>General Enquiry</option></select></label></div>
<label>Message<textarea name="message"></textarea></label>
<button class="btn btn-primary" type="submit" style="align-self:flex-start">Send enquiry{AR}</button>
<p class="note">Prefer not to call? Use this form and we’ll reply by phone, WhatsApp, or email.</p>
<p class="ok" id="ok" role="status">Online enquiries are not connected yet. Please call +91 96943 00555 or email contact@ekasa.in.</p>
</form></div>
<div class="grid" style="gap:16px">
<div class="card rv" style="padding:12px 28px"><div class="crow">{ic(IC["ph"])}<div><b>Phone / WhatsApp</b><a href="tel:+919694300555">+91 96943 00555</a></div></div><div class="crow">{ic(IC["ml"])}<div><b>Email</b><a href="mailto:contact@ekasa.in">contact@ekasa.in</a></div></div><div class="crow">{ic(IC["pin"])}<div><b>Address</b><span>Arch Point Wellness Pvt. Ltd., 92/64, Patel Marg, Sector 9, Mansarovar, Jaipur 302020</span></div></div><div class="crow">{ic(IC["clk"])}<div><b>Hours</b><span>Mon&ndash;Sat, 11am&ndash;5pm</span></div></div></div>
<div class="map rv"><iframe title="EKASA contact map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAP_EMBED}" style="width:100%;height:100%;min-height:260px;border:0;border-radius:inherit;"></iframe></div>
</div></div></div></section>
''' + band("Your clarity, one message <em>away.</em>", '<p class="crisis" style="color:rgba(255,255,255,.8)"><b style="color:#fff">Not for crisis situations.</b> Call Tele-MANAS 14416 or 112.</p>')

out = {
 "index": ("EKASA Jaipur | Self-Discovery Assessments & Counselling", "Self-discovery assessments, confidential counselling, and practical clarity in Jaipur by EKASA (Arch Point Wellness Pvt. Ltd.). Read a sample EKASA Flower report as a 3D book.", home),
 "about": ("About EKASA Jaipur | Founders, Vision & Mission", "EKASA by Arch Point Wellness: our vision, mission, founders and experts, and the five words behind the name.", about),
 "faq": ("EKASA FAQ | Seed, Flower & Dost", "Get answers about EKASA Seed, Flower, and Dost, including what to expect, confidentiality, pricing, and how the process works.", faq),
 "resources": ("EKASA Resources | Self-Discovery & Counselling Guides", "Practical guides on assessment, counselling, burnout, and self-awareness from EKASA Jaipur.", res),
 "testimonials": ("EKASA Testimonials | Stories from Self-Discovery & Counselling", "Read stories from people who used EKASA Seed, Flower, and Dost for clearer decisions and confidential support.", tm),
 "contact": ("Contact EKASA Jaipur | Book a Consultation", "Contact EKASA in Jaipur to book a self-discovery assessment or confidential counselling session. Call, WhatsApp, or send an enquiry.", contact),
}
REPORT_JS = '\n<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js" defer></script>\n<script src="js/report.js" defer></script>'
for k, (t, d, b) in out.items():
    open(f"{k}.html", "w").write(shell(k, t, d, b, scripts=REPORT_JS if k == "index" else ""))
open("404.html", "w", encoding="utf-8").write(shell("404", "Page not found | EKASA", "The page you requested could not be found.", head("404", "That page <em>moved.</em>", "Let's get you back to EKASA.") + f'<section><div class="wrap" style="text-align:center">{btn("Return home", "index.html")}</div></section>'))

# ---------------- STANDALONE REPORT PAGE (separate, no site menu or sections)
def standalone_report():
    sec = report_sec
    i = sec.index('<div class="bookwrap'); j = sec.index('<p class="note"')
    book = sec[i:j].replace(' rv zoom', '')
    k = sec.index('<div class="reader"'); reader = sec[k:sec.rindex('</section>')]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>EKASA Flower Report | E-Report by Arch Point Wellness</title>
<meta name="description" content="The EKASA Flower sample report as a 3D e-book. Turn every page, read any page full size. EKASA by Arch Point Wellness, Jaipur.">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{SITE_URL}/ekasa-report.html">
<meta property="og:site_name" content="EKASA">
<meta property="og:type" content="website">
<meta property="og:title" content="EKASA Flower Report: the e-version">
<meta property="og:description" content="Turn the pages of the EKASA Flower report in 3D.">
<meta property="og:url" content="{SITE_URL}/ekasa-report.html">
<meta property="og:image" content="report/p-01.jpg">
<meta name="theme-color" content="#4F1519">
<link rel="icon" href="img/ekasa-wordmark.png">
<link rel="preload" href="fonts/InterTight-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
</head>
<body class="solo">
<header class="solo-top">
<a class="solo-logo" href="index.html" aria-label="EKASA website"><img src="img/ekasa-wordmark.png" alt="EKASA" width="103" height="30"></a>
<div class="solo-title"><b>EKASA <em>Flower</em> Report</b><span>e-version · sample report</span></div>
<div class="solo-acts">{btn("Brochure", BROCHURE, "btn-ghost btn-sm").replace('<a ', '<a download ', 1)}{btn("Book assessment", FP, "btn-primary btn-sm")}</div>
</header>
<main id="main" class="solo-main">
<section class="report-sec solo-book" id="report">
{book}
{reader}
</section>
</main>
<footer class="solo-foot">EKASA by Arch Point Wellness Pvt. Ltd. &middot; 92/64, Patel Marg, Mansarovar, Jaipur &middot; <a href="tel:+919694300555">+91 96943 00555</a> &middot; <a href="index.html">Visit the EKASA website</a></footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js" defer></script>
<script src="js/report.js" defer></script>
</body>
</html>"""
open("ekasa-report.html", "w", encoding="utf-8").write(standalone_report())

urls = [f"{SITE_URL}/" if k == "index" else f"{SITE_URL}/{k}.html" for k in out] + [f"{SITE_URL}/ekasa-report.html"]
open("sitemap.xml", "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{url}</loc></url>\n' for url in urls) + '</urlset>\n')
open("robots.txt", "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
print("ok")
