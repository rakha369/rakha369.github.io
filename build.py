#!/usr/bin/env python3
"""Builds the static site. Edit the content below, then run: python3 build.py"""
from html import escape as e
from pathlib import Path
import hashlib

ROOT = Path(__file__).parent
VER = hashlib.md5((ROOT/"assets/styles.css").read_bytes()+(ROOT/"assets/site.js").read_bytes()).hexdigest()[:8]
EMAIL = "ammmayasser@gmail.com"
PHONE = "+971 56 310 1572"
PHONE_TEL = "+971563101572"
LINKEDIN = "https://www.linkedin.com/in/ammar-rakha/"
RESUME = "/assets/Ammar_Rakha_CV.pdf"
BOOKING = "https://calendar.google.com/calendar/appointments/schedules/AcZssZ1Z07f9KlRQvCGbkPbzP6X5hbBIoga4ektjltDZhV3RY22hpIMsdf7-obQiCbmGB7JIDT0TymBt"  # Google Calendar booking page: Coffee with Ammar

NAV = [("about", "About"), ("experience", "Experience"), ("projects", "Projects"),
       ("awards", "Awards"), ("education", "Education"), ("contact", "Contact")]

# ---------------------------------------------------------------- layout
def page(slug, title, body, desc="Ammar Rakha — engineer, researcher and product builder.", extra_head=""):
    links = "".join(
        f'<a href="/{s}/"{" aria-current=page" if slug.split("/")[0] == s else ""}>{n}</a>' for s, n in NAV)
    foot = "".join(f'<a href="/{s}/">{n}</a>' for s, n in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#f3f8ff">
<meta name="description" content="{e(desc)}">
<title>{e(title)}</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%2319b8ff'/%3E%3Ctext x='32' y='43' font-family='Arial' font-weight='900' font-size='28' text-anchor='middle' fill='%23171411'%3EAR%3C/text%3E%3C/svg%3E">
<link rel="preload" href="/assets/fonts/bricolage-grotesque-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/styles.css?v={VER}">{extra_head}
</head>
<body>
<div class="shell">
<header class="site-header">
  <div class="site-header-inner">
    <a class="brand-mark" href="/" aria-label="Home">AR</a>
    <nav aria-label="Main">{links}</nav>
    <div class="header-actions">
      <a class="lang-switch" href="/ar/{'' if slug in ('', '404') else slug + '/'}" lang="ar" hreflang="ar">رمسة</a>
      <a class="resume-link" href="{RESUME}" target="_blank" rel="noopener">Resume</a>
      <button class="nav-toggle" aria-expanded="false" type="button">Menu</button>
    </div>
  </div>
</header>
<main>
{body}
</main>
{site_footer("en", foot, slug == "")}
</div>
<script src="/assets/vendor/gsap.min.js" defer></script>
<script src="/assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="/assets/site.js?v={VER}" defer></script>
</body>
</html>
"""

def write(slug, html):
    path = ROOT / (slug + "/index.html" if slug else "index.html")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")

def head(kicker, h1, lede="", crumbs=None):
    c = ""
    if crumbs:
        c = '<p class="crumbs">' + " / ".join(f'<a href="{h}">{e(t)}</a>' for t, h in crumbs) + "</p>"
    l = f'<p class="lede">{lede}</p>' if lede else ""
    return f'<section class="page-head">{c}<h1>{h1}</h1>{l}</section>'

def bullets(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

SHOW_SLOTS = True  # photo frames stay visible (set False to hide empty ones)
FEATURED = {"dg-collar", "raktech-sports"}  # projects shown larger in the grid

def slot(title, note, cls=""):
    if not SHOW_SLOTS:
        return ""
    return f'<div class="media-slot {cls}"><strong>{e(title)}</strong><p>{e(note)}</p></div>'

CHIP_SVG = """<svg viewBox="0 0 400 500" role="img" aria-label="Illustration of a circuit board with a chip labelled AR">
<defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.5" fill="#0a1633" opacity=".16"/></pattern></defs>
<rect width="400" height="500" fill="#19b8ff"/><rect width="400" height="500" fill="url(#dots)"/>
<g fill="none" stroke="#004cfe" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
<path d="M0 95h70l30 30h28"/><path d="M0 175h128"/><path d="M0 345h60l40-40h28"/><path d="M400 85h-60l-30 40h-38"/><path d="M400 215h-128"/><path d="M400 395h-70l-40-50h-18"/><path d="M165 0v105"/><path d="M240 0v50l-20 20v35"/><path d="M180 500v-100"/><path d="M250 500v-50l-20-20v-30"/></g>
<g fill="#f3f8ff" stroke="#0a1633" stroke-width="4"><circle cx="70" cy="95" r="9"/><circle cx="60" cy="345" r="9"/><circle cx="340" cy="85" r="9"/><circle cx="330" cy="395" r="9"/><circle cx="165" cy="22" r="9"/><circle cx="250" cy="455" r="9"/></g>
<rect x="137" y="114" width="146" height="296" fill="#0a1633"/>
<rect x="128" y="105" width="146" height="296" fill="#211d18" stroke="#0a1633" stroke-width="4"/>
<g fill="#d9d2c2" stroke="#0a1633" stroke-width="3">
<rect x="110" y="130" width="18" height="11"/><rect x="110" y="170" width="18" height="11"/><rect x="110" y="210" width="18" height="11"/><rect x="110" y="250" width="18" height="11"/><rect x="110" y="290" width="18" height="11"/><rect x="110" y="330" width="18" height="11"/><rect x="110" y="370" width="18" height="11"/>
<rect x="274" y="130" width="18" height="11"/><rect x="274" y="170" width="18" height="11"/><rect x="274" y="210" width="18" height="11"/><rect x="274" y="250" width="18" height="11"/><rect x="274" y="290" width="18" height="11"/><rect x="274" y="330" width="18" height="11"/><rect x="274" y="370" width="18" height="11"/></g>
<circle class="led" cx="150" cy="128" r="7" fill="#19b8ff"/>
<text x="201" y="262" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="900" font-size="72" fill="#f3f8ff">AR</text>
<text x="201" y="298" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="800" font-size="14" fill="#19b8ff">RAKHA-01</text>
<text x="201" y="320" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="12" fill="#bfb29c">IoT · AI · FPGA · BI</text>
</svg>"""


# ---------------------------------------------------------------- shared partials
MAP_TXT = {
    "en": dict(ARIA="Illustrated map of the United Arab Emirates with a pin on Dubai", TITLE="UNITED ARAB EMIRATES",
               ABU="ABU DHABI", SHJ="SHARJAH", RAK="RAS AL KHAIMAH", FUJ="FUJAIRAH", AIN="AL AIN", TAG="Dubai · I’m here", TAGW="96", TAGX="48", DXB="Dubai", CABU="Abu Dhabi", CAIN="Al Ain",
               CAP="Dubai", ARQ="Argoub Al Sedirah, 1968",
               ARQALT="The late Sheikh Zayed bin Sultan Al Nahyan and the late Sheikh Rashid bin Saeed Al Maktoum, may their souls rest in peace, 1968"),
    "ar": dict(ARIA="خريطة مرسومة للإمارات العربية المتحدة وعليها دبوس في دبي", TITLE="الإمارات العربية المتحدة",
               ABU="أبوظبي", SHJ="الشارقة", RAK="رأس الخيمة", FUJ="الفجيرة", AIN="العين", TAG="دبي · أنا هني", TAGW="84", TAGX="42", DXB="دبي", CABU="أبوظبي", CAIN="العين",
               CAP="دبي", ARQ="عرقوب السديرة، 1968",
               ARQALT="المغفور لهما الشيخ زايد بن سلطان آل نهيان والشيخ راشد بن سعيد آل مكتوم، طيّب الله ثراهما، 1968"),
}
SAYING = {"en": "Dubai, home of the living.", "ar": "دبي دار الحي"}

FOOT_TXT = {
    "en": ("Based in Dubai, UAE", "Valid UAE visa · open to work across the Emirates.", "© Ammar Yasser Rakha"),
    "ar": ("ساكن في دبي، الإمارات", "فيزا إماراتية سارية · جاهز أشتغل في أي إمارة.", "© عمّار بن ياسر"),
}

def uae_map(lang):
    svg = (ROOT / "partials/uae_map.svg").read_text()
    for k, v in MAP_TXT[lang].items():
        svg = svg.replace("{" + k + "}", e(v))
    return svg

def dubai_map(lang):
    t = MAP_TXT[lang]
    svg = (ROOT / "partials/dubai_map.svg").read_text()
    for k, v in t.items():
        svg = svg.replace("{" + k + "}", e(v))
    card = (ROOT / "partials/dubai_postcard.svg").read_text()
    arq = f'<figure class="dxb-photo dxb-arq"><img src="/assets/zayed/zayed-rashid-1968.jpg" alt="{e(t["ARQALT"])}" width="740" height="320" loading="lazy"><figcaption>{e(t["ARQ"])}</figcaption></figure>'
    return f"""<div class="dxb">{svg}{arq}<figure class="dxb-photo dxb-dubai">{card}<figcaption>{e(t["CAP"])}</figcaption></figure></div>"""

def site_footer(lang, nav_html, with_map=False):
    a, b, c = FOOT_TXT[lang]
    return f"""<footer class="site-footer{' has-map' if with_map else ''}">
  <div class="foot-copy">
    <p class="section-kicker">{e(a)}</p>
    <p class="foot-saying">{e(SAYING[lang])}</p>
    <p class="foot-line">{e(b)}</p>
    <nav aria-label="Footer">{nav_html}</nav>
    <p class="foot-copyright">{e(c)}</p>
  </div>
  {f'<div class="footer-map">{dubai_map(lang)}</div>' if with_map else ''}
</footer>"""

COFFEE_TXT = {
    "en": dict(label="Contact me", title="Coffee is the language that brings us together..",
               sub="Let’s grab a coffee, talk shop, and cook up something special together.",
               cta="Book your coffee", subject="Coffee%20chat",
               aria="Illustration of an Arabic coffee dallah pouring into a finjan, with a second finjan and a bowl of dates",
               note="Arabic (native) · English (B2)", li="LinkedIn", more="More ways to reach me →"),
    "ar": dict(label="تواصل ويّاي", title="الْقَهْوَةُ لُغَةٌ تَجْمَعُنَا..",
               sub="خلّنا نتقهوى ونسولف كيف بنتعاون ونطلع بشي مميّز.",
               cta="احجز قهوتك", subject="%D8%AD%D8%AC%D8%B2%20%D9%82%D9%87%D9%88%D8%A9",
               aria="رسمة دلّة قهوة عربية تصب في فنجان، ويمّها فنجان ثاني وطبق تمر",
               note="العربي (اللغة الأم) · الإنجليزي (B2)", li="لينكدإن", more="طرق ثانية للتواصل ←"),
}

# One wording for Sheikh Zayed everywhere on the site, with the dua
ZAYED = {"en": "The late Sheikh Zayed bin Sultan Al Nahyan, may his soul rest in peace", "ar": "المغفور له الشيخ زايد بن سلطان آل نهيان، طيّب الله ثراه"}

LANTERN_TXT = {
    "en": dict(q="Education is like a lantern which lights your way in a dark alley.",
               who=ZAYED["en"], alt=ZAYED["en"]),
    "ar": dict(q="التعليم مثل المصباح، ينير لك طريقك في الزقاق المظلم.",
               who=ZAYED["ar"], alt=ZAYED["ar"]),
}

WORK_TXT = {
    "en": dict(q="If each of us is sincere in his work, that work will live on through the years, for the generations to come.",
               who=ZAYED["en"], alt=ZAYED["en"] + ", with his falcon"),
    "ar": dict(q="إذا أخلص كل منّا في عمله فإن هذا العمل سوف يبقى مخلداً على مر السنين وللأجيال القادمة.",
               who=ZAYED["ar"], alt=ZAYED["ar"] + "، ومعه صقره"),
}


DUNES_SVG = """<svg class="dunes" viewBox="0 0 1200 220" preserveAspectRatio="none" aria-hidden="true"><path d="M0 120C160 70 300 70 470 110S820 160 1000 100 1200 90 1200 90V220H0Z" fill="#f4dcc1"/><path d="M0 160C200 120 360 130 560 160S900 190 1200 140V220H0Z" fill="#19b8ff" opacity=".55"/><path d="M0 190C260 170 520 178 760 196S1060 206 1200 186V220H0Z" fill="#e7b15a"/><path d="M0 120C160 70 300 70 470 110S820 160 1000 100 1200 90 1200 90" fill="none" stroke="#171411" stroke-width="3"/></svg>"""

def work_quote(lang):
    t = WORK_TXT[lang]
    words = "".join(f'<span class="w">{e(x)}</span> ' for x in t["q"].split())
    return f"""<section class="dune-sec" aria-label="{e(t['who'])}">
  {(ROOT / "partials/falcon.svg").read_text()}
  <div class="dune-inner">
    <figure class="zayed-card falcon-card"><img src="/assets/zayed/zayed-falcon.jpg" alt="{e(t['alt'])}" width="788" height="1178" loading="lazy"></figure>
    <blockquote class="dq">
      <p class="dq-text">{words}</p>
      <footer class="lq-who dq-who">{e(t['who'])}</footer>
    </blockquote>
  </div>
  {DUNES_SVG}
</section>"""

def lantern_quote(lang):
    t = LANTERN_TXT[lang]
    art = (ROOT / "partials/lantern.svg").read_text()
    return f"""<section class="lantern-sec" aria-label="{e(t['who'])}">
  {(ROOT / "partials/alley.svg").read_text()}
  <div class="lantern-inner">
    <blockquote class="lq">
      <p class="lq-text"><span class="lq-dim">{e(t['q'])}</span><span class="lq-lit" aria-hidden="true">{e(t['q'])}</span></p>
      <footer class="lq-who">{e(t['who'])}</footer>
    </blockquote>
    <figure class="zayed-card"><img src="/assets/zayed/zayed-portrait.jpg" alt="{e(t['alt'])}" width="393" height="1098" loading="lazy"></figure>
  </div>
  <div class="lantern" aria-hidden="true"><div class="lantern-glow"></div>{art}</div>
</section>"""

def coffee_section(lang, page_title=True):
    t = COFFEE_TXT[lang]
    tag = "h1" if page_title else "h2"
    pre = "/ar" if lang == "ar" else ""
    art = (ROOT / "partials/dallah.svg").read_text().replace("{ARIA}", e(t["aria"]))
    if page_title:
        extra = f"""<div class="contact-actions">
      <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>
      <a href="tel:{PHONE_TEL}" dir="ltr">{PHONE}</a>
      <a class="li" href="{LINKEDIN}" target="_blank" rel="noopener">{t['li']}</a>
    </div>
    <p class="contact-note">{t['note']}</p>"""
    else:
        extra = f'<p class="contact-note"><a class="text-link" href="{pre}/contact/">{t["more"]}</a></p>'
    return f"""<section class="contact-section{'' if page_title else ' is-home'}">
  <div>
    
    <{tag} class="coffee-title">{t['title']}</{tag}>
    <p class="coffee-sub">{t['sub']}</p>
    <a class="coffee-cta" href="{BOOKING}" target="_blank" rel="noopener">{t['cta']}</a>
    <div class="gahwa-wrap"><div class="contact-art">{art}</div></div>
    {extra}
  </div>
</section>"""

# ---------------------------------------------------------------- content
JOBS = [
    dict(w="Jun 2026", t="Technical & Business Projects Judge", o="WE Applied Technology Schools · Tanta, Egypt",
         b=["Evaluated 100 Grade 10 and 11 projects across software development, networking and IoT, scoring technical implementation, functionality, innovation and scalability.",
            "Assessed business feasibility and Business Model Canvases alongside engineering quality, then gave student teams actionable technical and commercial feedback."],
         ph="Judging day at WE Schools"),
    dict(w="Dec 2025 – Mar 2026", t="Startup Incubator Participant", o="Orange Corners Egypt · Dakahlia · Hybrid",
         b=["Completed the Orange Corners Dakahlia Incubation Programme with DG Collar, the IoT and AI cattle-monitoring solution.",
            "Covered entrepreneurship training, mentorship, business-model development and market validation."],
         ph="Orange Corners cohort"),
    dict(w="Mar 2024 – May 2025", t="Business Developer", o="Dignotix · Remote, Egypt",
         b=["Developed the business model and commercialization plan for a low-cost medical-analysis device combining AI and nanotechnology, built for resource-constrained hospitals.",
            "Contributed to the business plan that placed 1st globally at Startup Grind Global Conference 2025, after nine elimination rounds and 2,200+ teams."],
         ph="Dignotix at Startup Grind"),
    dict(w="Jun 2023 – Jun 2024", t="Regional Judge & Instructor", o="Intel ISEF · Mansoura, Egypt",
         b=["Judged student research projects at STEM School, Delta International Schools and El Salam Private Language Schools.",
            "Delivered hands-on Scratch, App Inventor, Arduino, Python and data-analysis training to 100+ students.",
            "Taught foundational statistics, data cleaning and data visualization so students could interpret and communicate results."],
         ph="Teaching an Arduino session"),
]

TRAIN = [
    ("Sep 2023", "Project Management Trainee", "AmCham Egypt",
     "Practical training in project planning, risk management, stakeholder analysis, software development and user-centered design, plus partnerships, licensing, marketing and team management."),
    ("Aug – Sep 2023", "Business Intelligence Trainee", "Information Technology Institute (ITI)",
     "Built end-to-end BI solutions with SQL, ETL and Power BI; wrote and optimized advanced SQL queries for analysis and reporting."),
    ("Aug – Sep 2023", "AI Trainee", "Huawei ICT Academy Egypt",
     "Scored 900/1000 on the HCIA-AI V3.0 mock exam and earned top-achiever recognition from the Faculty Dean and the Huawei representative."),
    ("Jul – Sep 2023", "AI Trainee", "Instant Software Solutions",
     "Built NLP projects in movie recommendation and Twitter sentiment analysis, alongside work on retrieval-augmented generation and large language models."),
    ("Sep – Nov 2022", "Data Scientist Trainee", "Orange Digital Center Egypt",
     "Selected as 1 of 60 from 3,000+ applicants. Applied machine learning to an agricultural use case and took 2nd place in the final project."),
    ("Jul – Aug 2022", "Hardware Maintenance Trainee", "Life Medical Equipment · Abu Dhabi",
     "Studied operation and maintenance of DVT-2600, DTS-3000 and radiofrequency ablation systems."),
]

PROJECTS = [
    dict(slug="dg-collar", name="DG Collar", mark="DG", kind="AgriTech · IoT + AI",
         lede="A smart collar that tracks cattle health and activity to detect heat and pin down the right insemination timing.",
         meta=["AgriTech", "Team Leader", "Graduation project · 2024", "Incubated at Orange Corners"],
         stack=["IoT", "AI", "Embedded hardware", "Business model"],
         chapters=[
             ("brief", "Brief", "What this is trying to fix.",
              "<p>Getting cattle insemination timing right depends on spotting heat at the right moment. DG Collar addresses that with continuous health and activity tracking and heat detection, using IoT and AI.</p>"),
             ("built", "Built", "What we built.",
              bullets(["A monitoring solution for continuous health and activity tracking of cattle.",
                       "Heat detection powered by AI on top of the IoT data stream.",
                       "Graduation project: <b>Smart Cattle Monitoring System Using IoT and AI for Heat Detection</b> at Mansoura University."])),
             ("business", "Business", "Not just a graduation slide.",
              bullets(["Raised <b>EGP 75,000+</b> in non-equity funding.",
                       "Developed the business model to support the commercial feasibility of the design.",
                       "Completed the <b>Orange Corners Dakahlia Incubation Programme</b> (Dec 2025 – Mar 2026): entrepreneurship training, mentorship, business-model development and market validation."])),
             ("results", "Results", "Proof, not vibes.",
              bullets(["Graduation project graded <b>Excellent</b>.",
                       "<b>Best Graduation Project</b>, Egyptian Engineers Syndicate, among 600+ teams.",
                       "<b>Best Integrated Output</b>, IEEE and NTRA 2024, among 100+ teams."])),
         ]),
    dict(slug="sheblanga", name="Sheblanga", mark="SH", kind="Space data · Solar",
         lede="NASA solar-radiation data turned into a renewable-energy plan. It took 1st place at NASA Space Apps Mansoura 2021.",
         meta=["1st Place", "Team Leader", "NASA Space Apps Mansoura", "Oct 2021"],
         stack=["NASA data", "Data analysis", "AI reporting", "IoT", "Solar energy"],
         chapters=[
             ("brief", "Brief", "Where should the sun do the work?",
              "<p>Sheblanga used NASA solar-radiation data and renewable-energy planning to assess how suitable a location is for solar energy, with AI-enabled analytical reporting and technical coordination.</p>"),
             ("ideas", "Concepts", "What we proposed.",
              bullets(["Smart solar tracking.", "Wireless energy charging.", "IoT and AI integration."])),
             ("requirements", "Requirements", "The numbers that make it real.",
              "<p>Aligned requirements for solar suitability, solar panels, battery capacity and indicative system costs.</p>"),
             ("results", "Result", "How it ended.",
              '<p class="dossier-pull">1st Place, NASA Space Apps 2021, Mansoura.</p>'),
         ]),
    dict(slug="eureka", name="Eureka", mark="EU", kind="Space data · Climate",
         lede="NASA airborne-campaign data used to read regional climate patterns and find candidate sites for renewable-energy stations.",
         meta=["Top Finalist Stage", "Team Leader", "NASA Space Apps Cairo", "2022"],
         stack=["NASA airborne data", "Climate analysis", "Renewable energy"],
         chapters=[
             ("brief", "Brief", "The challenge.",
              "<p>Challenge: <b>Making the Most of NASA's Airborne Data</b>. The team analysed NASA airborne-campaign data to explore regional climate patterns and identify potential locations for renewable-energy stations.</p>"),
             ("team", "Team", "Five people, one submission.",
              bullets(["Led a 5-member team.", "Coordinated the project proposal, team contributions and video submission.", "Coordinated the analysis of the airborne-campaign data."])),
             ("results", "Result", "How far it went.",
              '<p class="dossier-pull">Reached the Top Finalist Stage at NASA Space Apps Cairo 2022.</p>'),
         ]),
    dict(slug="nafees-ai", name="NaFees AI", mark="NF", kind="EdTech · Generative AI",
         lede="An EdTech startup, formerly Anatomy Lab, that keeps showing up on podiums.",
         meta=["EdTech", "Startup", "Formerly Anatomy Lab"],
         stack=["Generative AI", "Education"],
         chapters=[
             ("results", "Results", "The track record.",
              bullets(["<b>2nd Place</b>, Startup Track, EUI Generative AI for Education Hackathon 2026: one of 32 finalist teams out of 228 teams and 1,000 registrations.",
                       "<b>Best EdTech Startup of the Year 2024</b>."])),
         ]),
    dict(slug="raktech-sports", name="RakTech Sports", mark="RT", kind="SportsTech",
         lede="A sports-tech startup that took 1st place at the Ministry of Youth and Sports Incubator.",
         meta=["SportsTech", "Startup"],
         stack=["Sports performance"],
         chapters=[
             ("results", "Results", "The track record.",
              bullets(["<b>1st Place</b>, Ministry of Youth and Sports Incubator, among 90+ startups."])),
         ]),
    dict(slug="alu-fpga", name="ALU on FPGA", mark="ALU", kind="Digital design · FPGA",
         lede="An Arithmetic Logic Unit, the part of a computer that does the arithmetic and the logic, designed as a team on a Digilent Basys 2 FPGA kit.",
         meta=["Academic project", "Team", "Sep 2021"],
         stack=["FPGA", "Digilent Basys 2", "Digital logic", "Digital electronics"],
         chapters=[
             ("brief", "Brief", "From concept to hardware.",
              "<p>The ALU is the functional unit of a digital computer that carries out arithmetic and logic operations. This project turned that concept into a hardware design on an FPGA platform.</p>"),
             ("built", "Built", "How.",
              bullets(["Designed as a team on the Digilent Basys 2 FPGA kit.", "Applied digital electronics and digital logic concepts from the training track."])),
         ]),
    dict(slug="solar-distillation", name="Solar Water Distillation", mark="H₂O", kind="Renewables · Water",
         lede="Using solar energy for portable water distillation: renewable energy, water treatment and practical hardware in one project.",
         meta=["Intel ISEF", "2016 – 2018"],
         stack=["Solar energy", "Water treatment", "Hardware"],
         chapters=[
             ("brief", "Brief", "Where it started.",
              "<p>Explored the use of solar energy for portable water distillation, connecting renewable energy, water treatment and practical hardware engineering.</p>"),
             ("results", "Result", "How it did.",
              '<p class="dossier-pull">1st Place, Intel ISEF, Gharbia Governorate Regional Competition.</p>'),
         ]),
]

AWARDS = [
    ("1", "Startup Grind Global Conference 2025", "Global · Dignotix · contributed to the business plan through nine rounds and 2,200+ teams"),
    ("1", "NASA Space Apps 2021, Mansoura", "Local competition · Sheblanga project"),
    ("1", "Made in Egypt 2024", "Business Track and Best Business Model Canvas, among 400+ teams"),
    ("1", "Eduvation Catalyst 2024", "Among 40+ MENA startups"),
    ("1", "Ministry of Youth and Sports Incubator", "RakTech Sports, among 90+ startups"),
    ("1", "RC Rover", "38th National Radio Science Conference"),
    ("1", "Intel ISEF", "Gharbia Governorate Regional Competition"),
    ("1", "Momentum water-cleaning robot", "Supported the winning team at Dassault Systèmes Worldwide Competition 2021, Dragon Summit Camp 2021 and the 14th UGRF Special Edition"),
    ("1", "Ibdaa, Mansoura University", "Entrepreneurship Track"),
    ("1", "Mansoura University Basketball", "Faculty team · 2019, 2021 and 2022"),
    ("2", "EUI Generative AI for Education Hackathon 2026", "Startup Track · NaFees AI · 32 finalists from 228 teams"),
    ("2", "Orange Digital Center Egypt", "Final machine-learning internship project, agricultural use case · 2022"),
    ("r", "Top 10 Finalist", "Egypt AI and IoT Challenge 2024"),
    ("r", "Global Top Five", "Hult Prize 2022 · Campus Director Award"),
    ("r", "Best Graduation Project", "Egyptian Engineers Syndicate, among 600+ teams"),
    ("r", "Best Integrated Output", "IEEE and NTRA 2024, among 100+ teams"),
    ("r", "Best EdTech Startup of the Year 2024", "NaFees AI"),
]

STACK = [
    ("Electronics & hardware", ["Digital Electronics", "PCB Design", "IoT", "Arduino", "FPGA", "Renewable Energy Systems"]),
    ("AI & data", ["Artificial Intelligence", "Machine Learning", "Deep Learning", "NLP", "LLMs", "Agentic AI", "RAG", "Python", "SQL", "ETL", "Power BI", "Data Analysis"]),
    ("Product & project", ["Product Development", "Project Planning", "Risk Management", "Business Model Development"]),
]

RESEARCH = [
    ("Digital Twins", "Interest"), ("Agentic AI", "Interest · thesis"), ("Intelligent energy management", "Interest"),
    ("Smart grids", "Interest"), ("Data centres", "Interest"), ("Smart infrastructure", "Interest"),
]


# appended to build.py: the "Game day" sports section (EN + AR)
GAMEDAY = {
 "en": dict(kicker="Game day · RakTech Sports", h2="Where the code meets the pitch.",
   lede="RakTech Sports is my sports-tech startup. We turn match footage into decisions: tagged video, performance reports and scouting for football and basketball teams.",
   fb="Football", bb="Basketball", group="Choose a sport",
   tags=[("Pass network", "fb"), ("Final-third entry", "fb"), ("Pressing trigger", "fb"), ("Pick and roll", "bb"), ("Help defence", "bb"), ("Corner three", "bb")],
   svc=[("Match analysis", "Every match broken down, tagged and clipped for the coaching staff."),
        ("Opponent scouting", "What the next team does, before kick-off."),
        ("Player highlights", "Branded highlight reels cut from match footage."),
        ("Camp evaluations", "Pre-season training camps scored and reported.")],
   badge="1st place", badge_sub="Ministry of Youth and Sports Incubator, among 90+ startups",
   cta="Open the RakTech dossier →", href="/projects/raktech-sports/", board="Animated tactics board showing a passing move"),
 "ar": dict(kicker="يوم المباراة · RakTech Sports", h2="هني يلتقي الكود بالملعب.",
   lede="RakTech Sports شركتي الناشئة في التقنية الرياضية. ناخذ فيديو المباراة ونطلع منه قرارات: لقطات مقطّعة ومصنّفة، وتقارير أداء، وسكاوتنج لفرق كرة القدم وكرة السلة.",
   fb="كرة قدم", bb="كرة سلة", group="اختار الرياضة",
   tags=[("شبكة التمريرات", "fb"), ("دخول الثلث الأخير", "fb"), ("لحظة الضغط", "fb"), ("بيك آند رول", "bb"), ("دفاع المساندة", "bb"), ("ثلاثية الزاوية", "bb")],
   svc=[("تحليل المباريات", "كل مباراة نفصّصها ونصنّفها ونقطّعها حق الجهاز الفني."),
        ("سكاوتنج الخصم", "شو بيسوي الفريق الياي، قبل صافرة البداية."),
        ("فيديوهات اللاعبين", "هايلايتس بهوية واضحة من لقطات المباريات."),
        ("تقييم المعسكرات", "معسكرات الإعداد نقيّمها ونرفع فيها تقرير.")],
   badge="المركز الأول", badge_sub="حاضنة وزارة الشباب والرياضة، من بين أكثر من 90 شركة ناشئة",
   cta="افتح ملف RakTech ←", href="/ar/projects/raktech-sports/", board="لوحة تكتيك متحركة تبيّن هجمة بالتمريرات"),
}

def _dots(pts, cls):
    return "".join(f'<circle class="{cls}" cx="{x}" cy="{y}" r="13" style="animation-delay:-{i*0.37:.2f}s"/>' for i, (x, y) in enumerate(pts))

def _pitch():
    stripes = "".join(f'<rect x="{i*100}" y="0" width="50" height="600" fill="#0b2d78" opacity=".55"/>' for i in range(10))
    us = [(70, 300), (230, 210), (230, 390), (320, 90), (320, 510), (450, 240), (450, 370), (610, 300), (660, 100), (660, 500), (820, 285)]
    them = [(930, 300), (790, 220), (790, 380), (720, 140), (720, 460), (690, 300), (560, 200), (560, 400), (520, 300), (380, 160), (380, 440)]
    play = "M230 390 L450 370 L610 300 L660 100 L835 270 L985 300"
    return f"""<g class="gd-board gd-fb">
<rect width="1000" height="600" fill="#08245f"/>{stripes}
<g fill="none" stroke="#e8f1ff" stroke-opacity=".55" stroke-width="3">
<rect x="18" y="18" width="964" height="564"/><path d="M500 18V582"/><circle cx="500" cy="300" r="78"/>
<rect x="18" y="160" width="140" height="280"/><rect x="18" y="235" width="50" height="130"/>
<rect x="842" y="160" width="140" height="280"/><rect x="932" y="235" width="50" height="130"/>
<path d="M158 245A70 70 0 0 1 158 355M842 245A70 70 0 0 0 842 355"/></g>
<circle cx="500" cy="300" r="5" fill="#e8f1ff" fill-opacity=".6"/>
<ellipse class="gd-heat" cx="700" cy="230" rx="170" ry="120" fill="url(#gdHeat)"/>
<path class="gd-press" d="M560 200 L610 300 L560 400" fill="none" stroke="#ff6b4a" stroke-width="2.5" stroke-dasharray="6 8"/>
<path class="gd-lane" d="{play}" fill="none" stroke="#c8ff3c" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" pathLength="100"/>
<g>{_dots(them, "gd-them")}</g><g>{_dots(us, "gd-us")}</g>
<circle r="8" fill="#fff" stroke="#0a1633" stroke-width="3"><animateMotion dur="7s" repeatCount="indefinite" path="{play}" keyPoints="0;.2;.38;.58;.82;1;1" keyTimes="0;.16;.32;.5;.72;.86;1" calcMode="linear"/></circle>
</g>"""

def _court():
    us = [(500, 130), (230, 240), (770, 240), (670, 430)]
    them = [(500, 190), (290, 290), (720, 290), (380, 470), (620, 480)]
    play = "M500 130 L560 200 L330 430 L120 520"
    us = us + [(330, 430)]
    return f"""<g class="gd-board gd-bb">
<rect width="1000" height="600" fill="#0b2a6e"/>
<g fill="none" stroke="#e8f1ff" stroke-opacity=".55" stroke-width="3">
<rect x="18" y="18" width="964" height="564"/><rect x="380" y="380" width="240" height="202"/>
<circle cx="500" cy="380" r="72"/><path d="M90 582V470A410 410 0 0 1 910 470V582"/><circle cx="500" cy="18" r="72"/></g>
<circle cx="500" cy="545" r="13" fill="none" stroke="#ffcf5a" stroke-width="4"/><path d="M460 566H540" stroke="#e8f1ff" stroke-width="4"/>
<ellipse class="gd-heat" cx="140" cy="520" rx="140" ry="90" fill="url(#gdHeat)"/>
<path class="gd-press" d="M380 470 L230 520" fill="none" stroke="#ff6b4a" stroke-width="2.5" stroke-dasharray="6 8"/>
<path d="M560 200 L540 165" stroke="#c8ff3c" stroke-width="5" stroke-linecap="round"/>
<path class="gd-lane" d="{play}" fill="none" stroke="#c8ff3c" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" pathLength="100"/>
<g>{_dots(them, "gd-them")}</g><g>{_dots([(120, 520)] + us, "gd-us")}</g>
<circle r="9" fill="#ff8a3d" stroke="#0a1633" stroke-width="3"><animateMotion dur="6s" repeatCount="indefinite" path="{play}" keyPoints="0;.3;.62;1;1" keyTimes="0;.25;.5;.78;1" calcMode="linear"/></circle>
</g>"""

def game_day(lang):
    t = GAMEDAY[lang]
    tags = "".join(f'<span class="gd-tag gd-tag-{s}">{e(n)}</span>' for n, s in t["tags"])
    svc = "".join(f'<article class="gd-svc"><span class="gd-num">{i+1:02d}</span><h3>{e(h)}</h3><p>{e(p)}</p></article>' for i, (h, p) in enumerate(t["svc"]))
    return f"""<section id="sports" class="gameday" data-sport="fb">
<div class="gd-inner">
 <div class="gd-head">
  <div>
   <p class="gd-kicker"><span class="gd-live"></span>{e(t['kicker'])}</p>
   <h2>{e(t['h2'])}</h2>
   <p class="gd-lede">{e(t['lede'])}</p>
  </div>
  <div class="gd-switch" role="group" aria-label="{e(t['group'])}">
   <button type="button" data-sport="fb" aria-pressed="true">{e(t['fb'])}</button><button type="button" data-sport="bb" aria-pressed="false">{e(t['bb'])}</button>
  </div>
 </div>
 <figure class="gd-frame">
  <svg viewBox="0 0 1000 600" role="img" aria-label="{e(t['board'])}">
   <defs><radialGradient id="gdHeat"><stop offset="0" stop-color="#c8ff3c" stop-opacity=".42"/><stop offset=".55" stop-color="#01d6fd" stop-opacity=".16"/><stop offset="1" stop-color="#01d6fd" stop-opacity="0"/></radialGradient></defs>
   {_pitch()}{_court()}
  </svg>
  <figcaption class="gd-tags">{tags}</figcaption>
 </figure>
 <div class="gd-foot">
  <div class="gd-svcs">{svc}</div>
  <div class="gd-trophy"><strong>{e(t['badge'])}</strong><span>{e(t['badge_sub'])}</span><a class="gd-cta" href="{t['href']}">{e(t['cta'])}</a></div>
 </div>
</div>
</section>"""


# ---------------------------------------------------------------- EN home: long-scroll sections (YG order)
HOME_STACK = ["Python", "HTML", "CSS", "SQL", "MySQL", "PostgreSQL", "GCP", "Jupyter Notebook", "ETL"]

def home_sections():
    tl = "".join(f"""<article class="card timeline-item">
  <div><p class="when">{e(j['w'])}</p><h3>{e(j['t'])}</h3><span class="org">{e(j['o'])}</span></div>
  <p class="desc">{e(" ".join(j["b"]))}</p>
  {slot("Photo slot", j['ph'], "timeline-photo")}
</article>""" for j in JOBS)
    cards = "".join(project_card(p) for p in PROJECTS)
    chips = "".join(f"<span>{e(x)}</span>" for x in HOME_STACK)
    return f"""
<section id="about" class="section intro-section">
  <div><h2>Nine to five on the clock.<br>Side hustles after hours.</h2></div>
  <div class="intro-grid body-copy">
    <p>I graduated from Mansoura University’s Faculty of Engineering in Electronics and Communications Engineering, class of 2024, then went into the MSc program in Computer and Control Engineering.</p>
    <p>On the side I build products, teach and make videos. The vibe’s simple: dead serious about the craft, not buying the hype that software is anything fancier than a well-named variable and a green build.</p>
  </div>
</section>

<section id="work" class="section">
  <div class="section-heading"><h2>How I pay the bills.</h2></div>
  <div class="timeline">{tl}</div>
</section>
<section class="section" style="padding-top:0">
  <div class="feature-grid">
    <div class="feature-copy">
      <h2>I cut my teeth on hardware in Abu Dhabi.</h2>
      <p class="body-copy">July to August 2022 at Life Medical Equipment, learning how real medical systems are run and maintained, not the brochure version.</p>
      <p class="body-copy">I studied the operation and maintenance of DVT-2600, DTS-3000 and radiofrequency ablation systems, and worked with colleagues and clients from the UAE, India and the Philippines.</p>
    </div>
    <div class="feature-photos">{slot("Photo slot", "Abu Dhabi, 2022")}{slot("Photo slot", "On the equipment")}</div>
  </div>
  <div class="quote-card">
    <span class="quote-flag">Read this first</span>
    <button class="quote-toggle" type="button" aria-expanded="false">
      <h3>1st place globally at Startup Grind 2025.</h3>
      <span class="quote-meta">Dignotix · Business Developer</span>
      <span class="quote-cta" data-open="Get the full scoop →" data-close="Got it, close ↑">Get the full scoop →</span>
    </button>
    <div class="quote-panel"><div><div class="inner">
      <p>Dignotix is an AI-driven healthcare technology: a low-cost medical-analysis device combining AI and nanotechnology, intended for resource-constrained hospitals.</p>
      <p>I developed the business model and commercialization plan, and contributed to the business plan that placed 1st globally at Startup Grind Global Conference 2025, after nine elimination rounds involving 2,200+ teams.</p>
    </div></div></div>
  </div>
  <div class="hero-actions"><a class="secondary-action" href="/experience/">The whole nine yards: full experience →</a></div>
</section>

<section id="projects" class="section">
  <div class="section-heading"><h2>Side projects that snowballed into startups.</h2></div>
  <div class="project-grid">{cards}</div>
</section>

{game_day("en")}

<section id="stack" class="wrap">
  <div class="card stack-section">
    <div><h2 class="stack-title">My go-to toolkit when a problem won’t play ball.</h2></div>
    <div class="stack-list">{chips}</div>
  </div>
</section>

<section id="campus" class="section">
  <div class="section-heading"><h2>The part university didn’t grade.</h2></div>
  <p class="campus-lede body-copy">Outside the lecture hall at Mansoura University, I balled for the faculty basketball team, went all in on the Ibdaa entrepreneurship track, and walked away with the Hult Prize Campus Director Award.</p>
  <div class="campus-photos">{slot("Photo slot", "Faculty basketball team")}{slot("Photo slot", "Ibdaa, Mansoura University")}{slot("Photo slot", "Hult Prize 2022")}</div>
  <div class="campus-stats">
    <div class="card campus-stat"><span>Faculty basketball</span><strong>3× champions</strong><p>Mansoura University faculty team: 2019, 2021 and 2022.</p></div>
    <div class="card campus-stat"><span>Ibdaa, Mansoura University</span><strong>1st place</strong><p>Entrepreneurship track.</p></div>
    <div class="card campus-stat"><span>Hult Prize 2022</span><strong>Global top 5</strong><p>Plus the Campus Director Award.</p></div>
  </div>
</section>

<section id="life" class="section">
  <div class="section-heading"><h2>Off the clock: videos, teaching and hoops.</h2></div>
  <div class="life-grid">
    <article class="card life-card"><span class="label-sm">Making videos</span><h3>Behind the camera, too.</h3>{slot("Photo slot", "Send a still from one of your videos")}</article>
    <article class="card life-card"><span class="label-sm">Teaching</span><h3>100+ students and counting.</h3><p>Scratch, App Inventor, Arduino, Python and data analysis.</p>{slot("Photo slot", "A teaching session")}</article>
    <article class="card life-card"><span class="label-sm">Basketball</span><h3>Three faculty titles in the bag.</h3><p>With Mansoura University’s faculty team.</p>{slot("Photo slot", "On the court")}</article>
  </div>
</section>

<section class="wrap">
  <div class="card character-section">
    {slot("Photo slot", "Send a photo and it goes here.")}
    <div>
      <h2 class="stack-title">How I roll.</h2>
      <div class="principles">
        <p>Curiosity first, problem-solving right after.</p>
        <p>I don’t miss the forest for the trees: I zoom out to see how the whole system works.</p>
        <p>New industry? I hit the ground running and go straight for the real-world snag.</p>
        <p>If it isn’t functional and cost-effective, it isn’t finished.</p>
        <p>Tech for tech’s sake doesn’t cut it: the work has to land real business value.</p>
      </div>
    </div>
  </div>
</section>
"""

# ---------------------------------------------------------------- pages
def home():
    stats = f"""<section class="stats-section wrap">
  <a class="card stat-card" href="/experience/"><div class="stat-card-copy"><strong>3+ years</strong><span>of hands-on product development across AgriTech, SportsTech and EdTech</span></div><div class="stat-card-foot">Experience <span>→</span></div></a>
  <a class="card stat-card" href="/awards/"><div class="stat-card-copy"><strong>10× 1st place</strong><span>from NASA Space Apps to Startup Grind Global, plus three basketball titles</span></div><div class="stat-card-foot">Awards <span>→</span></div></a>
  <a class="card stat-card" href="/education/"><div class="stat-card-copy"><strong>3.875 / 4.00</strong><span>MSc GPA in Computer Engineering, researching LLMs for PCB design</span></div><div class="stat-card-foot">Education <span>→</span></div></a>
</section>"""
    tabs = [
        ("about", "About", "Who I am, how I roll, and the stack I reach for."),
        ("experience", "Experience", "Judging, incubation, business development, teaching and six internships."),
        ("projects", "Projects", "Seven project dossiers, from cattle collars to FPGAs."),
        ("awards", "Awards", "The trophy shelf, sorted by first, second and everything else."),
        ("education", "Education", "Two Mansoura degrees, one thesis on LLMs and PCBs, and my research interests."),
        ("contact", "Contact", "Email, phone and LinkedIn. Dubai-based, valid UAE visa."),
    ]
    tabcards = "".join(f'<a class="card tab-card" href="/{s}/"><h3>{n}</h3><p>{d}</p><span class="cta">Open {n.lower()} →</span></a>' for s, n, d in tabs)
    feat = "".join(project_card(p) for p in PROJECTS[:4])
    body = f"""<section class="hero-section">
  <div class="hero-copy">
    <p class="hero-role">Software Engineer &amp; Entrepreneur Based in the UAE.</p>
    <h1>I build solutions by asking “How?” and “Why?”</h1>
    <p class="hero-lede">Sometimes they become side businesses or lessons that shape my personality. But it always ends up with things I never imagined I would create. Through it all, I keep asking Allah for one thing: barakah in my life and for my family, so I would be grateful if you would make dua for my parents.</p>
    <p class="dua-verse" lang="ar" dir="rtl">﴿رَّبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا﴾</p>
    <div class="hero-actions"><a class="primary-action" href="#work">See the work</a><a class="secondary-action" href="{RESUME}" target="_blank" rel="noopener">Resume</a></div>
  </div>
  <div class="hero-card">
    <img class="hero-photo" src="/assets/ammar.jpg" alt="Portrait of Ammar Rakha" width="900" height="1350">
    <div class="status-note"><span>Current status</span><strong>Software Engineer, seeking to leave extraordinary fingerprints on the world.</strong></div>
  </div>
</section>
""" + home_sections() + coffee_section("en", False).replace('<section class="contact-section is-home">', '<section id="contact" class="contact-section is-home">')
    write("", page("", "Ammar Rakha | Engineer", body, extra_head='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&display=swap" rel="stylesheet">'))

def about():
    stack = "".join(f'<div><h3>{e(g)}</h3><div class="stack-list">{"".join(f"<span>{e(x)}</span>" for x in xs)}</div></div>' for g, xs in STACK)
    body = head("About", "Hardware by training. AI by thesis. Business by habit.",
                "Electronics and Communications Engineer (BEng) and MSc researcher in Computer Engineering, connecting engineering and applied R&D with real-world business needs.") + f"""
<section class="section intro-section">
  <div><h2>Circuits first. Then the model. Then the business case.</h2></div>
  <div class="intro-grid body-copy">
    <p>I have 3+ years of hands-on project experience in product development. My projects span IoT, AI, machine learning, FPGA-based digital hardware design and data analysis with SQL and Power BI, including NASA Space Apps projects.</p>
    <p>Building products across AgriTech, SportsTech and EdTech taught me to understand unfamiliar industries quickly, find the practical challenges, and turn engineering concepts into functional, cost-effective solutions.</p>
    <p>I’m driven by curiosity and a problem-solving mindset, and I tend to look beyond individual tasks to understand how a system works as a whole. The goal is always better system performance, operational efficiency and productivity, with technical effort that turns into real business value.</p>
  </div>
</section>
<section class="stats-section wrap" style="padding-top:0">
  <div class="card stat-card"><div class="stat-card-copy"><strong>3 industries</strong><span>AgriTech, SportsTech and EdTech products</span></div><div class="stat-card-foot">Range</div></div>
  <div class="card stat-card"><div class="stat-card-copy"><strong>100+ students</strong><span>trained in Scratch, App Inventor, Arduino, Python and data analysis</span></div><div class="stat-card-foot">Teaching</div></div>
  <div class="card stat-card"><div class="stat-card-copy"><strong>2 languages</strong><span>Arabic (native) and English (B2 upper-intermediate)</span></div><div class="stat-card-foot">Languages</div></div>
</section>
<section class="wrap">
  <div class="card stack-section">
    <div><h2 style="font-size:clamp(2rem,3.6vw,3.2rem);line-height:1;font-weight:400">My go-to toolkit when a problem won’t play ball.</h2></div>
    <div class="stack-groups">{stack}</div>
  </div>
  <div class="card character-section">
    {slot("Photo slot", "Send a portrait and it goes here.")}
    <div>
      <h2 style="font-size:clamp(2rem,3.6vw,3.2rem);line-height:1;font-weight:400">How I roll.</h2>
      <div class="principles">
        <p>Curiosity first, problem-solving right after.</p>
        <p>I don’t miss the forest for the trees: I zoom out to see how the whole system works.</p>
        <p>New industry? I hit the ground running and go straight for the real-world snag.</p>
        <p>If it isn’t functional and cost-effective, it isn’t finished.</p>
        <p>Tech for tech’s sake doesn’t cut it: the work has to land real business value.</p>
      </div>
    </div>
  </div>
</section>"""
    write("about", page("about", "About | Ammar Rakha", body))

def experience():
    tl = "".join(f"""<article class="card timeline-item">
  <div><p class="when">{e(j['w'])}</p><h3>{e(j['t'])}</h3><span class="org">{e(j['o'])}</span></div>
  <p class="desc">{e(" ".join(j["b"]))}</p>
  {slot("Photo slot", j['ph'], "timeline-photo")}
</article>""" for j in JOBS)
    tr = "".join(f'<div class="card train-card"><span class="when">{e(w)}</span><h3>{e(t)}</h3><span class="label-sm">{e(o)}</span><p>{e(d)}</p></div>' for w, t, o, d in TRAIN)
    body = head("Experience", "What I bring when the chips are down.",
                "Judging, incubation, business development and teaching, plus six internships that made 2023 very busy.") + work_quote("en") + f"""
<section class="section" style="padding-top:2rem"><div class="timeline">{tl}</div></section>
<section class="section">
  <div class="feature-grid">
    <div class="feature-copy">
      <h2>I cut my teeth on hardware in Abu Dhabi.</h2>
      <p class="body-copy">July to August 2022 at Life Medical Equipment, learning how real medical systems are run and maintained, not the brochure version.</p>
      <p class="body-copy">I studied the operation and maintenance of DVT-2600, DTS-3000 and radiofrequency ablation systems, and worked with colleagues and clients from the UAE, India and the Philippines.</p>
    </div>
    <div class="feature-photos">{slot("Photo slot", "Abu Dhabi, 2022")}{slot("Photo slot", "On the equipment")}</div>
  </div>
  <div class="quote-card">
    <span class="quote-flag">Read this first</span>
    <button class="quote-toggle" type="button" aria-expanded="false">
      <h3>1st place globally at Startup Grind 2025.</h3>
      <span class="quote-meta">Dignotix · Business Developer</span>
      <span class="quote-cta" data-open="Get the full scoop →" data-close="Got it, close ↑">Get the full scoop →</span>
    </button>
    <div class="quote-panel"><div><div class="inner">
      <p>Dignotix is an AI-driven healthcare technology: a low-cost medical-analysis device combining AI and nanotechnology, intended for resource-constrained hospitals.</p>
      <p>I developed the business model and commercialization plan, and contributed to the business plan that placed 1st globally at Startup Grind Global Conference 2025, after nine elimination rounds involving 2,200+ teams.</p>
    </div></div></div>
  </div>
</section>
<section class="section">
  <div class="section-heading"><h2>Six trainee badges: 2023 was a whirlwind.</h2></div>
  <div class="train-grid">{tr}</div>
</section>"""
    write("experience", page("experience", "Experience | Ammar Rakha", body))

def project_card(p):
    return f'<a class="card project-card{" is-featured" if p["slug"] in FEATURED else ""}" href="/projects/{p["slug"]}/"><span class="project-mark">{e(p["mark"])}</span><span class="kind">{e(p["kind"])}</span><h3>{e(p["name"])}</h3><p>{e(p["lede"])}</p><span class="cta">Open dossier →</span></a>'

def projects():
    cards = "".join(project_card(p) for p in PROJECTS)
    body = head("Projects", "Engineering and research that snowballed into startups.",
                "Every card opens a full dossier: the brief, what was built, and the results.") + f"""
<section class="section" style="padding-top:2rem"><div class="project-grid">{cards}</div></section>"""
    write("projects", page("projects", "Projects | Ammar Rakha", body))
    n = len(PROJECTS)
    for i, p in enumerate(PROJECTS):
        rail = "".join(f'<a href="#{cid}"><span>{k+1:02d}</span>{e(lab)}</a>' for k, (cid, lab, *_r) in enumerate(p["chapters"]))
        ch = "".join(f'<section class="dossier-chapter" id="{cid}"><p class="dossier-chapter-label">{k+1:02d} · {e(lab)}</p><h2>{e(h)}</h2>{html}</section>'
                     for k, (cid, lab, h, html) in enumerate(p["chapters"]))
        prev = PROJECTS[i-1] if i > 0 else None
        nxt = PROJECTS[i+1] if i < n-1 else None
        pl = f'<a class="dossier-pager-link" href="/projects/{prev["slug"]}/"><span>← Previous</span><strong>{e(prev["name"])}</strong></a>' if prev else '<span class="empty"></span>'
        nl = f'<a class="dossier-pager-link next" href="/projects/{nxt["slug"]}/"><span>Next →</span><strong>{e(nxt["name"])}</strong></a>' if nxt else '<span class="empty"></span>'
        body = f"""<article class="dossier">
  <p class="crumbs"><a href="/projects/">Projects</a> / {e(p['name'])}</p>
  <header class="dossier-masthead">
    <div class="dossier-masthead-copy">
      <p class="dossier-index">File {i+1:02d} / {n:02d}</p>
      <h1>{e(p['name'])}</h1>
      <p class="dossier-lede">{e(p['lede'])}</p>
      <div class="dossier-meta">{"".join(f"<span>{e(m)}</span>" for m in p['meta'])}</div>
      <div class="dossier-stack">{"".join(f"<span>{e(s)}</span>" for s in p['stack'])}</div>
    </div>
    <div class="dossier-cover">{slot("Cover image slot", "Send a photo of " + p['name'] + " and it goes here.")}</div>
  </header>
  <div class="dossier-body">
    <nav class="dossier-rail" aria-label="Dossier chapters">{rail}</nav>
    <div class="dossier-chapters">{ch}</div>
  </div>
  <nav class="dossier-pager" aria-label="More projects">{pl}<a class="dossier-pager-home" href="/projects/">All projects</a>{nl}</nav>
</article>"""
        write(f"projects/{p['slug']}", page(f"projects/{p['slug']}", f"{p['name']} | Ammar Rakha", body, p["lede"]))

def awards():
    def medal(k):
        return {"1": ('', '1st'), "2": (' silver', '2nd'), "r": (' star', '★')}[k]
    cards = "".join(f'<div class="card award" data-k="{k}"><span class="medal{medal(k)[0]}">{medal(k)[1]}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for k, t, d in AWARDS)
    c1 = sum(1 for a in AWARDS if a[0] == "1"); c2 = sum(1 for a in AWARDS if a[0] == "2"); cr = sum(1 for a in AWARDS if a[0] == "r")
    body = head("Awards & honors", "The trophy shelf. It needed reinforcing.",
                "Competitions, hackathons, incubators and a basketball court, sorted so you can filter.") + f"""
<section class="section" style="padding-top:2rem">
  <div class="campus-stats">
    <div class="card campus-stat"><span>First places</span><strong>{c1}</strong><p>From NASA Space Apps and Intel ISEF to Startup Grind Global.</p></div>
    <div class="card campus-stat"><span>Second places</span><strong>{c2}</strong><p>EUI Generative AI hackathon and Orange Digital Center.</p></div>
    <div class="card campus-stat"><span>Finalist & recognition</span><strong>{cr}</strong><p>Hult Prize global top five, best graduation project and more.</p></div>
  </div>
  <div class="filters" role="group" aria-label="Filter awards">
    <button type="button" data-f="all" aria-pressed="true">All</button>
    <button type="button" data-f="1" aria-pressed="false">1st place</button>
    <button type="button" data-f="2" aria-pressed="false">2nd place</button>
    <button type="button" data-f="r" aria-pressed="false">Finalist & recognition</button>
  </div>
  <div class="award-grid">{cards}</div>
</section>"""
    write("awards", page("awards", "Awards | Ammar Rakha", body))

def education():
    rs = "".join(f'<div class="card campus-stat"><span>{e(s)}</span><strong>{e(t)}</strong></div>' for t, s in RESEARCH)
    body = head("Education & research", "Two degrees from Mansoura. One thesis I can’t stop talking about.") + lantern_quote("en") + f"""
<section class="section" style="padding-top:2rem">
  <div class="degree-grid">
    <article class="card degree">
      <p class="when">2025 – Present</p>
      <h3>MSc in Computer Engineering</h3>
      <span class="label-sm">Mansoura University · Computer Engineering & Control Systems</span>
      <p class="body-copy">Master GPA: <b>3.875 / 4.00 (A-)</b></p>
      <p class="dossier-pull" style="margin-top:1rem">Thesis: Using Large Language Models for PCB Design Generation and Agentic AI in Workflow Automation.</p>
    </article>
    <article class="card degree">
      <p class="when">2019 – 2024</p>
      <h3>BEng in Electronics & Communications Engineering</h3>
      <span class="label-sm">Mansoura University</span>
      <p class="body-copy">Graduation project: <b>Smart Cattle Monitoring System Using IoT and AI for Heat Detection</b>. Project grade: Excellent.</p>
      <p class="body-copy"><a class="text-link" href="/projects/dg-collar/">Read the DG Collar dossier →</a></p>
    </article>
  </div>
</section>
<section class="section">
  <div class="section-heading"><h2>Where my head goes when nobody assigns a task.</h2></div>
  <div class="campus-stats">{rs}</div>
</section>"""
    write("education", page("education", "Education | Ammar Rakha", body))

def contact():
    write("contact", page("contact", "Contact | Ammar Rakha", coffee_section("en", True)))

def not_found():
    body = head("404", "This page shorted out.", 'Try the <a class="text-link" href="/">home page</a> instead.')
    (ROOT / "404.html").write_text(page("404", "Not found | Ammar Rakha", body), encoding="utf-8")

if __name__ == "__main__":
    home(); about(); experience(); projects(); awards(); education(); contact(); not_found()
    import build_ar
    build_ar.build_all()
    print("built")
