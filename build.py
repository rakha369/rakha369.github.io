#!/usr/bin/env python3
"""Builds the static site. Edit the content below, then run: python3 build.py"""
from html import escape as e
from pathlib import Path
import hashlib
import dg_story
import actvex_story
import nafees_story
import volunteer
import school
import college
STORIES = {"dg-collar": dg_story, "nafees-ai": nafees_story}

ROOT = Path(__file__).parent
VER = hashlib.md5((ROOT/"assets/styles.css").read_bytes()+(ROOT/"assets/site.js").read_bytes()).hexdigest()[:8]

def img_v(name):
    # cache-bust: version each photo URL by its content hash so replaced images show immediately
    p = ROOT/"assets/photos"/f"{name}.jpg"
    return f"/assets/photos/{name}.jpg?v=" + (hashlib.md5(p.read_bytes()).hexdigest()[:8] if p.exists() else "0")
EMAIL = "ammmayasser@gmail.com"
PHONE = "+971 56 310 1572"
PHONE_TEL = "+971563101572"
LINKEDIN = "https://www.linkedin.com/in/ammar-rakha/"
RAKTECH_LI = "https://www.linkedin.com/company/raktech1517/"
import hashlib as _h
RESUME = "/assets/Ammar_Rakha_CV.pdf?v=" + _h.md5(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"assets/Ammar_Rakha_CV.pdf"),"rb").read()).hexdigest()[:8]
BOOKING = "https://calendar.google.com/calendar/appointments/schedules/AcZssZ1Z07f9KlRQvCGbkPbzP6X5hbBIoga4ektjltDZhV3RY22hpIMsdf7-obQiCbmGB7JIDT0TymBt"  # Google Calendar booking page: Coffee with Ammar

NAV = [("#about", "About"), ("education", "Education"), ("experience", "Experience"),
       ("#contact", "Contact")]

def nav_href(s, pre="/"):
    return pre + s if s.startswith("#") else f"{pre}{s}/"

def redirect(slug, to):
    d = ROOT / slug; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Ammar Yasser Rakha</title><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{to}"></head><body><a href="{to}">Continue</a></body></html>', encoding="utf-8")

# ---------------------------------------------------------------- layout
def page(slug, title, body, desc="Ammar Yasser Rakha: Data Engineer, university lecturer and entrepreneur based in the UAE.", extra_head=""):
    links = "".join(
        f'<a href="{nav_href(s)}"{" aria-current=page" if slug.split("/")[0] == s or (s == "experience" and slug.startswith("projects")) else ""}>{n}</a>' for s, n in NAV)
    foot = "".join(f'<a href="{nav_href(s)}">{n}</a>' for s, n in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#f3f8ff">
<meta name="description" content="{e(desc)}">
<title>{e(title)}</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%A7%91%E2%80%8D%F0%9F%9A%80%3C/text%3E%3C/svg%3E">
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
      <a class="lang-switch" href="/ar/{'' if slug in ('', '404') else slug + '/'}" lang="ar" hreflang="ar"><svg class="flag" viewBox="0 0 12 6" width="22" height="11" aria-hidden="true"><rect width="12" height="6" fill="#00732f"/><rect y="2" width="12" height="2" fill="#fff"/><rect y="4" width="12" height="2" fill="#000"/><rect width="3" height="6" fill="#ff0000"/></svg><span>الرمسة</span></a>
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
<div id="mascot" aria-live="polite">
  <div id="m-bub"><button id="m-close" type="button" aria-label="Hide Ammar">×</button><img id="m-face" src="/assets/mascot/m_neutral.png" alt="" width="52" height="52"><span id="m-txt"></span></div>
  <button id="m-body" type="button" aria-label="Ammar, your guide. Click to say hi"><img src="/assets/mascot/m_body.png" alt="Ammar with arms crossed"></button>
</div>
<button id="m-open" type="button" aria-label="Show Ammar again"><img src="/assets/mascot/m_laugh.png" alt=""></button>
{__import__("letter").modal("en", RESUME)}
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
FEATURED = set()  # projects shown larger in the grid

def slot(title, note, cls="", img=None):
    if img:
        return f'<figure class="media-slot has-photo {cls}"><img src="{img_v(img)}" alt="{e(note)}" loading="lazy"><figcaption>{e(note)}</figcaption></figure>'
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
               CAP="Dubai, home of the living", ARQ="Argoub Al Sedirah, 1968",
               ARQALT="The late Sheikh Zayed bin Sultan Al Nahyan and the late Sheikh Rashid bin Saeed Al Maktoum, may their souls rest in peace, 1968"),
    "ar": dict(ARIA="خريطة مرسومة للإمارات العربية المتحدة وعليها دبوس في دبي", TITLE="الإمارات العربية المتحدة",
               ABU="أبوظبي", SHJ="الشارقة", RAK="رأس الخيمة", FUJ="الفجيرة", AIN="العين", TAG="دبي · أنا هني", TAGW="84", TAGX="42", DXB="دبي", CABU="أبوظبي", CAIN="العين",
               CAP="دبي دار الحي", ARQ="عرقوب السديرة، 1968",
               ARQALT="المغفور لهما الشيخ زايد بن سلطان آل نهيان والشيخ راشد بن سعيد آل مكتوم، طيّب الله ثراهما، 1968"),
}

FOOT_TXT = {
    "en": ("Based in the Emirate of Dubai, United Arab Emirates", "Valid UAE visa · open to work across the Emirates.", "© Ammar Yasser Rakha"),
    "ar": ("ساكن في إمارة دبي، الإمارات العربية المتحدة", "فيزا إماراتية سارية · جاهز أشتغل في أي إمارة.", "© عمّار ياسر رخا"),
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
    <p class="foot-astro">{"Seek help from Allah, and do not give up." if lang == "en" else "استعن بالله ولا تعجز."}</p>
    <p class="section-kicker">{e(a)}</p>
    <p class="foot-line">{e(b)}</p>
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

def work_quote(lang, with_hadith=False):
    t = WORK_TXT[lang]
    words = "".join(f'<span class="w">{e(x)}</span> ' for x in t["q"].split())
    hw = "".join(f'<span class="w">{x}</span> ' for x in "«إنَّ اللهَ يُحِبُّ إذا عَمِلَ أحَدُكُم عَمَلًا أنْ يُتقِنَهُ»".split())
    hadith = f"""<div class="dq-hadith-block" lang="ar" dir="rtl">
      <p class="dq-intro">عن عائشة رضي الله عنها، قال رسول الله صلى الله عليه وسلم</p>
      <p class="dq-hadith">{hw}</p>
      <p class="dq-ref">رواه الطبراني في الأوسط، وصححه الألباني</p>
      <span class="dq-orn" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span>
    </div>""" if with_hadith else ""
    return f"""<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=swap" rel="stylesheet">
<section class="dune-sec{' has-hadith' if with_hadith else ''}" aria-label="{e(t['who'])}">
  {(ROOT / "partials/falcon.svg").read_text()}
  <div class="dune-inner">
    {hadith}
    <figure class="zayed-card falcon-card"><img src="/assets/zayed/zayed-falcon.jpg" alt="{e(t['alt'])}" width="788" height="1178" loading="lazy"></figure>
    <blockquote class="dq">
      <p class="dq-text">{words}</p>
      <footer class="lq-who dq-who">{e(t['who'])}</footer>
    </blockquote>
  </div>
  {DUNES_SVG}
</section>"""

def lantern_quote(lang, with_verse=False):
    t = LANTERN_TXT[lang]
    art = (ROOT / "partials/lantern.svg").read_text()
    v = "﴿يَرْفَعِ اللَّهُ الَّذِينَ آمَنُوا مِنْكُمْ وَالَّذِينَ أُوتُوا الْعِلْمَ دَرَجَاتٍ﴾"
    verse = f"""<div class="lq-verse-block" lang="ar" dir="rtl">
      <p class="lq-intro">قال الله تعالى</p>
      <p class="lq-verse"><span class="lq-dim">{v}</span><span class="lq-lit" aria-hidden="true">{v}</span></p>
      <p class="lq-ref">سورة المجادلة · الآية 11</p>
      <span class="lq-orn" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span>
    </div>""" if with_verse else ""
    return f"""<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=swap" rel="stylesheet">
<section class="lantern-sec{' has-verse' if with_verse else ''}" aria-label="{e(t['who'])}">
  {(ROOT / "partials/alley.svg").read_text()}
  <div class="lantern-inner">
    {verse}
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
    extra = f"""<div class="contact-actions">
      <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>
      <a href="tel:{PHONE_TEL}" dir="ltr">{PHONE}</a>
      <a class="li" href="{LINKEDIN}" target="_blank" rel="noopener">{t['li']}</a>
    </div>
"""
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
    dict(w="Oct 2026 – Present", t="Private Online Math Lecturer", o="Self-employed · Online",
         b=["For the past two months I’ve been teaching university students privately online: calculus (Math 1), with notes I write myself."],
         ph="Math 1 notes, Part 1", img="math1-cover"),
    dict(w="Nov 2024 – Present", t="Founder & Managing Partner", o="RakTech Sports · Nasr City, Cairo · Full-time",
         b=["Running the day-to-day as an entrepreneur: the finances, the marketing, keeping the operation organised, and drawing up contracts with players’ agents.",
            "1st place among 90+ startups at the Ministry of Youth and Sports Incubator, and honoured by the Minister, Dr. Ashraf Sobhy, as best sports startup of 2024."],
         ph="RakTech Sports", img="ammar-raktech-founders"),
    dict(w="Startup Power · Season 3", t="Business Developer", o="Actvex",
         b=["Under Actvex’s name, we won Ahmed Abu Hashima’s Startup Power Competition, one of the strongest competitions in Egypt, where fewer than 1% of applying companies win."],
         ph="Honoured by Ahmed Abu Hashima, Startup Power Season 3", img="actvex-abuhashima"),
    dict(w="Mar 2022 – Oct 2026", t="Product Owner II", o="NaFees AI · Hybrid",
         b=["Grew with NaFees AI from Business Developer (Mar 2022 – Feb 2024) to Product Owner (Feb 2024 – Jan 2025) and Product Owner II (Jan 2025 – Oct 2026).",
            "Along the way: 1st place at Eduvation Catalyst 2024 among 40+ MENA startups, 2nd place at the EUI Generative AI for Education Hackathon 2026 among 228 teams, honoured by the Faculty of Engineering’s dean, the FEPS Business Incubator, winner of the Edafa VC Competition, the EdVentures Incubation Program 2024, EdTech Startup of the Year (GESR & ExxonMobil), a Gen AI hackathon and ITI Smart Village."],
         ph="Eduvation Catalyst, 1st place", img="ammar-nafees-eduvation"),
    dict(w="Jun 2026", t="Technical & Business Projects Judge", o="WE Applied Technology Schools · Tanta, Egypt",
         b=["Evaluated 100 Grade 10 and 11 projects across software development, networking and IoT, scoring technical implementation, functionality, innovation and scalability.",
            "Assessed business feasibility and Business Model Canvases alongside engineering quality, then gave student teams actionable technical and commercial feedback."],
         ph="Judging day at WE Schools", img="ammar-we-judging-day"),
    dict(w="Dec 2025 – Mar 2026", t="Startup Incubator Participant", o="Orange Corners Egypt · Dakahlia · Hybrid",
         b=["Completed the Orange Corners Dakahlia Incubation Programme with DG Collar, the IoT and AI cattle-monitoring solution.",
            "Covered entrepreneurship training, mentorship, business-model development and market validation."],
         ph="Orange Corners Egypt", img="ammar-orange-corners"),
    dict(w="Jun 2023 – Jun 2024", t="Regional Judge & Instructor", o="Intel ISEF · Mansoura, Egypt",
         b=["Judged student research projects at STEM School, Delta International Schools and El Salam Private Language Schools.",
            "Delivered hands-on Scratch, App Inventor, Arduino, Python and data-analysis training to 100+ students.",
            "Taught foundational statistics, data cleaning and data visualization so students could interpret and communicate results."],
         ph="STEM Dakahlia Fair", img="ammar-isef-stem-fair"),
    dict(w="Nov 2022 – May 2023", t="Director of Business Development", o="Hult Prize Foundation · Contract · Hybrid",
         b=["One of the Top 5 finalists globally in the on-campus manager competition at the Hult Prize.",
            "Led the committee and built the first Innovation & Incubation Day, bringing together seven of Egypt’s best-known incubators, and helped prepare the Egypt Summit for Community Investment Projects with the Innovators Support Fund."],
         ph="Hult Prize Hall of Fame", img="ammar-hult-hall-of-fame"),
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
     "One of 60 trainees accepted into the Orange Digital Center (ODC) program out of 3,000+ applicants. Applied machine learning to an agricultural use case and took 2nd place in the final project."),
    ("Jul – Aug 2022", "Hardware Maintenance Trainee", "Life Medical Equipment · Abu Dhabi",
     "Studied operation and maintenance of DVT-2600, DTS-3000 and radiofrequency ablation systems."),
]

COVERS = {"nafees-ai": "proj-nafees-ai", "raktech-sports": "proj-raktech-sports", "dg-collar": "proj-dg-collar", "sheblanga": "proj-sheblanga"}
COVER_CONTAIN = {"nafees-ai", "raktech-sports", "dg-collar", "sheblanga"}
def mark_html(p):
    # YG-style project mark: small rounded square with the project's initials
    return f'<span class="project-mark has-icon"><img src="{img_v("mark-"+p["slug"])}" alt="{e(p["name"])} logo" loading="lazy"></span>'

PROJECTS = [
    dict(slug="raktech-sports", name="RakTech Sports", mark="RT", kind="Sports performance analysis",
         lede="Performance and video analysis for clubs and players: match breakdowns, scouting reports and player highlight videos.",
         meta=["SportsTech", "Startup"],
         stack=["Sports performance"],
         chapters=[
             ("results", "Results", "The track record.",
              bullets(["<b>1st Place</b>, Ministry of Youth and Sports Incubator, among 90+ startups."])),
         ]),
    dict(slug="nafees-ai", name="NaFees AI", mark="NF", kind="AI for education",
         lede="A medical LLM that helps students. It started as Anatomy Lab, a VR surgery trainer for medical students.",
         meta=["EdTech", "Startup", "Formerly Anatomy Lab"],
         stack=["Generative AI", "Education"],
         chapters=[
             ("results", "Results", "The track record.",
              bullets(["<b>2nd Place</b>, Startup Track, EUI Generative AI for Education Hackathon 2026: one of 32 finalist teams out of 228 teams and 1,000 registrations.",
                       "<b>Best EdTech Startup of the Year 2024</b>."])),
         ]),
    dict(slug="dg-collar", name="DG Collar", mark="DG", kind="Smart cattle collar",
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
              bullets(["Developed the business model to support the commercial feasibility of the design.",
                       "Completed the <b>Orange Corners Dakahlia Incubation Programme</b> (Dec 2025 – Mar 2026): entrepreneurship training, mentorship, business-model development and market validation."])),
             ("results", "Results", "Proof, not vibes.",
              bullets(["Graduation project graded <b>Excellent</b>.",
                       "<b>Best Graduation Project</b>, Egyptian Engineers Syndicate, among 600+ teams.",
                       "<b>Best Integrated Output</b>, IEEE and NTRA 2024, among 100+ teams."])),
         ]),
    dict(slug="sheblanga", name="Sheblanga", mark="SH", kind="Solar tracking app",
         lede="A solar tracking system with a mobile app: enter your location and it tells you if solar suits it, the radiation intensity, how many panels, the battery capacity and the approximate setup cost.",
         meta=["1st Place", "Team Leader", "NASA Space Apps Mansoura", "Oct 2021"],
         stack=["Solar tracking", "Microcontroller + sensors", "Mobile app", "GPS + NASA POWER data", "IoT", "Wireless power"],
         chapters=[
             ("brief", "Brief", "She belongs to us.",
              '<div class="dossier-figs n1"><figure><img src="/assets/photos/sheb-banner.jpg" alt="Sheblangaa: Our Sun… Our unity…" loading="lazy"><figcaption>Sheblangaa: Our Sun… Our unity…</figcaption></figure></div>'
              "<p>Sheblangaa means “She Belongs To Us”, and “she” is the sun. 369 is a nod to Nikola Tesla and his dream of sending power over long distances, chased here with IoT, AI and Industry 4.0.</p>"
              "<p>The project combines software algorithms and hardware: a secured solar tracking system connected to a microcontroller, sensors and a control unit, all monitored from a mobile app, built around the idea of wireless power transfer. The goal: help the world tackle its energy problem with renewable sources, especially in Africa, where so much industry relies on the sun.</p>"),
             ("who", "Who it’s for", "Four kinds of users.",
              bullets(["<b>Governments and the public power sector</b>: get the most out of solar generating stations, using GPS, date and time algorithms.",
                       "<b>Renewable energy companies</b>: monitor consumption, weather and system state through charts.",
                       "<b>Normal people at home</b>: track and rationalise your own consumption, home or away, through the app.",
                       "<b>Geologists and researchers</b>: check whether an area suits solar generation and pull geophysical radiation data for studies."])),
             ("how", "How it works", "Start with your location.",
              "<p><b>No solar system yet?</b> The app locates you by GPS, then pulls the data through APIs and tells you:</p>"
              + bullets(["Whether solar power is worth it there.", "The radiation intensity.", "How many panels you need.", "The approximate setup cost.", "The battery capacity you need."])
              + "<p><b>Already have one?</b> Monitor your consumption, the weather and the state of your system through charts and diagrams. Pick single- or dual-axis, passive or active tracking, and the app shapes itself around your use.</p>"
              + '<div class="dossier-figs n2"><figure><img src="/assets/photos/sheb-dual-axis.jpg" alt="Single- and dual-axis tracking" loading="lazy"><figcaption>Single- and dual-axis tracking</figcaption></figure><figure><img src="/assets/photos/sheb-tracking.jpg" alt="The tracking mechanism" loading="lazy"><figcaption>The tracking mechanism</figcaption></figure></div>'),
             ("built", "Built", "A real handmade prototype.",
              "<p>Two modes: an <b>industrial</b> unit that powers a specific job (generation, pumping or distribution), and a <b>home</b> mode that runs a house on solar. Both share the same core:</p>"
              + bullets(["Controlling unit.", "Embedded systems with Wi-Fi modules, sensors and controller.", "Battery management system (BMS).", "Inverters.", "Connection wires."])
              + "<p>It reports radiation intensity and the best spot for the panels, the surroundings, the consumption rate and distributed power, the unit’s state (mechanical parts, panel surface, control unit, hazards) and the battery charge level.</p>"
              + '<div class="dossier-figs n1"><figure><img src="/assets/photos/sheb-prototype.jpg" alt="The handmade prototype" loading="lazy"><figcaption>The handmade prototype</figcaption></figure></div>'),
             ("hurdles", "Hurdles", "What fought back.",
              bullets(["Using the APIs to detect locations and radiation was hard.",
                       "We couldn’t build a full tracking system, so we used the main parts to explain the idea.",
                       "The data needs serious servers, so we applied it to specific locations to prove the concept."])),
             ("results", "Results", "How it ended.",
              '<p class="dossier-pull">1st Place, NASA Space Apps 2021, Mansoura.</p>'
              '<div class="dossier-figs n1"><figure><img src="/assets/photos/sheb-nasa-certificate.jpg" alt="NASA Space Apps Challenge certificate, Galactic Problem-Solver, October 2–3, 2021" loading="lazy"><figcaption>NASA Space Apps Challenge certificate: Galactic Problem-Solver, October 2–3, 2021</figcaption></figure></div>'
              + bullets(["Remotely tells whether a location is suitable for solar, in simple, accessible info.",
                         "Gives researchers geophysical data for studies and experiments.",
                         "Makes the data simple for normal users."])
              + '<p><a class="text-link" href="https://www.youtube.com/watch?v=-DqGyiizPH8" target="_blank" rel="noopener">Watch the video →</a> &nbsp; <a class="text-link" href="https://drive.google.com/file/d/1vTW-LD0teLCdttOZrrWH8so-qYI6r8uO/view?usp=sharing" target="_blank" rel="noopener">See the real app →</a></p>'),
             ("next", "Next", "Where it goes from here.",
              bullets(["Long-range wireless power transfer, the kind EMROD is developing.",
                       "IoT to connect many solar units and simplify monitoring and data collection.",
                       "Machine learning and AI to improve the software algorithms."])
              + '<div class="dossier-figs n3"><figure><img src="/assets/photos/sheb-wireless-relay.jpg" alt="Transmitting antenna, relay, rectenna" loading="lazy"><figcaption>Transmitting antenna, relay, rectenna</figcaption></figure><figure><img src="/assets/photos/sheb-wireless-circuit.jpg" alt="Wireless power: transmitter and receiver" loading="lazy"><figcaption>Wireless power: transmitter and receiver</figcaption></figure><figure><img src="/assets/photos/sheb-iot.jpg" alt="IoT across solar units" loading="lazy"><figcaption>IoT across solar units</figcaption></figure></div>'),
         ]),
]

AWARDS = [
    ("1", "NASA Space Apps 2021, Mansoura", "Local competition · Sheblanga project"),
    ("1", "Made in Egypt 2024", "Business Track and Best Business Model Canvas, among 400+ teams"),
    ("1", "Eduvation Catalyst 2024", "Among 40+ MENA startups"),
    ("1", "Ministry of Youth and Sports Incubator", "RakTech Sports, among 90+ startups"),
    ("1", "RC Rover", "38th National Radio Science Conference"),
    ("1", "Intel ISEF", "Gharbia Governorate Regional Competition"),
    ("1", "Momentum water-cleaning robot", "Supported the winning team at Dassault Systèmes Worldwide Competition 2021, Dragon Summit Camp 2021 and the 14th UGRF Special Edition"),
    ("1", "IEEE Victoris 2.0", "Plus Victoris Best Design and IoT Best Design (NTRA)"),
    ("1", "Ibdaa, Mansoura University", "DG Collar · Entrepreneurship Track"),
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
    ("AI & data", ["Artificial Intelligence", "Machine Learning", "Deep Learning", "NLP", "LLMs", "Agentic AI", "RAG", "Python", "SQL", "ETL", "Data Pipelines", "DuckDB", "Data Quality", "Power BI", "Data Analysis"]),
    ("Electronics & hardware", ["Digital Electronics", "PCB Design", "IoT", "Arduino", "FPGA", "Renewable Energy Systems"]),
    ("Product & project", ["Product Development", "Project Planning", "Risk Management", "Business Model Development"]),
    ("Languages", ["Arabic (native)", "English (B2 upper-intermediate)"]),
]

RESEARCH = [
    ("Digital Twins", "Interest"), ("Agentic AI", "Interest · thesis"), ("Intelligent energy management", "Interest"),
    ("Smart grids", "Interest"), ("Data centres", "Interest"), ("Smart infrastructure", "Interest"),
]


GALLERY = [('gallery-01', 'Eduvation Catalyst 2024, 1st place', 'Eduvation Catalyst 2024، المركز الأول'), ('gallery-02', '1st place at the 14th UGRF with Momentum Team', 'المركز الأول في UGRF الـ14 ويّا فريق Momentum'), ('gallery-03', 'Startup Power Competition win with Actvex', 'الفوز في Startup Power ويّا Actvex'), ('gallery-04', 'EdTech Startup of the Year, GESR & ExxonMobil', 'أفضل شركة ناشئة في التعليم، GESR وExxonMobil'), ('gallery-05', 'Mastercard Foundation EdTech Fellowship Demo Day', 'Demo Day زمالة Mastercard Foundation للتعليم'), ('gallery-06', 'Winner of the Edafa VC Competition', 'الفوز في مسابقة Edafa VC'), ('gallery-07', 'Exhibiting at Techne Summit Alexandria', 'عارض في Techne Summit الإسكندرية'), ('gallery-08', 'Ministry of Youth & Sports incubation', 'احتضان وزارة الشباب والرياضة'), ('gallery-09', 'Honoured by the Faculty of Engineering’s dean', 'تكريم من عميد كلية الهندسة'), ('gallery-10', 'FEPS Business Incubator', 'حاضنة أعمال FEPS'), ('gallery-11', 'Gen AI Hackathon', 'هاكاثون Gen AI'), ('gallery-12', 'ITI Smart Village', 'ITI Smart Village'), ('gallery-13', 'WE Schools judging ceremony', 'حفل التحكيم في مدارس WE'), ('gallery-14', 'Intel ISEF board meeting', 'اجتماع مجلس Intel ISEF'), ('gallery-15', 'Hult Prize Egypt Summit', 'قمة مصر في Hult Prize'), ('gallery-16', 'Hult Prize at Mansoura University', 'Hult Prize في جامعة المنصورة'), ('gallery-17', 'Honoured by the dean and Huawei', 'تكريم من العميد وHuawei'), ('gallery-18', 'DIVA team, AmCham Egypt', 'فريق DIVA، AmCham مصر'), ('gallery-19', 'AI internship, Instant Software Solutions', 'تدريب الذكاء الاصطناعي، Instant Software Solutions'), ('gallery-20', 'Presenting at Orange Digital Center', 'عرض في مركز Orange الرقمي'), ('gallery-21', 'Orange Digital Center final day', 'اليوم الأخير في مركز Orange الرقمي'), ('gallery-22', 'BanGaea team, crop recommendation system', 'فريق BanGaea، نظام ترشيح المحاصيل'), ('gallery-23', 'Podcast: graduation projects to startups', 'بودكاست: من مشروع التخرّج لشركة ناشئة'), ('gallery-24', 'NaFees AI UI & UX team', 'فريق UI & UX في NaFees AI'), ('dg-01', 'Field-testing the collar on a cow', 'نجرّب الطوق على بقرة في المزرعة'), ('dg-02', 'Best Output Winner, IEEE Victoris & NTRA: EGP 20,000', 'Best Output Winner في IEEE Victoris وNTRA: 20,000 جنيه'), ('dg-03', 'Best Business Model award at MIE (Made in Egypt), IEEE', 'جايزة أفضل نموذج عمل في MIE (صُنع في مصر)، IEEE'), ('dg-04', 'Innovation and Graduation Projects Forum', 'ملتقى الابتكار ومشاريع التخرّج'), ('dg-05', 'DG Collar team for smart farm management, Mansoura Engineering', 'فريق DG Collar لإدارة المزارع الذكية، هندسة المنصورة'), ('dg-06', 'The DG Collar team', 'فريق DG Collar'), ('dg-07', 'The 3D-printed collar and the app at our booth', 'الطوق المطبوع 3D والتطبيق في جناحنا'), ('dg-08', 'A video call about DG Collar', 'اجتماع أونلاين عن DG Collar'), ('vid:dg-vid-01', 'Celebrating with the team on stage', 'نحتفل ويّا الفريق على المسرح'), ('vid:dg-vid-02', 'On stage at MIE, Egyptian Chinese University', 'على المسرح في MIE، الجامعة المصرية الصينية'), ('dg-09', 'MEGast podcast, Episode 1: Graduation projects, guest Ammar Rakha', 'بودكاست MEGast، الحلقة 1: مشاريع التخرّج، والضيف عمّار ياسر رخا'), ('nf-01', 'With the cohort at Career 180', 'ويّا الدفعة في Career 180'), ('nf-02', 'Presenting the hardware to a full hall', 'أعرض الهاردوير قدّام قاعة مليانة'), ('nf-03', 'With the cohort', 'ويّا الدفعة'), ('nf-04', 'At NilePreneurs', 'في NilePreneurs (روّاد النيل)'), ('nf-05', 'Award night at Business Lobby', 'ليلة التكريم في Business Lobby'), ('nf-06', 'Selected for EdVentures EdTech Incubate, first cohort 2024', 'انختارت في EdVentures EdTech Incubate، الدفعة الأولى 2024'), ('vid:nf-vid-01', 'Eduvation Catalyst 2024', 'Eduvation Catalyst 2024'), ('vid:nf-vid-02', 'Celebrating with the prize cheque', 'نحتفل بشيك الجايزة'), ('isef-01', 'With my students, Intel ISEF regional training', 'ويّا طلابي، تدريب Intel ISEF الإقليمي'), ('isef-02', 'Intel ISEF regional judging panel', 'لجنة تحكيم Intel ISEF الإقليمية')]

# where each LinkedIn photo lives: a project dossier, the experience page, or (unlisted) the home wall
PHOTO_HOME = {
    "nafees-ai": ["gallery-01", "vid:nf-vid-01", "vid:nf-vid-02", "nf-06", "nf-02", "nf-05", "nf-04", "nf-01", "nf-03", "gallery-04", "gallery-05", "gallery-06", "gallery-09", "gallery-10", "gallery-11", "gallery-12", "gallery-24"],
    "raktech-sports": ["gallery-08"],
    "dg-collar": ["dg-01", "dg-07", "vid:dg-vid-01", "dg-02", "dg-03", "vid:dg-vid-02", "dg-09", "dg-04", "dg-05", "dg-06", "dg-08"],
    "experience": ["gallery-13", "gallery-14", "isef-01", "isef-02", "gallery-15", "gallery-16", "gallery-08"],
}
_PLACED = {g for v in PHOTO_HOME.values() for g in v}
_GBY = {n: (en, ar) for n, en, ar in GALLERY}
_GBY["ammar-orange-corners"] = ("At Orange Corners Egypt with Abadeer", "في Orange Corners مصر ويّا أبادير")

def _media(n, cap):
    if n.startswith("vid:"):
        v = n[4:]
        return f'<video src="/assets/video/{v}.mp4" poster="/assets/video/{v}.jpg" autoplay muted loop playsinline controls preload="metadata" aria-label="{e(cap)}"></video>'
    return f'<img src="{img_v(n)}" alt="{e(cap)}" loading="lazy">'

# ---- Experience "drop cards": collapsed = first line; "More" unfolds the rest + related photos ----
JOB_ORDER = ["math1-cover", "ammar-we-judging-day", "ammar-orange-corners", "ammar-raktech-founders",
             "ammar-isef-stem-fair", "ammar-hult-hall-of-fame", "ammar-nafees-eduvation", "actvex-abuhashima"]
def order_jobs(jobs):
    return sorted(jobs, key=lambda j: JOB_ORDER.index(j["img"]) if j.get("img") in JOB_ORDER else 99)

L = "linkedin/"
# Captions under each pop-up photo: the photo's LinkedIn title (and its LinkedIn description, where he wrote one).
CAP = {
    L+"exp09-ceremony": ("Ceremony", "الحفل"),
    L+"exp10-certificate": ("Certificate", "الشهادة"),
    L+"exp12-embassy-of-the-netherlands-certificate": ("Embassy of the Netherlands Certificate", "شهادة سفارة هولندا",
        "Successfully completed and graduated from the Orange Corners Dakahlia Incubation Programme with DG Collar, an AgriTech startup developing an AI-powered smart collar for livestock health and activity monitoring. The programme is an initiative of the Kingdom of the Netherlands and the Embassy of the Netherlands in Egypt.",
        "خلّصت وتخرّجت من برنامج احتضان Orange Corners الدقهلية ويّا DG Collar، شركة ناشئة في التكنولوجيا الزراعية تطوّر طوق ذكي بالذكاء الاصطناعي يراقب صحة المواشي ونشاطها. والبرنامج مبادرة من مملكة هولندا وسفارة هولندا في مصر."),
    L+"exp13-super-hero": ("Super HERO", "Super HERO",
        "With Abder Fikry, the Project Manager at Orange Corners Egypt. Abder played a key role in coordinating the incubation programme, managing its activities and workshops, and supporting participating entrepreneurs throughout their startup development journey.",
        "ويّا عبدر فكري، مدير المشروع في Orange Corners مصر. عبدر كان له دور كبير في تنسيق برنامج الاحتضان، وإدارة أنشطته وورش العمل، ودعم روّاد الأعمال المشاركين طول رحلة تطوير شركاتهم."),
    L+"exp14-isef-certificates": ("ISEF Certificates", "شهادات ISEF"),
    L+"exp16-board-meeting": ("Board Meeting", "اجتماع المجلس"),
    "isef-01": ("With my students, Intel ISEF regional training", "ويّا طلابي، تدريب Intel ISEF الإقليمي"),
    "isef-02": ("Intel ISEF regional judging panel", "لجنة تحكيم Intel ISEF الإقليمية"),
    L+"exp24-hall-of-fame": ("Hall of Fame", "Hall of Fame",
        "As the Director of Business Development, I’m truly glad for what my friend Mostafa Nasser and I built together, and I deeply appreciate what our dean, Prof. Mohamed Abdel-Azim, did for us. It was a great experience being one of the Top 5 finalists globally in the on-campus manager competition at the Hult Prize. Seeing our pictures posted on the faculty walls is honestly mind-blowing. ✨🥇",
        "كمدير تطوير الأعمال، فرحان وايد باللي بنيته ويّا ربيعي مصطفى ناصر، وأقدّر وايد اللي سوّاه لنا عميدنا أ.د. محمد عبد العظيم. كانت تجربة حلوة إني أكون من أفضل 5 متأهلين على مستوى العالم في مسابقة مديري الحرم الجامعي في Hult Prize. وإني أشوف صورنا معلّقة على جدران الكلية، صراحة شي ما يتصدّق. ✨🥇"),
    L+"exp25-innovation-incubation-day": ("Innovation & Incubation Day", "يوم الابتكار والاحتضان",
        "Led the committee and built the first version of Innovation & Incubation Day, bringing together seven of the most well-known incubators, starting with “ابدأ مبادرة” from the President’s Office. We were honoured to host Cultiv LLC, Nilepreneurs, TIEC, Information Technology Industry Development Agency, Nahdet El Mahrousa, and EITESAL NGO as part of this milestone event. Proud of what we built from the ground up, the first step of something bigger.",
        "قدت اللجنة وبنيت أول نسخة من يوم الابتكار والاحتضان، وجمعت فيه سبع من أشهر الحاضنات، أوّلها «ابدأ مبادرة» من مكتب رئيس الجمهورية. وتشرّفنا باستضافة Cultiv LLC، وروّاد النيل، وTIEC، وهيئة تنمية صناعة تكنولوجيا المعلومات، ونهضة المحروسة، وجمعية اتصال. فخور باللي بنيناه من الصفر، أول خطوة في شي أكبر."),
    L+"exp26-egypt-summit-qualification-to-the-global": ("Egypt Summit – Qualification to the Global Finals", "قمة مصر – التأهّل للنهائيات العالمية",
        "Helped in preparing the “Egypt Summit for Community Investment Projects” in cooperation with the Innovators Support Fund and the Hult Prize Foundation, under the auspices of Ayman Ashour, Minister of Higher Education and Scientific Research. With Yana Dabaghie, Hult Prize MENA Director, we helped the qualified teams reach the global finals. Our judges were a group of experts and specialists, including Yasser El-Bendary, a serial entrepreneur and Angel Investor.",
        "ساعدت في تجهيز «قمة مصر لمشاريع الاستثمار المجتمعي» بالتعاون ويّا صندوق رعاية المبتكرين ومؤسسة Hult Prize، تحت رعاية أيمن عاشور، وزير التعليم العالي والبحث العلمي. وويّا يانا دباغي، مديرة Hult Prize في الشرق الأوسط وشمال أفريقيا، ساعدنا الفرق المتأهّلة توصل للنهائيات العالمية. وكان المحكّمين نخبة من الخبراء، منهم ياسر البنداري، رائد أعمال ومستثمر ملاك."),
    L+"exp00-gen-ai-hackthon": ("Gen AI Hackathon", "هاكاثون Gen AI"),
    L+"exp01-ui-ux-team": ("UI & UX Team", "فريق UI & UX"),
    L+"exp02-iti-smart-village": ("ITI Smart Village", "ITI Smart Village"),
    L+"exp03-winner-of-the-edafa-vc-competition": ("Winner of the Edafa VC Competition", "الفوز في مسابقة Edafa VC"),
    L+"exp04-edventures-incubation-program-2024": ("EdVentures Incubation Program 2024", "برنامج احتضان EdVentures 2024"),
    L+"exp05-edtech-startup-of-the-year-gesr-exxonmob": ("EdTech Startup of the Year – GESR & ExxonMobil", "أفضل شركة ناشئة في التعليم – GESR وExxonMobil"),
    L+"exp06-eduvation-catalyst-first-place-winner": ("Eduvation Catalyst First Place Winner", "المركز الأول في Eduvation Catalyst"),
    L+"exp07-honored-by-the-faculty-of-engineering-s-": ("Honored by the Faculty of Engineering’s Dean", "تكريم من عميد كلية الهندسة"),
    L+"exp08-feps-business-incubator": ("FEPS Business Incubator", "حاضنة أعمال FEPS",
        "Honored by Dr. Heba Zaki, Ph.D., the CEO of the incubator, and Dr. Maha A. Khalil, Ph.D., the Programs Manager at FEPS (Faculty of Economics and Political Science).",
        "تكرّمت من د. هبة زكي، الرئيس التنفيذي للحاضنة، ود. مها خليل، مديرة البرامج في FEPS (كلية الاقتصاد والعلوم السياسية)."),
    L+"exp17-diva-members": ("DIVA Members", "أعضاء DIVA",
        "A wedding planning mobile app inspired by the elegance of brides. The app integrates VR for attending weddings, allowing guests to experience the event remotely in an immersive way. Through this project, we learned how to develop marketing strategies, partnerships, licensing, team management, and software development, gaining valuable skills in planning and innovation within the wedding industry.",
        "تطبيق موبايل لتنظيم الأعراس مستوحى من أناقة العرايس. التطبيق فيه VR لحضور العرس، فالضيوف يعيشون الحفلة عن بُعد وكأنهم فيها. ومن هالمشروع تعلّمنا كيف نسوّي استراتيجيات التسويق، والشراكات، والتراخيص، وإدارة الفريق، وتطوير البرمجيات، وكسبنا مهارات في التخطيط والابتكار في صناعة الأعراس."),
    L+"exp18-dr-sherif-g-hafez": ("Dr. Sherif G. Hafez", "د. شريف حافظ",
        "I am glad to have this training from a highly dedicated instructor like Dr. Sherif G. Hafez, as it was a remarkable learning journey. I’ve gained insights into areas covered in the training, like project planning, risk management, and stakeholder analysis, and I’m eager to apply this knowledge to enhance our future projects.",
        "فرحان إني خذت هالتدريب ويّا مدرّب مخلص مثل د. شريف حافظ، وكانت رحلة تعلّم مميّزة. فهمت مجالات التدريب مثل تخطيط المشاريع، وإدارة المخاطر، وتحليل أصحاب المصلحة، ومتحمّس أطبّق هالمعرفة عسب نطوّر مشاريعنا الياية."),
    L+"exp22-honoured-by-the-faculty-dean-and-the-hua": ("Honoured by the Faculty dean and the Huawei representative", "تكريم من عميد الكلية وممثل Huawei",
        "During this time, I’ve gained hands-on experience in cutting-edge AI projects, collaborated with top professionals, and made tangible contributions. My journey at the Huawei ICT Academy has set a solid foundation for a promising future in AI. Cheers to more success ahead.",
        "في هالفترة خذت خبرة عملية في مشاريع ذكاء اصطناعي متقدّمة، واشتغلت ويّا محترفين كبار، وكانت لي مساهمات واضحة. رحلتي في أكاديمية Huawei ICT حطّت أساس قوي لمستقبل واعد في الذكاء الاصطناعي. وإن شاء الله نجاحات أكثر ياية."),
    L+"exp23-hcia-ai-v3-0": ("HCIA-AI V3.0", "HCIA-AI V3.0",
        "I successfully passed the HCIA-AI V3.0 mock exam with an impressive score of 900/1000 within the 90-minute duration, showcasing my strong expertise in AI concepts and readiness for real-world applications.",
        "عدّيت الامتحان التجريبي HCIA-AI V3.0 بنجاح بدرجة 900 من 1000 خلال 90 دقيقة، وهذا يبيّن تمكّني من مفاهيم الذكاء الاصطناعي وجاهزيتي للتطبيقات الحقيقية."),
    L+"exp19-eng-ahmed-hafez": ("Eng. Ahmed Hafez", "م. أحمد حافظ",
        "He is an experienced Senior AI Engineer and Kaggle Master, worked as a problem-solving coach for the ECPC competition, and has strong knowledge of C++, Python and MLOps.",
        "مهندس ذكاء اصطناعي أول خبير وKaggle Master، اشتغل مدرّب حل مشكلات في مسابقة ECPC، وعنده معرفة قوية بـC++ وPython وMLOps."),
    L+"exp20-training-certificate": ("Training Certificate", "شهادة التدريب",
        "During my internship, I worked on different kinds of projects, like Fire Detection & Prediction Models on NASA data, Face Detection using OpenCV, Facial Expression Recognition via Transfer Learning, Movie Recommendation System, and Twitter Sentiment Analysis, where I was passionate about AI, Computer Vision & NLP.",
        "خلال التدريب اشتغلت على مشاريع مختلفة، مثل نماذج كشف الحرايق والتنبّؤ فيها على بيانات NASA، وكشف الوجوه بـOpenCV، والتعرّف على تعابير الوجه بالـTransfer Learning، ونظام ترشيح أفلام، وتحليل المشاعر في تويتر، وكنت شغوف بالذكاء الاصطناعي والرؤية الحاسوبية والـNLP."),
    L+"exp21-diploma-certificate": ("Diploma Certificate", "شهادة الدبلومة"),
    L+"exp27-final-day": ("Final Day", "اليوم الأخير"),
    L+"exp28-bangaea-team": ("BanGaea Team", "فريق BanGaea",
        "Our project, Farming System that Reshapes Our Old Story, is the slogan we use to show our project, which is a crop recommendation system that applies machine learning in agriculture, under the supervision of Eng. Mahmoud Bustami and Eng. Rewan Hisham.",
        "«نظام زراعة يعيد كتابة قصتنا القديمة» هو الشعار اللي نعرض فيه مشروعنا، وهو نظام ترشيح محاصيل يطبّق تعلّم الآلة في الزراعة، تحت إشراف م. محمود بسطامي وم. ريوان هشام."),
    "ammar-lifemedical-device": ("A patient monitor at Life Medical Equipment", "جهاز مراقبة مرضى في Life Medical Equipment"),
    "ammar-lifemedical-board": ("Opening up a device for maintenance", "أفتح جهاز عسب أصونه"),
    "ammar-studygate-booth": ("With Mr. Fadi Zain, Study Gate’s CEO, and Mahmoud Wageeh at our booth", "ويّا أ. فادي زين، الرئيس التنفيذي لـStudy Gate، ومحمود وجيه في جناحنا"),
    "ammar-adipec-welcome": ("At the entrance of ADIPEC 2026", "عند مدخل أديبك 2026"),
    "ammar-adipec-adnoc": ("At the ADNOC stand", "عند جناح أدنوك"),
    "ammar-adipec-iss": ("At the ISS International stand", "عند جناح ISS International"),
    "ammar-najah-badge": ("My exhibitor badge: Education Counselor, Najah Abu Dhabi", "بطاقتي كعارض: مستشار تعليمي، معرض نجاح أبوظبي"),
    "ammar-raktech-ministry": ("Ministry of Youth & Sports incubation", "احتضان وزارة الشباب والرياضة"),
    "ammar-raktech": ("RakTech Sports", "RakTech Sports"),
    "actvex-trophy": ("The Startup Power trophy", "كأس Startup Power"),
    "actvex-wall": ("At the winners’ wall", "عند جدار الفايزين"),
}
DROP = {
    "ammar-we-judging-day": dict(ph=[L+"exp09-ceremony", L+"exp10-certificate"]),
    "ammar-orange-corners": dict(ph=[L+"exp12-embassy-of-the-netherlands-certificate", L+"exp13-super-hero"], link=("/projects/dg-collar/", "Read the DG Collar dossier →", "اقرا ملف DG Collar ←")),
    "ammar-raktech-founders": dict(ph=["ammar-raktech-ministry"], link=("/projects/raktech-sports/", "Open the RakTech Sports dossier →", "افتح ملف RakTech Sports ←")),
    "ammar-isef-stem-fair": dict(ph=[L+"exp14-isef-certificates", "isef-01", "isef-02"]),
    "ammar-hult-hall-of-fame": dict(ph=[L+"exp24-hall-of-fame", L+"exp25-innovation-incubation-day", L+"exp26-egypt-summit-qualification-to-the-global"]),
    "ammar-nafees-eduvation": dict(ph=[L+"exp00-gen-ai-hackthon", L+"exp01-ui-ux-team", L+"exp02-iti-smart-village", L+"exp03-winner-of-the-edafa-vc-competition", L+"exp04-edventures-incubation-program-2024", L+"exp05-edtech-startup-of-the-year-gesr-exxonmob", L+"exp06-eduvation-catalyst-first-place-winner", L+"exp07-honored-by-the-faculty-of-engineering-s-", L+"exp08-feps-business-incubator"], link=("/projects/nafees-ai/", "Open the NaFees AI dossier →", "افتح ملف NaFees AI ←")),
    "actvex-abuhashima": dict(ph=["actvex-trophy", "actvex-wall"], link=("#actvex-story", "Read the full story →", "اقرا القصة كاملة ←")),
}
def _cap(n, lang):
    c = CAP[n]
    return c[0] if lang == "en" else c[1]
def _desc(n, lang):
    c = CAP[n]
    return (c[2] if lang == "en" else c[3]) if len(c) > 2 else ""

def drop(j, lang):
    d = j.get("drop") or DROP.get(j.get("img"), {})
    if not (j["b"][1:] or d):
        return ""
    more = "More" if lang == "en" else "المزيد"
    txt = "".join(f"<p>{e(b)}</p>" for b in j["b"])
    if d.get("link"):
        href, le, la = d["link"]
        if lang == "ar" and href.startswith("/"): href = "/ar" + href
        txt += f'<p><a class="text-link" href="{href}">{e(le if lang == "en" else la)}</a></p>'
    figs = "".join(f'<figure class="chain-frame"><div class="chain-img">{_media(n, _cap(n, lang))}</div><figcaption><strong>{e(_cap(n, lang))}</strong>{f"<span>{e(_desc(n, lang))}</span>" if _desc(n, lang) else ""}</figcaption></figure>' for n in d.get("ph", []))
    return f'<button class="drop-btn" type="button" aria-haspopup="dialog">{more}</button><template class="drop-tpl"><div class="chain-text">{txt}</div><div class="chain-frames">{figs}</div></template>'

def timeline_html(jobs, lang, short=False):
    ph = "Photo slot" if lang == "en" else "مكان صورة"
    return "".join(f"""<article class="card timeline-item">
  <div>{f'<img class="tl-logo" src="{img_v(j["logo"])}" alt="" loading="lazy">' if j.get("logo") else ""}<p class="when">{e(j['w'])}</p><h3>{e(j['t'])}</h3><span class="org">{e(j['o'])}</span></div>
  <p class="desc">{e(j["b"][0] if not short else " ".join(j["b"]))}</p>
  {slot(ph, j['ph'], "timeline-photo", j.get('img')) if j.get('img') else ""}
  {"" if short else drop(j, lang)}
</article>""" for j in jobs)

# ---- Internships and the Abu Dhabi card (same drop-card idea as the work timeline), EN + AR ----
INTERN = [
    dict(logo="logo-amcham", img=L+"exp17-diva-members",
         en=dict(w="Sep 2023", t="Project Management Trainee", o="AmCham Egypt · On-site", ph="DIVA Members",
                 b=["Practical training in project planning, risk management and stakeholder analysis, with Dr. Sherif G. Hafez.", "We built DIVA, a wedding-planning app with VR, and learned marketing, partnerships, licensing and team management along the way."]),
         ar=dict(w="سبتمبر 2023", t="متدرّب إدارة مشاريع", o="AmCham مصر · حضوري", ph="أعضاء DIVA",
                 b=["تدريب عملي في تخطيط المشاريع وإدارة المخاطر وتحليل أصحاب المصلحة، ويّا د. شريف حافظ.", "وسوّينا DIVA، تطبيق لتنظيم الأعراس فيه VR، وتعلّمنا التسويق والشراكات والتراخيص وإدارة الفريق."]),
         drop=dict(ph=[L+"exp17-diva-members", L+"exp18-dr-sherif-g-hafez"])),
    dict(logo="logo-huawei", img=L+"exp22-honoured-by-the-faculty-dean-and-the-hua",
         en=dict(w="Aug 2023", t="Artificial Intelligence Trainee", o="Huawei ICT Academy Egypt · Mansoura · On-site", ph="Honoured by the Faculty dean and the Huawei representative",
                 b=["Scored 900/1000 on the HCIA-AI V3.0 mock exam and was honoured by the Faculty dean and the Huawei representative."]),
         ar=dict(w="أغسطس 2023", t="متدرّب ذكاء اصطناعي", o="أكاديمية Huawei ICT مصر · المنصورة · حضوري", ph="تكريم من عميد الكلية وممثل Huawei",
                 b=["جبت 900 من 1000 في الامتحان التجريبي HCIA-AI V3.0، وتكرّمت من عميد الكلية وممثل Huawei."]),
         drop=dict(ph=[L+"exp22-honoured-by-the-faculty-dean-and-the-hua", L+"exp23-hcia-ai-v3-0"])),
    dict(logo="logo-iti",
         en=dict(w="Aug – Sep 2023", t="Business Intelligence Trainee", o="Information Technology Institute (ITI)",
                 b=["Built end-to-end BI solutions with SQL, ETL and Power BI, and wrote and optimised advanced SQL queries for analysis and reporting."]),
         ar=dict(w="أغسطس – سبتمبر 2023", t="متدرّب ذكاء أعمال", o="معهد تكنولوجيا المعلومات (ITI)",
                 b=["سوّيت حلول BI كاملة بـSQL وETL وPower BI، وكتبت استعلامات SQL متقدمة وحسّنتها حق التحليل والتقارير."])),
    dict(logo="logo-instant", img=L+"exp19-eng-ahmed-hafez",
         en=dict(w="Jul – Sep 2023", t="AI Engineer Trainee", o="Instant Software Solutions · Remote", ph="Eng. Ahmed Hafez",
                 b=["AI, computer vision and NLP projects: fire detection on NASA data, face detection, facial-expression recognition, a movie recommender and Twitter sentiment analysis."]),
         ar=dict(w="يوليو – سبتمبر 2023", t="متدرّب مهندس ذكاء اصطناعي", o="Instant Software Solutions · عن بُعد", ph="م. أحمد حافظ",
                 b=["مشاريع ذكاء اصطناعي ورؤية حاسوبية وNLP: كشف الحرايق على بيانات NASA، وكشف الوجوه، والتعرّف على تعابير الوجه، ونظام ترشيح أفلام، وتحليل المشاعر في تويتر."]),
         drop=dict(ph=[L+"exp19-eng-ahmed-hafez", L+"exp20-training-certificate", L+"exp21-diploma-certificate"])),
    dict(logo="logo-odc", img=L+"exp27-final-day",
         en=dict(w="Sep – Oct 2022", t="Data Scientist Trainee", o="Orange Digital Center Egypt · The GrEEK Campus, Cairo", ph="Final Day",
                 b=["One of 60 trainees accepted out of 3,000+ applicants.", "Our team, BanGaea, built a machine-learning crop recommendation system and took 2nd place in the final project."]),
         ar=dict(w="سبتمبر – أكتوبر 2022", t="متدرّب علم بيانات", o="مركز Orange الرقمي مصر · The GrEEK Campus، القاهرة", ph="اليوم الأخير",
                 b=["واحد من 60 متدرّب انقبلوا من بين أكثر من 3,000 متقدّم.", "وفريقنا BanGaea سوّى نظام ترشيح محاصيل بتعلّم الآلة، وخذنا المركز الثاني في المشروع النهائي."]),
         drop=dict(ph=[L+"exp27-final-day", L+"exp28-bangaea-team"])),
]
ABU = dict(logo="logo-lifemedical", img="ammar-lifemedical-device",
    en=dict(w="Jul – Aug 2022", t="Hardware Maintenance Trainee", o="Life Medical Equipment · Abu Dhabi", ph="Life Medical Equipment, Abu Dhabi",
            b=["Learned how real medical systems are run and maintained, not the brochure version.", "Studied the operation and maintenance of DVT-2600, DTS-3000 and radiofrequency ablation systems, and worked with colleagues and clients from the UAE, India and the Philippines."]),
    ar=dict(w="يوليو – أغسطس 2022", t="متدرّب صيانة هاردوير", o="Life Medical Equipment · أبوظبي", ph="Life Medical Equipment، أبوظبي",
            b=["تعلّمت كيف الأجهزة الطبية الحقيقية تشتغل وتنصان، مب نسخة البروشور.", "درست تشغيل وصيانة أجهزة DVT-2600 وDTS-3000 وأنظمة الكيّ بالترددات الراديوية، واشتغلت ويّا زملاء وعملاء من الإمارات والهند والفلبين."]),
    drop=dict(ph=["ammar-lifemedical-device", "ammar-lifemedical-board"]))
SG = dict(logo="logo-studygate", img="ammar-studygate-booth",
    en=dict(w="Oct 2026", t="Education Counselor", o="Study Gate Group · Najah Abu Dhabi, ADNEC Centre Abu Dhabi · Exhibitor", ph="With Mr. Fadi Zain, Study Gate’s CEO, and Mahmoud Wageeh",
            b=["At the Najah Abu Dhabi education fair at ADNEC Centre Abu Dhabi (18–21 October 2026), I advised students and their parents on which universities, private and public, they could send their children to in Hungary, Spain, Germany and the UK.",
               "I care about young people and helping them find the right path; families came to our booth from Morocco, Romania, the UAE, Palestine, India and more.",
               "Study Gate is a study-abroad agency with 13+ years of experience, representing 40+ European universities."]),
    ar=dict(w="أكتوبر 2026", t="مستشار تعليمي", o="Study Gate Group · معرض نجاح أبوظبي، مركز أدنيك أبوظبي · عارض", ph="ويّا أ. فادي زين، الرئيس التنفيذي لـStudy Gate، ومحمود وجيه",
            b=["في معرض نجاح أبوظبي في أدنيك (18–21 أكتوبر 2026) كنت أنصح الطلاب وأهاليهم بالجامعات اللي يقدرون يرسلون عيالهم لها في المجر وإسبانيا وألمانيا وبريطانيا، خاصة كانت أو حكومية.",
               "أهتم بالشباب وأحب أساعدهم يلقون طريقهم الصح، وجانا أهالي من المغرب ورومانيا والإمارات وفلسطين والهند وغيرهم.",
               "Study Gate شركة للدراسة في الخارج عندها أكثر من 13 سنة خبرة، وتمثّل أكثر من 40 جامعة أوروبية."]),
    drop=dict(ph=["ammar-studygate-booth", "ammar-najah-badge"]))
ADIPEC = dict(logo="logo-adipec", img="ammar-adipec-iss",
    en=dict(w="Nov 2026", t="ADIPEC 2026", o="ADNEC Centre Abu Dhabi · Visitor", ph="At the ISS International stand",
            b=["I make a point of attending industry events like ADIPEC, the global energy exhibition and conference, to see where the industry is heading and meet the people behind it.",
               "There I met teams from companies such as NMDC, ADNOC and Fugro."]),
    ar=dict(w="نوفمبر 2026", t="أديبك 2026", o="مركز أدنيك أبوظبي · زائر", ph="عند جناح ISS International",
            b=["أحرص أحضر فعاليات مثل أديبك، المعرض والمؤتمر العالمي للطاقة، عسب أشوف وين رايحة الصناعة وأتعرّف على الناس اللي وراها.",
               "وهناك قابلت فرق من شركات مثل NMDC وأدنوك وFugro."]),
    drop=dict(ph=["ammar-adipec-iss", "ammar-adipec-welcome", "ammar-adipec-adnoc"]))
def _card(x, lang):
    d = dict(x[lang]); d.update(logo=x.get("logo"), img=x.get("img"), drop=x.get("drop"))
    return d
def internships_html(lang):
    h, sub = ("Internships.", "Where I trained before the real arenas.") if lang == "en" else ("التدريبات.", "وين تدرّبت قبل الميادين الحقيقية.")
    return f"""<section id="internships" class="section">
  <div class="section-heading"><h2>{h}</h2><p class="sub arena-sub">{sub}</p></div>
  <div class="timeline">{timeline_html([_card(x, lang) for x in INTERN], lang)}</div>
</section>"""
def abu_dhabi_html(lang):
    h, sub = ("My steps in the capital.", "Abu Dhabi, where trust is built.") if lang == "en" else ("خطواتي في العاصمة.", "أبوظبي، وين تنبني الثقة.")
    return f"""<section id="abu-dhabi" class="section">
  <div class="section-heading"><h2>{h}</h2><p class="sub arena-sub">{sub}</p></div>
  <div class="timeline">{timeline_html([_card(ADIPEC, lang), _card(SG, lang), _card(ABU, lang)], lang)}</div>
</section>"""

def story_media(lang):
    return lambda n: _media(n, _GBY[n][0 if lang == "en" else 1])

def _figs(ids, lang):
    return "".join(f'<figure class="g-item">{_media(n, _GBY[n][0 if lang == "en" else 1])}<figcaption>{e(_GBY[n][0 if lang == "en" else 1])}</figcaption></figure>' for n in ids)

def _figs_old(ids, lang):
    return "".join(f'<figure class="g-item"><img src="{img_v(n)}" alt="{e(_GBY[n][0 if lang == "en" else 1])}" loading="lazy"><figcaption>{e(_GBY[n][0 if lang == "en" else 1])}</figcaption></figure>' for n in ids)

def photo_wall(key, lang):
    ids = PHOTO_HOME.get(key)
    if not ids:
        return ""
    h = {"en": ("Moments from the arenas.", "The stages, the teams and the trophies along the way."),
         "ar": ("لقطات من الميادين.", "المنصّات، والفرق، والجوايز اللي في الطريق.")}[lang]
    if key == "dg-collar":
        h = {"en": ("Moments that stabbed my heart with tears.", "This was the last time I saw our beloved team, whose souls I will never ever forget, no matter how old I get."),
             "ar": ("لحظات طعنت قلبي بالدموع.", "هذي كانت آخر مرة أشوف فيها فريقنا الغالي، اللي عمري ما بنسى أرواحهم مهما كبرت.")}[lang]
    return f"""<section class="section gallery-sec photo-wall">
  <div class="section-heading"><h2>{e(h[0])}</h2><p class="sub">{e(h[1])}</p></div>
  <div class="gallery">{_figs(ids, lang)}</div>
</section>"""

def gallery(lang):
    h = {"en": ("Moments from the arenas.", "Straight from my LinkedIn: the stages, the teams and the trophies along the way."),
         "ar": ("لقطات من الميادين.", "من لينكدإن على طول: المنصّات، والفرق، والجوايز اللي في الطريق.")}[lang]
    items = _figs([n for n, _a, _b in GALLERY if n not in _PLACED], lang)
    return f"""<section id="moments" class="section gallery-sec">
  <div class="section-heading"><h2>{e(h[0])}</h2><p class="sub">{e(h[1])}</p></div>
  <div class="gallery">{items}</div>
</section>"""


MODES = [
    ("mode-entrepreneur", "Entrepreneur", "ريادي أعمال",
     "Honoured by the Minister of Youth and Sports, Dr. Ashraf Sobhy, in 2024 as the best sports startup",
     "تكريم من وزير الشباب والرياضة د. أشرف صبحي في 2024 كأفضل شركة ناشئة في مجال الرياضة",
     "", ""),
    ("mode-data", "Data Engineer", "مهندس بيانات",
     "I build databases and the pipelines that collect, clean and move data for data and AI projects",
     "أبني قواعد البيانات والـpipelines اللي تجمع الداتا وتنظّفها وتنقلها لمشاريع الداتا والذكاء الاصطناعي",
     "", ""),
    ("mode-ta", "Lecturer", "محاضر",
     "Teaching advanced mathematics to university students through one-on-one and group sessions, both online and in person.",
     "أدرّس طلاب الجامعات رياضيات متقدمة، في جلسات فردية وجماعية، أونلاين وحضوري.",
     "", ""),
]

def latest_btn(lang):
    if lang == "ar":
        return '<a class="hero-proof" href="https://github.com/rakha369/hoops-data-pipeline" target="_blank" rel="noopener" title="Hoops Data Pipeline: 126,314 صف، 10 فحوصات جودة"><span class="hp-dot" aria-hidden="true"></span>آخر شغل<span class="hp-go" aria-hidden="true">←</span></a>'
    return '<a class="hero-proof" href="https://github.com/rakha369/hoops-data-pipeline" target="_blank" rel="noopener" title="Hoops Data Pipeline: 126,314 rows, 10 quality checks, tested on GitHub"><span class="hp-dot" aria-hidden="true"></span>Latest build<span class="hp-go" aria-hidden="true">→</span></a>'

def modes_section(lang):
    h = "Ammar’s Modes." if lang == "en" else "مودات عمّار."
    cards = "".join(f'''<article class="mode-card"><div class="mode-copy"><h3>{e(en if lang == "en" else ar)}</h3><p>{e(den if lang == "en" else dar)}</p>{latest_btn(lang) if img == "mode-data" else ""}</div><div class="mode-photo"><img src="{img_v(img)}" alt="{e(en)}" loading="lazy">{f'<span class="mode-tag">{e(cen if lang == "en" else car)}</span>' if cen else ""}</div></article>'''
                    for img, en, ar, den, dar, cen, car in MODES)
    motto = ("Hardware by Study.<br>AI by thesis.<br>Business by Character." if lang == "en"
             else "هاردوير بالدراسة.<br>ذكاء اصطناعي بالرسالة.<br>وبزنس بالشخصية.")
    return f"""<section class="motto-sec wrap"><h2 class="motto">{motto}</h2></section>
<section id="modes" class="section">
  <div class="section-heading"><h2>{h}</h2></div>
  <div class="modes-grid">{cards}</div>
</section>"""

# ---------------------------------------------------------------- EN home: long-scroll sections (YG order)
HOME_STACK = ["Python", "HTML", "CSS", "SQL", "MySQL", "PostgreSQL", "GCP", "Jupyter Notebook", "ETL"]

IMPACT = [
    ("1st of 90+", "startups at the Ministry of Youth and Sports Incubator", "RakTech Sports",
     "الأول من 90+", "شركة ناشئة في حاضنة وزارة الشباب والرياضة", "/projects/raktech-sports/"),
    ("1st of 40+", "MENA startups at Eduvation Catalyst 2024", "NaFees AI",
     "الأول من 40+", "شركة ناشئة في المنطقة في Eduvation Catalyst 2024", "/projects/nafees-ai/"),
    ("Top of 600+", "teams: Best Graduation Project, Egyptian Engineers Syndicate", "DG Collar",
     "الأفضل من 600+", "فريق: أفضل مشروع تخرج من نقابة المهندسين المصرية", "/projects/dg-collar/"),
    ("1 of 60", "picked from 3,000+ applicants for data science at Orange Digital Center", "Data",
     "واحد من 60", "انختاروا من بين 3,000+ متقدّم لبرنامج علم البيانات في Orange Digital Center", "/experience/#internships"),
]

def impact_html(lang):
    ar = lang == "ar"; pre = "/ar" if ar else ""
    cards = "".join(f'<a class="card stat-card" href="{pre}{href}"><div class="stat-card-copy"><strong>{e(ah if ar else h)}</strong><span>{e(at if ar else t)}</span></div>'
                    f'<div class="stat-card-foot">{e({"Data": "داتا"}.get(tag, tag) if ar else tag)} <span>{"←" if ar else "→"}</span></div></a>' for h, t, tag, ah, at, href in IMPACT)
    return f'<section class="stats-section impact-strip wrap" aria-label="{"بالأرقام" if ar else "In numbers"}">{cards}</section>'

def home_sections():
    tl = timeline_html([j for k in ("math1-cover", "ammar-raktech-founders", "actvex-abuhashima") for j in JOBS if j.get("img") == k], "en")
    cards = "".join(project_card(p) for p in PROJECTS)
    chips = "".join(f"<span>{e(x)}</span>" for x in HOME_STACK)
    return f"""
<section id="about" class="section intro-section">
  <div><h2>9 to 5 on the clock.<br>How I pay the bills.</h2></div>
  <div class="intro-grid body-copy">
    <p>I graduated from Mansoura University’s Faculty of Engineering in Electronics and Communications Engineering, class of <span class="yr-cap">2024</span>, then went into the MSc program in Computer and Control Engineering. By day I teach university students <span class="co-link">calculus and pure mathematics</span>.</p>
    <p>By night I’m Managing Partner at <a class="co-link" href="{RAKTECH_LI}" target="_blank" rel="noopener">RakTech Sports</a>, running the day-to-day as an entrepreneur: the finances, the marketing, keeping the operation organised, and drawing up contracts with players’ agents.</p>
  </div>
</section>
{modes_section("en")}

<section id="projects" class="section">
  <div class="section-heading"><h2>Side projects that snowballed into legacy.</h2></div>
  <div class="project-grid">{cards}</div>
</section>

<section id="work" class="section">
  <div class="section-heading"><h2>Hustle Journey.</h2><p class="sub arena-sub">Crafts gained from the arenas.</p></div>
  <div class="timeline">{tl}</div>
  <div class="learn-more"><a class="primary-action" href="/experience/">Learn more →</a></div>
</section>


{__import__("venn").section("en")}


<section id="life" class="section">
  <div class="section-heading"><h2>Off the clock: passing it on.</h2></div>
  <div class="life-grid">
    <article class="card life-card ep-card"><span class="label-sm">Passing it on</span><h3>Handing the experience to the next generation.</h3><p>Guest on the MEGast podcast, Episode 1: graduation projects.</p><a class="ep-btn" href="https://www.youtube.com/watch?v=Uu553EFht8Q" target="_blank" rel="noopener">Watch the episode →</a><a class="ep-play" href="https://www.youtube.com/watch?v=Uu553EFht8Q" target="_blank" rel="noopener" aria-label="Play the MEGast episode on YouTube">{slot("Photo slot", "Guest on the MEGast podcast", "", "ammar-megast-podcast")}<span class="ep-play-icon" aria-hidden="true"></span></a></article>
    <article class="card life-card"><span class="label-sm">Teaching</span><h3>100+ students and counting.</h3><p>Scratch, App Inventor, Arduino, Python and data analysis.</p>{slot("Photo slot", "With my students", "", "isef-01")}</article>
  </div>
</section>


<section class="wrap">
  <div class="card character-section">
    <div class="char-photo"><span class="doc-bubble" dir="ltr" aria-hidden="true">What’s up, Doc?</span>{slot("Photo slot", "Ammar Yasser Rakha", "", "ammar-howiroll")}<div class="char-sticker"><p class="char-fun">I add fun to learning, because I’m from the generation of tomorrow’s youth.</p><img class="st-sticker" src="/assets/photos/spacetoon-sticker.png" alt="Spacetoon" loading="lazy"></div></div>
    <div>
      <h2 class="stack-title">How I roll.</h2>
      <div class="principles">
        <p>Curiosity first, problem-solving right after.</p>
        <p>I don’t miss the forest for the trees: I zoom out to see how the whole system works.</p>
        <p>New industry? I hit the ground running and go straight for the real-world snag.</p>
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
  <div class="card stat-card"><div class="stat-card-copy"><strong>9× 1st place</strong><span>from NASA Space Apps to Intel ISEF, plus three basketball titles</span></div><div class="stat-card-foot">Awards</div></div>
  <a class="card stat-card" href="/education/"><div class="stat-card-copy"><strong>3.875 / 4.00</strong><span>MSc GPA in Computer Engineering, researching LLMs for PCB design</span></div><div class="stat-card-foot">Education <span>→</span></div></a>
</section>"""
    tabs = [
        ("about", "About", "Who I am, how I roll, and the stack I reach for."),
        ("education", "Education", "Two Mansoura degrees, one thesis on LLMs and PCBs, and my research interests."),
        ("experience", "Experience", "RakTech Sports, NaFees AI, seven project dossiers, judging, incubation, teaching and six internships."),
        ("contact", "Contact", "Email, phone and LinkedIn. Dubai-based, valid UAE visa."),
    ]
    tabcards = "".join(f'<a class="card tab-card" href="/{s}/"><h3>{n}</h3><p>{d}</p><span class="cta">Open {n.lower()} →</span></a>' for s, n, d in tabs)
    feat = "".join(project_card(p) for p in PROJECTS[:4])
    body = f"""<section class="hero-section">
  <div class="hero-copy">
    <p class="hero-role">Data Engineer, Lecturer &amp; Entrepreneur. Based in the UAE.</p>
    <h1>I build solutions by asking “How?” and “Why?”</h1>
    <p class="hero-lede">Sometimes they become side businesses or lessons that shape my personality. But it always ends up with things I never imagined I would create. Through it all, I keep asking Allah for one thing: barakah in my life and for my family, so I would be grateful if you would make dua for my parents.</p>
    <p class="dua-verse" lang="ar" dir="rtl">﴿رَّبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا﴾</p>
    <div class="hero-actions"><a class="primary-action" href="#work">See the work</a><a class="secondary-action" href="{RESUME}" target="_blank" rel="noopener">Resume</a></div>
  </div>
  <div class="hero-card">
    <img class="hero-photo" src="/assets/ammar.jpg" alt="Portrait of Ammar Yasser Rakha" width="900" height="1350">
    <div class="status-note"><span>Current goal</span><strong>Seeking extraordinary fingerprints on the world.</strong></div>
  </div>
</section>
""" + home_sections() + coffee_section("en", False).replace('<section class="contact-section is-home">', '<section id="contact" class="contact-section is-home">')
    write("", page("", "Ammar Yasser Rakha | Data Engineer & Lecturer", body, extra_head='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&display=swap" rel="stylesheet">'))

def about():
    redirect("about", "/#about")

def story_fold(block, lang):
    # keep the first two paragraphs visible, fold the rest behind a toggle (keeps his full text)
    i = block.index('<div class="ax-copy">') + len('<div class="ax-copy">')
    j = block.index('</div>', i)
    body = block[i:j]
    k = -1
    for _ in range(2):
        k = body.index('</p>', k + 1)
    k += len('</p>')
    lab = "Read the full story" if lang == "en" else "اقرأ القصة كاملة"
    return block[:i] + body[:k] + f'<details class="story-more"><summary>{lab}</summary>{body[k:]}</details>' + block[j:]

def experience():
    stack = "".join(f'<div><h3>{e(g)}</h3><div class="stack-list">{"".join(f"<span>{e(x)}</span>" for x in xs)}</div></div>' for g, xs in STACK)
    tl = timeline_html(order_jobs(JOBS), "en")
    tr = "".join(f'<div class="card train-card"><span class="when">{e(w)}</span><h3>{e(t)}</h3><span class="label-sm">{e(o)}</span><p>{e(d)}</p></div>' for w, t, o, d in TRAIN)
    body = work_quote("en", True) + head("Experience", "What I bring when the chips are down.",
                "Data, teaching and building products: from the lecture hall to RakTech Sports and NaFees AI, plus the internships that trained me.") + f"""
<section class="section" style="padding-top:2rem"><div class="timeline">{tl}</div></section>
<section id="projects" class="section" style="padding-top:0">
  <div class="section-heading"><h2>Side projects that snowballed into legacy.</h2></div>
  <div class="project-grid">{"".join(project_card(p) for p in PROJECTS)}</div>
</section>
<section class="wrap">
  <div class="card stack-section">
    <div><h2 style="font-size:clamp(2rem,3.6vw,3.2rem);line-height:1;font-weight:400">My go-to toolkit when a problem won’t play ball.</h2></div>
    <div class="stack-groups">{stack}</div>
  </div>
</section>
{abu_dhabi_html("en")}
{internships_html("en")}
{story_fold(actvex_story.BLOCK["en"], "en")}"""
    write("experience", page("experience", "Experience | Ammar Yasser Rakha", body))

CARD_STAT = {
    "raktech-sports": ("1st of 90+", "startups, Ministry of Youth and Sports Incubator", "الأول من 90+", "شركة ناشئة، حاضنة وزارة الشباب والرياضة"),
    "nafees-ai": ("1st of 40+", "MENA startups, Eduvation Catalyst 2024", "الأول من 40+", "شركة ناشئة في المنطقة، Eduvation Catalyst 2024"),
    "dg-collar": ("Top of 600+", "teams, Egyptian Engineers Syndicate", "الأفضل من 600+", "فريق، نقابة المهندسين المصرية"),
    "sheblanga": ("1st place", "NASA Space Apps Mansoura 2021", "المركز الأول", "NASA Space Apps المنصورة 2021"),
}

def card_stat(slug, lang):
    if slug not in CARD_STAT: return ""
    b, s, ab, as_ = CARD_STAT[slug]
    ar = lang == "ar"
    return f'<span class="card-stat"><b>{e(ab if ar else b)}</b><small>{e(as_ if ar else s)}</small></span>'

def project_card(p):
    return f'<a class="card project-card{" is-featured" if p["slug"] in FEATURED else ""}" href="/projects/{p["slug"]}/">{mark_html(p)}<span class="kind">{e(p["kind"])}</span><h3>{e(p["name"])}</h3>{card_stat(p["slug"], "en")}<p>{e(p["lede"])}</p><span class="cta">Open dossier →</span></a>'

def projects():
    cards = "".join(project_card(p) for p in PROJECTS)
    body = head("Projects", "Engineering and research that snowballed into startups.",
                "Every card opens a full dossier: the brief, what was built, and the results.") + f"""
<section class="section" style="padding-top:2rem"><div class="project-grid">{cards}</div></section>"""
    write("projects", '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Projects | Ammar Yasser Rakha</title><meta http-equiv="refresh" content="0; url=/experience/#projects"><link rel="canonical" href="/experience/#projects"></head><body><a href="/experience/#projects">Projects now live under Experience</a></body></html>')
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
  <p class="crumbs"><a href="/experience/#projects">Experience</a> / {e(p['name'])}</p>
  <header class="dossier-masthead">
    <div class="dossier-masthead-copy">
      <p class="dossier-index">File {i+1:02d} / {n:02d}</p>
      <h1>{e(p['name'])}</h1>
      <p class="dossier-lede">{e(p['lede'])}</p>
      <div class="dossier-meta">{"".join(f"<span>{e(m)}</span>" for m in p['meta'])}</div>
      <div class="dossier-stack">{"".join(f"<span>{e(s)}</span>" for s in p['stack'])}</div>
    </div>
    <div class="dossier-cover">{slot("Cover image slot", p['name'], "cover-contain" if p['slug'] in COVER_CONTAIN else "", COVERS.get(p['slug']))}</div>
  </header>
  {STORIES[p["slug"]].render("en", story_media("en"), e) if p["slug"] in STORIES else f'<div class="dossier-body"><nav class="dossier-rail" aria-label="Dossier chapters">{rail}</nav><div class="dossier-chapters">{ch}</div></div>{photo_wall(p["slug"], "en")}'}
  <nav class="dossier-pager" aria-label="More projects">{pl}<a class="dossier-pager-home" href="/experience/#projects">All projects</a>{nl}</nav>
</article>"""
        write(f"projects/{p['slug']}", page(f"projects/{p['slug']}", f"{p['name']} | Ammar Yasser Rakha", body, p["lede"]))

def hoops_redirects():
    for pre in ("", "ar/"):
        d = ROOT / f"{pre}projects/hoops-data"; d.mkdir(parents=True, exist_ok=True)
        to = "https://github.com/rakha369/hoops-data-pipeline"
        (d / "index.html").write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Hoops Data Pipeline</title><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{to}"></head><body><a href="{to}">RakTech Sports: data</a></body></html>', encoding="utf-8")

def awards():
    def medal(k):
        return {"1": ('', '1st'), "2": (' silver', '2nd'), "r": (' star', '★')}[k]
    cards = "".join(f'<div class="card award" data-k="{k}"><span class="medal{medal(k)[0]}">{medal(k)[1]}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for k, t, d in AWARDS)
    c1 = sum(1 for a in AWARDS if a[0] == "1"); c2 = sum(1 for a in AWARDS if a[0] == "2"); cr = sum(1 for a in AWARDS if a[0] == "r")
    body = head("Awards & honors", "The trophy shelf. It needed reinforcing.",
                "Competitions, hackathons, incubators and a basketball court, sorted so you can filter.") + f"""
<section class="section" style="padding-top:2rem">
  <div class="campus-stats">
    <div class="card campus-stat"><span>First places</span><strong>{c1}</strong><p>From NASA Space Apps to Intel ISEF.</p></div>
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
    write("awards", '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Ammar Yasser Rakha</title><meta http-equiv="refresh" content="0; url=/"><link rel="canonical" href="/"></head><body><a href="/">Home</a></body></html>')


WORK_HADITH = '''<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=swap" rel="stylesheet">
<section class="wrap edu-verse-wrap"><div class="ev-frame" lang="ar" dir="rtl">
  <span class="ev-c tl"><svg class="ev-star" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span><span class="ev-c tr"><svg class="ev-star" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span><span class="ev-c bl"><svg class="ev-star" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span><span class="ev-c br"><svg class="ev-star" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span>
  <p class="ev-intro">عن عائشة رضي الله عنها، قال رسول الله صلى الله عليه وسلم</p>
  <p class="edu-verse">«إنَّ اللهَ يُحِبُّ إذا عَمِلَ أحَدُكُم عَمَلًا أنْ يُتقِنَهُ»</p>
  <p class="ev-ref">رواه الطبراني في الأوسط، وصححه الألباني</p>
</div></section>
'''

EDU_VERSE = '''<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=swap" rel="stylesheet">
<section class="wrap edu-verse-wrap"><div class="ev-frame" lang="ar" dir="rtl">
  <span class="ev-c tl"><svg class="ev-star" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span><span class="ev-c tr"><svg class="ev-star" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span><span class="ev-c bl"><svg class="ev-star" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span><span class="ev-c br"><svg class="ev-star" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2l5 8 9-2-2 9 8 5-8 5 2 9-9-2-5 8-5-8-9 2 2-9-8-5 8-5-2-9 9 2z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg></span>
  <p class="ev-intro">قال الله تعالى</p>
  <p class="edu-verse">﴿يَرْفَعِ اللَّهُ الَّذِينَ آمَنُوا مِنْكُمْ وَالَّذِينَ أُوتُوا الْعِلْمَ دَرَجَاتٍ﴾</p>
  <p class="ev-sadaq">صَدَقَ اللَّهُ الْعَظِيم</p>
  <p class="ev-ref">سورة المجادلة · الآية 11</p>
</div></section>
'''

TP_SECTION_EN = '<section id="turning-point" class="section tp2">\n  <div class="section-heading"><h2>Turning Point.</h2><p class="sub arena-sub">MIT before Mansoura.</p></div>\n  <figure class="tp-wide"><img src="/assets/photos/mit-usaid-logos.jpg" alt="USAID and MIT" loading="lazy"></figure>\n  <div class="drop-host tp-box"><div class="tp-box-head"><h3 class="tp-headline">An MIT scholarship, closed by COVID.</h3><p class="tp-lines">Before Mansoura, I won a scholarship from MIT and USAID to study Energy and Renewable Energy at Ain Shams University. Then COVID came, and the funder cancelled it.</p></div><button class="drop-btn" type="button" aria-haspopup="dialog">More</button><template class="drop-tpl"><div class="chain-text"><p>Before Allah blessed me with studying at Mansoura University, and with everything I achieved there, I had won a scholarship from MIT: the Center of Excellence for Energy, funded by USAID and implemented by the Massachusetts Institute of Technology, to study Energy and Renewable Energy at Ain Shams University.</p><p>Then COVID came, and the funder cancelled the programme and its scholarship. This is the letter the Center sent to the scholarship students.</p><p>In that moment I surrendered my affairs to Allah and asked Him to choose what was best for me. It was the start of an extraordinary journey.</p></div><div class="chain-frames"><figure class="chain-frame"><div class="chain-img"><button class="tp-zoom" type="button" data-cap="The letter: the programme and its scholarship were stopped" title="Tap to enlarge"><img src="/assets/photos/mit-letter.jpg" alt="The letter: the programme and its scholarship were stopped" loading="lazy"><span class="tp-zoom-tip">Tap to enlarge ⤢</span></button></div><figcaption><strong>The letter: the programme and its scholarship were stopped</strong></figcaption></figure></div></template></div>\n</section>'

def education():
    rs = "".join(f'<div class="card campus-stat"><span>{e(s)}</span><strong>{e(t)}</strong></div>' for t, s in RESEARCH)
    body = lantern_quote("en", True) + TP_SECTION_EN + f"""
<section id="degrees" class="section" style="padding-top:2rem">
  <div class="section-heading"><h2>The first was so nice, I had to do it twice.</h2><p class="sub arena-sub">Turning up the heat two degrees higher. (B.Eng &amp; M.Sc)</p></div>
  <div class="degree-grid">
    <article class="card degree">
      <p class="when">2025 – Present</p>
      <h3>MSc in Computer Engineering</h3>
      <span class="label-sm">Mansoura University · Computer Engineering & Control Systems</span>
      <p class="body-copy">Master GPA: <b>3.875 / 4.00 (A-)</b></p>
      <p class="dossier-pull" style="margin-top:1rem">Thesis: Using Large Language Models for PCB Design Generation and Agentic AI in Workflow Automation.</p>
      <figure class="degree-photo"><img src="/assets/photos/msc-transcript-v2.jpg" alt="Master’s grades notification, Mansoura University" loading="lazy"><figcaption>Master’s grades notification, Mansoura University</figcaption></figure>
    </article>
    <article class="card degree">
      <p class="when">2019 – 2024</p>
      <h3>BEng in Electronics & Communications Engineering</h3>
      <span class="label-sm">Mansoura University</span>
      <p class="body-copy">Graduation project: <b>Smart Cattle Monitoring System Using IoT and AI for Heat Detection</b>. Project grade: Excellent.</p>
      <p class="body-copy"><a class="text-link" href="/projects/dg-collar/">Read the DG Collar dossier →</a></p>
          <figure class="degree-photo"><img src="/assets/photos/bsc-graduation.jpg" alt="Graduation day, Faculty of Engineering, Mansoura University" loading="lazy"><figcaption>Graduation day, Faculty of Engineering, Mansoura University</figcaption></figure>
    </article>
  </div>
</section>
"""
    body += f'<section id="campus" class="section">\n  <div class="section-heading"><h2>The part university didn’t grade.</h2></div>\n  <p class="campus-lede body-copy">Outside the lecture hall at Mansoura University, I balled for the faculty basketball team, took 1st place at IEEE Victoris 2.0, and was honoured by the Faculty dean and the Huawei representative at the Huawei ICT Competition.</p>\n  <div class="campus-photos">{slot("Photo slot", "Faculty basketball team", "", "vol-league-team")}{slot("Photo slot", "IEEE Victoris 2.0", "", "ibdaa-mansoura")}{slot("Photo slot", "Honoured by the Faculty dean and the Huawei representative", "", "ammar-huawei-ict-honour")}</div>\n  <div class="campus-stats">\n    <div class="card campus-stat"><span>Faculty basketball</span><strong>3× champions</strong><p>Mansoura University faculty team: 2019, 2021 and 2022.</p></div>\n    <div class="card campus-stat"><span>IEEE Victoris 2.0</span><strong>1st place</strong><p>Plus Victoris Best Design and IoT Best Design (NTRA).</p></div>\n    <div class="card campus-stat"><span>Huawei HCIA-AI V3.0</span><strong>900 / 1000</strong><p>Successfully passed the HCIA-AI V3.0 mock exam.</p></div>\n  </div>\n</section>' + college.BLOCK["en"] + school.BLOCK["en"]
    write("education", page("education", "Education | Ammar Yasser Rakha", body))

def contact():
    redirect("contact", "/#contact")

def not_found():
    body = head("404", "This page shorted out.", 'Try the <a class="text-link" href="/">home page</a> instead.')
    (ROOT / "404.html").write_text(page("404", "Not found | Ammar Yasser Rakha", body), encoding="utf-8")

if __name__ == "__main__":
    home(); about(); experience(); projects(); awards(); education(); contact(); not_found(); hoops_redirects()
    import build_ar
    build_ar.build_all()
    print("built")
