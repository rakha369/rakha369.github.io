"""Arabic (Emirati dialect) version of the site, built under /ar/. Run via: python3 build.py"""
from build import e, bullets, slot, FEATURED, HOME_STACK, lantern_quote, work_quote, write, ROOT, VER, EMAIL, PHONE, PHONE_TEL, LINKEDIN, RAKTECH_LI, RESUME, site_footer, coffee_section, COVERS, gallery

NAV = [("about", "نبذة عنّي"), ("experience", "خبراتي"), ("projects", "مشاريعي"),
       ("awards", "جوايزي"), ("education", "دراستي"), ("contact", "تواصل")]
SUFFIX = " | عمّار بن ياسر"
FONTS = '<link rel="preload" href="/assets/fonts/ibm-plex-sans-arabic-arabic-700-normal.woff2" as="font" type="font/woff2" crossorigin>'

def page(slug, title, body, desc="عمّار بن ياسر: مهندس وباحث ويسوّي منتجات."):
    links = "".join(f'<a href="/ar/{s}/"{" aria-current=page" if slug.split("/")[0] == s else ""}>{n}</a>' for s, n in NAV)
    foot = "".join(f'<a href="/ar/{s}/">{n}</a>' for s, n in NAV)
    en = "/" if slug in ("", "404") else f"/{slug}/"
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#f3f8ff">
<meta name="description" content="{e(desc)}">
<title>{e(title)}</title>
<link rel="alternate" hreflang="en" href="{en}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%230a6f9e'/%3E%3Ctext x='32' y='43' font-family='Arial' font-weight='900' font-size='28' text-anchor='middle' fill='%23171411'%3EAR%3C/text%3E%3C/svg%3E">
{FONTS}
<link rel="stylesheet" href="/assets/styles.css?v={VER}">
</head>
<body>
<div class="shell">
<header class="site-header">
  <div class="site-header-inner">
    <a class="brand-mark" href="/ar/" aria-label="الرئيسية">AR</a>
    <nav aria-label="القائمة الرئيسية">{links}</nav>
    <div class="header-actions">
      <a class="lang-switch" href="{en}" lang="en" hreflang="en">slang</a>
      <a class="resume-link" href="{RESUME}" target="_blank" rel="noopener">السيرة الذاتية</a>
      <button class="nav-toggle" aria-expanded="false" type="button" data-menu="القائمة" data-close="سكّر">القائمة</button>
    </div>
  </div>
</header>
<main>
{body}
</main>
{site_footer("ar", foot, slug == "")}
</div>
<script src="/assets/vendor/gsap.min.js" defer></script>
<script src="/assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="/assets/site.js?v={VER}" defer></script>
</body>
</html>
"""

def head(kicker, h1, lede="", ):
    l = f'<p class="lede">{lede}</p>' if lede else ""
    return f'<section class="page-head"><h1>{h1}</h1>{l}</section>'

def w(slug, title, body, desc=None):
    write("ar/" + slug if slug else "ar", page(slug, title, body, desc) if desc else page(slug, title, body))

# ---------------------------------------------------------------- content
JOBS = [
    dict(w="نوفمبر 2024 – لين الحين", t="مؤسس وشريك مدير", o="RakTech Sports · مدينة نصر، القاهرة · دوام كامل",
         b=["ريادي أعمال ماسك الشغل اليومي والتنظيم: الإدارة المالية، والتسويق، وتجهيز العقود ويّا وكلاء اللاعبين."],
         ph="RakTech Sports", img="ammar-raktech"),
    dict(w="مارس 2022 – أكتوبر 2026", t="Product Owner II", o="NaFees AI · هجين",
         b=["كبرت ويّا NaFees AI من مطوّر أعمال (مارس 2022 – فبراير 2024) لين Product Owner (فبراير 2024 – يناير 2025) وبعدها Product Owner II (يناير 2025 – أكتوبر 2026).",
            "وفي الطريق: المركز الأول في Eduvation Catalyst، وتكريم من عميد كلية الهندسة، وحاضنة أعمال FEPS، والفوز في مسابقة Edafa VC، وبرنامج احتضان EdVentures 2024، وجايزة أفضل شركة ناشئة في التعليم (GESR وExxonMobil)، وهاكاثون Gen AI، وITI Smart Village."],
         ph="Eduvation Catalyst، المركز الأول", img="ammar-nafees-eduvation"),
    dict(w="يونيو 2026", t="محكّم مشاريع تقنية وبزنس", o="مدارس WE للتكنولوجيا التطبيقية · طنطا، مصر",
         b=["قيّمت 100 مشروع لطلاب الصف العاشر والحادي عشر في تطوير البرمجيات والشبكات والـIoT، من ناحية التنفيذ التقني والوظائف والابتكار وقابلية التوسّع.",
            "قيّمت جدوى البزنس ونماذج الـBusiness Model Canvas ويّا جودة الهندسة، وعطيت الفرق ملاحظات تقنية وتجارية يقدرون يطبّقونها."],
         ph="يوم التحكيم في مدارس WE", img="ammar-we-judging-day"),
    dict(w="ديسمبر 2025 – مارس 2026", t="مشارك في حاضنة شركات ناشئة", o="Orange Corners مصر · الدقهلية · هجين",
         b=["خلّصت برنامج احتضان Orange Corners الدقهلية ويّا DG Collar، حل مراقبة الأبقار بالـIoT والذكاء الاصطناعي.",
            "البرنامج كان فيه تدريب ريادة أعمال، وإرشاد، وتطوير نموذج العمل، والتحقق من السوق."],
         ph="Orange Corners مصر", img="ammar-orange-corners"),
    dict(w="مارس 2024 – مايو 2025", t="مطوّر أعمال", o="Dignotix · عن بُعد، مصر",
         b=["طوّرت نموذج العمل وخطة التسويق التجاري لجهاز تحاليل طبية رخيص يجمع الذكاء الاصطناعي وتقنية النانو، ومصمَّم حق المستشفيات اللي مواردها محدودة.",
            "شاركت في خطة العمل اللي خذت المركز الأول عالمياً في مؤتمر Startup Grind Global 2025، بعد تسع جولات تصفية وأكثر من 2,200 فريق."],
         ph="Dignotix في Startup Grind"),
    dict(w="يونيو 2023 – يونيو 2024", t="محكّم إقليمي ومدرّب", o="Intel ISEF · المنصورة، مصر",
         b=["حكّمت مشاريع بحثية لطلاب في مدرسة STEM، ومدارس الدلتا الدولية، ومدارس السلام الخاصة للغات.",
            "درّبت أكثر من 100 طالب عملياً على Scratch وApp Inventor وArduino وPython وتحليل البيانات.",
            "درّستهم أساسيات الإحصاء وتنظيف البيانات وعرضها بالرسوم، عسب يفهمون النتايج ويعرضونها زين."],
         ph="معرض STEM الدقهلية", img="ammar-isef-stem-fair"),
    dict(w="نوفمبر 2022 – مايو 2023", t="مدير تطوير الأعمال", o="Hult Prize Foundation · عقد · هجين",
         b=["من ضمن أفضل 5 عالمياً في مسابقة مديري الحرم الجامعي في Hult Prize.",
            "قدت اللجنة وبنيت أول نسخة من يوم الابتكار والاحتضان، وجمعت فيه سبع من أشهر حاضنات الأعمال في مصر، وساعدت في تجهيز قمة مصر لمشاريع الاستثمار المجتمعي ويّا صندوق رعاية المبتكرين."],
         ph="Hall of Fame في Hult Prize", img="ammar-hult-hall-of-fame"),
]

TRAIN = [
    ("سبتمبر 2023", "متدرّب إدارة مشاريع", "AmCham مصر",
     "تدريب عملي في تخطيط المشاريع، وإدارة المخاطر، وتحليل أصحاب المصلحة، وتطوير البرمجيات، والتصميم المتمحور حول المستخدم، وفوقها الشراكات والتراخيص والتسويق وإدارة الفرق."),
    ("أغسطس – سبتمبر 2023", "متدرّب ذكاء أعمال", "معهد تكنولوجيا المعلومات (ITI)",
     "سوّيت حلول BI كاملة بـSQL وETL وPower BI، وكتبت استعلامات SQL متقدمة وحسّنتها حق التحليل والتقارير."),
    ("أغسطس – سبتمبر 2023", "متدرّب ذكاء اصطناعي", "أكاديمية Huawei ICT مصر",
     "جبت 900 من 1000 في الامتحان التجريبي HCIA-AI V3.0، وتكرّمت من ضمن المتميزين من عميد الكلية وممثل Huawei."),
    ("يوليو – سبتمبر 2023", "متدرّب ذكاء اصطناعي", "Instant Software Solutions",
     "سوّيت مشاريع NLP في ترشيح الأفلام وتحليل المشاعر في تويتر، ويّا شغل على الـRAG والنماذج اللغوية الكبيرة."),
    ("سبتمبر – نوفمبر 2022", "متدرّب علم بيانات", "مركز Orange الرقمي مصر",
     "اختاروني واحد من 60 من بين أكثر من 3,000 متقدّم. طبّقت تعلّم الآلة على حالة زراعية وخذت المركز الثاني في المشروع النهائي."),
    ("يوليو – أغسطس 2022", "متدرّب صيانة هاردوير", "Life Medical Equipment · أبوظبي",
     "درست تشغيل وصيانة أجهزة DVT-2600 وDTS-3000 وأنظمة الكيّ بالترددات الراديوية."),
]

PROJECTS = [
    dict(slug="dg-collar", name="DG Collar", mark="DG", kind="AgriTech · IoT + ذكاء اصطناعي",
         lede="طوق ذكي يتابع صحة الأبقار ونشاطها عسب يكتشف الشبق ويحدد الوقت المناسب للتلقيح.",
         meta=["AgriTech", "قائد الفريق", "مشروع تخرج · 2024", "احتضان في Orange Corners"],
         stack=["IoT", "ذكاء اصطناعي", "هاردوير مدمج", "نموذج عمل"],
         chapters=[
             ("brief", "الفكرة", "شو المشكلة اللي يحلّها.",
              "<p>توقيت تلقيح الأبقار الصح يعتمد إنك تكتشف الشبق في الوقت المناسب. DG Collar يحل هالشي بمتابعة مستمرة لصحة الحيوان ونشاطه واكتشاف الشبق، باستخدام الـIoT والذكاء الاصطناعي.</p>"),
             ("built", "التنفيذ", "شو سوّينا.",
              bullets(["حل مراقبة يتابع صحة الأبقار ونشاطها بشكل مستمر.",
                       "اكتشاف الشبق بالذكاء الاصطناعي فوق بيانات الـIoT.",
                       "مشروع التخرج: <b>نظام ذكي لمراقبة الأبقار باستخدام الـIoT والذكاء الاصطناعي لاكتشاف الشبق</b> في جامعة المنصورة."])),
             ("business", "البزنس", "مب بس سلايد تخرّج.",
              bullets(["جمعنا أكثر من <b>75,000 جنيه مصري</b> تمويل بدون حصص.",
                       "طوّرت نموذج العمل عسب يدعم الجدوى التجارية للتصميم.",
                       "خلّصنا <b>برنامج احتضان Orange Corners الدقهلية</b> (ديسمبر 2025 – مارس 2026): تدريب ريادة أعمال، وإرشاد، وتطوير نموذج العمل، والتحقق من السوق."])),
             ("results", "النتايج", "إثباتات، مب كلام.",
              bullets(["مشروع التخرج خذ تقدير <b>امتياز</b>.",
                       "<b>أفضل مشروع تخرج</b> من نقابة المهندسين المصرية، من بين أكثر من 600 فريق.",
                       "<b>أفضل مُخرَج متكامل</b> من IEEE وNTRA 2024، من بين أكثر من 100 فريق."])),
         ]),
    dict(slug="sheblanga", name="Sheblanga", mark="SH", kind="بيانات فضائية · طاقة شمسية",
         lede="بيانات الإشعاع الشمسي من NASA تحوّلت لخطة طاقة متجددة، وخذت المركز الأول في NASA Space Apps المنصورة 2021.",
         meta=["المركز الأول", "قائد الفريق", "NASA Space Apps المنصورة", "أكتوبر 2021"],
         stack=["بيانات NASA", "تحليل بيانات", "تقارير بالذكاء الاصطناعي", "IoT", "طاقة شمسية"],
         chapters=[
             ("brief", "الفكرة", "وين الشمس تشتغل عنّا؟",
              "<p>Sheblanga استخدم بيانات الإشعاع الشمسي من NASA وتخطيط الطاقة المتجددة عسب يقيّم مدى ملاءمة أي موقع للطاقة الشمسية، ويّا تقارير تحليلية بالذكاء الاصطناعي وتنسيق تقني.</p>"),
             ("ideas", "الأفكار", "شو اقترحنا.",
              bullets(["تتبّع شمسي ذكي.", "شحن طاقة لاسلكي.", "دمج الـIoT والذكاء الاصطناعي."])),
             ("requirements", "المتطلبات", "الأرقام اللي تخلّيه واقعي.",
              "<p>نسّقنا المتطلبات حق ملاءمة الموقع للطاقة الشمسية، والألواح، وسعة البطاريات، والتكلفة التقديرية للنظام.</p>"),
             ("results", "النتيجة", "كيف خلصت.",
              '<p class="dossier-pull">المركز الأول، NASA Space Apps 2021، المنصورة.</p>'),
         ]),
    dict(slug="eureka", name="Eureka", mark="EU", kind="بيانات فضائية · مناخ",
         lede="بيانات حملات NASA الجوية استخدمناها عسب نقرا أنماط المناخ في المنطقة ونلقى مواقع مرشّحة لمحطات الطاقة المتجددة.",
         meta=["مرحلة أفضل المتأهلين", "قائد الفريق", "NASA Space Apps القاهرة", "2022"],
         stack=["بيانات NASA الجوية", "تحليل المناخ", "طاقة متجددة"],
         chapters=[
             ("brief", "الفكرة", "التحدي.",
              "<p>التحدي: <b>Making the Most of NASA's Airborne Data</b>. الفريق حلّل بيانات حملات NASA الجوية عسب يستكشف أنماط المناخ في المنطقة ويحدد مواقع محتملة لمحطات الطاقة المتجددة.</p>"),
             ("team", "الفريق", "خمسة أشخاص، وتسليم واحد.",
              bullets(["قدت فريق من 5 أعضاء.", "نسّقت مقترح المشروع، ومساهمات الفريق، وتسليم الفيديو.", "نسّقت تحليل بيانات الحملات الجوية."])),
             ("results", "النتيجة", "لين وين وصل.",
              '<p class="dossier-pull">وصلنا لمرحلة أفضل المتأهلين في NASA Space Apps القاهرة 2022.</p>'),
         ]),
    dict(slug="nafees-ai", name="NaFees AI", mark="NF", kind="EdTech · ذكاء اصطناعي توليدي",
         lede="شركة ناشئة في التعليم، اسمها قبل كان Anatomy Lab، ودايماً تطلع على منصات التتويج.",
         meta=["EdTech", "شركة ناشئة", "اسمها السابق Anatomy Lab"],
         stack=["ذكاء اصطناعي توليدي", "تعليم"],
         chapters=[
             ("results", "النتايج", "السجل.",
              bullets(["<b>المركز الثاني</b> في مسار الشركات الناشئة، هاكاثون EUI للذكاء الاصطناعي التوليدي في التعليم 2026: واحد من 32 فريق متأهل من بين 228 فريق و1,000 مسجّل.",
                       "<b>أفضل شركة ناشئة في التعليم لسنة 2024</b>."])),
         ]),
    dict(slug="raktech-sports", name="RakTech Sports", mark="RT", kind="SportsTech",
         lede="شركة ناشئة في التكنولوجيا الرياضية خذت المركز الأول في حاضنة وزارة الشباب والرياضة.",
         meta=["SportsTech", "شركة ناشئة"],
         stack=["الأداء الرياضي"],
         chapters=[
             ("results", "النتايج", "السجل.",
              bullets(["<b>المركز الأول</b>، حاضنة وزارة الشباب والرياضة، من بين أكثر من 90 شركة ناشئة."])),
         ]),
    dict(slug="alu-fpga", name="ALU على FPGA", mark="ALU", kind="تصميم رقمي · FPGA",
         lede="وحدة الحساب والمنطق (ALU)، الجزء اللي يسوّي الحسابات والعمليات المنطقية في الكمبيوتر، صمّمناها كفريق على بوردة Digilent Basys 2 FPGA.",
         meta=["مشروع جامعي", "فريق", "سبتمبر 2021"],
         stack=["FPGA", "Digilent Basys 2", "منطق رقمي", "إلكترونيات رقمية"],
         chapters=[
             ("brief", "الفكرة", "من الفكرة للهاردوير.",
              "<p>الـALU هي الوحدة في الكمبيوتر الرقمي اللي تنفّذ العمليات الحسابية والمنطقية. هالمشروع حوّل هالفكرة لتصميم هاردوير على منصة FPGA.</p>"),
             ("built", "التنفيذ", "كيف.",
              bullets(["صمّمناها كفريق على بوردة Digilent Basys 2 FPGA.", "طبّقنا مفاهيم الإلكترونيات الرقمية والمنطق الرقمي من مسار التدريب."])),
         ]),
    dict(slug="solar-distillation", name="تقطير المياه بالطاقة الشمسية", mark="H₂O", kind="طاقة متجددة · مياه",
         lede="استخدام الطاقة الشمسية لتقطير المياه بجهاز محمول: طاقة متجددة، ومعالجة مياه، وهاردوير عملي في مشروع واحد.",
         meta=["Intel ISEF", "2016 – 2018"],
         stack=["طاقة شمسية", "معالجة المياه", "هاردوير"],
         chapters=[
             ("brief", "الفكرة", "من وين بدت.",
              "<p>استكشفت استخدام الطاقة الشمسية في تقطير المياه بجهاز محمول، وربطت الطاقة المتجددة بمعالجة المياه والهندسة العملية للهاردوير.</p>"),
             ("results", "النتيجة", "كيف كان أداه.",
              '<p class="dossier-pull">المركز الأول، Intel ISEF، المسابقة الإقليمية لمحافظة الغربية.</p>'),
         ]),
]

AWARDS = [
    ("1", "مؤتمر Startup Grind Global 2025", "عالمي · Dignotix · شاركت في خطة العمل خلال تسع جولات وأكثر من 2,200 فريق"),
    ("1", "NASA Space Apps 2021، المنصورة", "مسابقة محلية · مشروع Sheblanga"),
    ("1", "Made in Egypt 2024", "مسار البزنس وأفضل Business Model Canvas، من بين أكثر من 400 فريق"),
    ("1", "Eduvation Catalyst 2024", "من بين أكثر من 40 شركة ناشئة في الشرق الأوسط وشمال أفريقيا"),
    ("1", "حاضنة وزارة الشباب والرياضة", "RakTech Sports، من بين أكثر من 90 شركة ناشئة"),
    ("1", "RC Rover", "المؤتمر الوطني الـ38 لعلوم الراديو"),
    ("1", "Intel ISEF", "المسابقة الإقليمية لمحافظة الغربية"),
    ("1", "روبوت Momentum لتنظيف المياه", "دعمت الفريق الفايز في مسابقة Dassault Systèmes العالمية 2021، وDragon Summit Camp 2021، والنسخة الخاصة الـ14 من UGRF"),
    ("1", "إبداع، جامعة المنصورة", "مسار ريادة الأعمال"),
    ("1", "كرة السلة، جامعة المنصورة", "فريق الكلية · 2019 و2021 و2022"),
    ("2", "هاكاثون EUI للذكاء الاصطناعي التوليدي في التعليم 2026", "مسار الشركات الناشئة · NaFees AI · 32 متأهل من 228 فريق"),
    ("2", "مركز Orange الرقمي مصر", "مشروع تدريب تعلّم الآلة النهائي، حالة زراعية · 2022"),
    ("r", "ضمن أفضل 10 متأهلين", "تحدي مصر للذكاء الاصطناعي والـIoT 2024"),
    ("r", "ضمن أفضل خمسة عالمياً", "Hult Prize 2022 · جائزة Campus Director"),
    ("r", "أفضل مشروع تخرج", "نقابة المهندسين المصرية، من بين أكثر من 600 فريق"),
    ("r", "أفضل مُخرَج متكامل", "IEEE وNTRA 2024، من بين أكثر من 100 فريق"),
    ("r", "أفضل شركة ناشئة في التعليم 2024", "NaFees AI"),
]

STACK = [
    ("إلكترونيات وهاردوير", ["إلكترونيات رقمية", "تصميم PCB", "IoT", "Arduino", "FPGA", "أنظمة الطاقة المتجددة"]),
    ("ذكاء اصطناعي وبيانات", ["ذكاء اصطناعي", "تعلّم الآلة", "تعلّم عميق", "NLP", "LLMs", "Agentic AI", "RAG", "Python", "SQL", "ETL", "Power BI", "تحليل البيانات"]),
    ("منتج ومشاريع", ["تطوير المنتجات", "تخطيط المشاريع", "إدارة المخاطر", "تطوير نماذج الأعمال"]),
]

RESEARCH = [("التوائم الرقمية", "اهتمام"), ("Agentic AI", "اهتمام · الرسالة"), ("الإدارة الذكية للطاقة", "اهتمام"),
            ("الشبكات الذكية", "اهتمام"), ("مراكز البيانات", "اهتمام"), ("البنية التحتية الذكية", "اهتمام")]

# ---------------------------------------------------------------- pages
def project_card(p):
    return (f'<a class="card project-card{" is-featured" if p["slug"] in FEATURED else ""}" href="/ar/projects/{p["slug"]}/"><span class="project-mark">{e(p["mark"])}</span>'
            f'<span class="kind">{e(p["kind"])}</span><h3>{e(p["name"])}</h3><p>{e(p["lede"])}</p><span class="cta">افتح الملف ←</span></a>')

def home_sections():
    tl = "".join(f"""<article class="card timeline-item">
  <div><p class="when">{e(j['w'])}</p><h3>{e(j['t'])}</h3><span class="org">{e(j['o'])}</span></div>
  <p class="desc">{e(" ".join(j["b"]))}</p>
  {slot("مكان صورة", j['ph'], "timeline-photo", j.get('img'))}
</article>""" for j in JOBS)
    cards = "".join(project_card(p) for p in PROJECTS)
    chips = "".join(f"<span>{e(x)}</span>" for x in HOME_STACK)
    return f"""
<section id="about" class="section intro-section">
  <div><h2>من 9 لـ 5 على الساعة.<br>وكذا أدفع الفواتير.</h2></div>
  <div class="intro-grid body-copy">
    <p>تخرّجت من كلية الهندسة في جامعة المنصورة، قسم هندسة الإلكترونيات والاتصالات، دفعة 2024، وبعدها دخلت برنامج الماجستير في هندسة الحاسبات والتحكم الآلي. بالنهار أنا Managing Partner في <a class="co-link" href="{RAKTECH_LI}" target="_blank" rel="noopener">RakTech Sports</a>، وريادي أعمال ماسك الشغل اليومي والتنظيم: الإدارة المالية، والتسويق، وتجهيز العقود ويّا وكلاء اللاعبين.</p>
    <p>وبالليل أدرّس طلاب الجامعة دروس خصوصية في التفاضل والتكامل والرياضيات البحتة. الفكرة بسيطة: جدّي في الشغل، ومب جدّي أبد في إني أسوّي البرمجة أفخم من متغيّر اسمه واضح وكود يشتغل.</p>
  </div>
</section>

<section id="work" class="section">
  <div class="section-heading"><h2>رحلة شغلي.</h2><p class="sub arena-sub">حِرَف تعلّمتها من الميادين.</p></div>
  <div class="timeline">{tl}</div>
</section>
<section class="section" style="padding-top:0">
  <div class="feature-grid">
    <div class="feature-copy">
      <h2>تدريبي في الهاردوير كان في أبوظبي.</h2>
      <p class="body-copy">من يوليو لين أغسطس 2022 في Life Medical Equipment. تعلّمت كيف الأجهزة الطبية الحقيقية تشتغل وتنصان، مب نسخة البروشور.</p>
      <p class="body-copy">درست تشغيل وصيانة أجهزة DVT-2600 وDTS-3000 وأنظمة الكيّ بالترددات الراديوية، واشتغلت ويّا زملاء وعملاء من الإمارات والهند والفلبين.</p>
    </div>
    <div class="feature-photos">{slot("مكان صورة", "أبوظبي، 2022")}{slot("مكان صورة", "ويّا الأجهزة")}</div>
  </div>
  <div class="quote-card">
    <span class="quote-flag">اقرا هذا أول</span>
    <button class="quote-toggle" type="button" aria-expanded="false">
      <h3>المركز الأول عالمياً في Startup Grind 2025.</h3>
      <span class="quote-meta">Dignotix · مطوّر أعمال</span>
      <span class="quote-cta" data-open="افتحها واقرا ←" data-close="سكّرها ↑">افتحها واقرا ←</span>
    </button>
    <div class="quote-panel"><div><div class="inner">
      <p>Dignotix تقنية صحية تعتمد على الذكاء الاصطناعي: جهاز تحاليل طبية رخيص يجمع الذكاء الاصطناعي وتقنية النانو، وموجّه للمستشفيات اللي مواردها محدودة.</p>
      <p>طوّرت نموذج العمل وخطة التسويق التجاري، وشاركت في خطة العمل اللي خذت المركز الأول عالمياً في مؤتمر Startup Grind Global 2025، بعد تسع جولات تصفية فيها أكثر من 2,200 فريق.</p>
    </div></div></div>
  </div>
  <div class="hero-actions"><a class="secondary-action" href="/ar/experience/">كل خبراتي وتدريباتي ←</a></div>
</section>

<section id="projects" class="section">
  <div class="section-heading"><h2>مشاريعي الخاصة، وأبحاثي، والشركات الناشئة اللي طلعت منها.</h2></div>
  <div class="project-grid">{cards}</div>
</section>

<section id="stack" class="wrap">
  <div class="card stack-section">
    <div><h2 class="stack-title">الأدوات اللي أستخدمها يوم المشكلة ترفض تنحل.</h2></div>
    <div class="stack-list" dir="ltr">{chips}</div>
  </div>
</section>

<section id="campus" class="section">
  <div class="section-heading"><h2>الجزء اللي الجامعة ما حطّت عليه درجات.</h2></div>
  <p class="campus-lede body-copy">في جامعة المنصورة لعبت ويّا فريق كرة السلة حق الكلية، وشاركت في مسار ريادة الأعمال في إبداع، وخذت جايزة Campus Director من Hult Prize.</p>
  <div class="campus-photos">{slot("مكان صورة", "فريق كرة السلة حق الكلية")}{slot("مكان صورة", "إبداع، جامعة المنصورة")}{slot("مكان صورة", "Hult Prize، جامعة المنصورة", "", "ammar-hult-innovation-day")}</div>
  <div class="campus-stats">
    <div class="card campus-stat"><span>كرة السلة في الكلية</span><strong>بطل 3 مرات</strong><p>فريق الكلية في جامعة المنصورة: 2019 و2021 و2022.</p></div>
    <div class="card campus-stat"><span>إبداع، جامعة المنصورة</span><strong>المركز الأول</strong><p>مسار ريادة الأعمال.</p></div>
    <div class="card campus-stat"><span>Hult Prize 2022</span><strong>من أفضل 5 عالمياً</strong><p>وفوقها جايزة Campus Director.</p></div>
  </div>
</section>

<section id="life" class="section">
  <div class="section-heading"><h2>فيديوهات، وتدريس، وملعب كرة سلة.</h2></div>
  <div class="life-grid">
    <article class="card life-card"><span class="label-sm">صناعة فيديوهات</span><h3>أسوّي فيديوهات.</h3>{slot("مكان صورة", "ضيف في بودكاست MEGast", "", "ammar-megast-podcast")}</article>
    <article class="card life-card"><span class="label-sm">التدريس</span><h3>+100 طالب والعدد يزيد.</h3><p>Scratch وApp Inventor وArduino وPython وتحليل البيانات.</p>{slot("مكان صورة", "عرض في مركز Orange الرقمي", "", "gallery-20")}</article>
    <article class="card life-card"><span class="label-sm">كرة السلة</span><h3>ثلاث بطولات ويّا الكلية.</h3><p>ويّا فريق الكلية في جامعة المنصورة.</p>{slot("مكان صورة", "في الملعب")}</article>
  </div>
</section>

{gallery("ar")}

<section class="wrap">
  <div class="card character-section">
    {slot("مكان صورة", "عمّار بن ياسر", "", "ammar-portrait")}
    <div>
      <h2 class="stack-title">كيف أشتغل صدق.</h2>
      <div class="principles">
        <p>الفضول أول، وحل المشاكل وراه على طول.</p>
        <p>أشوف أبعد من المهمة اللي قدامي عسب أفهم كيف يشتغل النظام كامل.</p>
        <p>مجال جديد؟ أتعلّمه بسرعة وأدوّر على التحدي العملي فيه.</p>
        <p>إذا مب شغّال وتكلفته مب معقولة، يعني بعده ما خلص.</p>
        <p>الشغل التقني لازم يطلع بنتيجة لها معنى وقيمة حقيقية للبزنس.</p>
      </div>
    </div>
  </div>
</section>
"""

def home():
    tabs = [
        ("about", "نبذة عنّي", "منو أنا، وكيف أشتغل، والأدوات اللي أعتمد عليها."),
        ("experience", "خبراتي", "تحكيم، واحتضان، وتطوير أعمال، وتدريس، وست تدريبات."),
        ("projects", "مشاريعي", "سبع ملفات مشاريع، من طوق الأبقار لين الـFPGA."),
        ("awards", "جوايزي", "رفّ الكؤوس، مرتّب: أول، وثاني، والباقي."),
        ("education", "دراستي", "شهادتين من جامعة المنصورة، ورسالة عن الـLLMs والـPCB، واهتماماتي البحثية."),
        ("contact", "تواصل", "إيميل، وتيليفون، ولينكدإن. ساكن في دبي وعندي فيزا إماراتية سارية."),
    ]
    tabcards = "".join(f'<a class="card tab-card" href="/ar/{s}/"><h3>{n}</h3><p>{d}</p><span class="cta">افتح {n} ←</span></a>' for s, n, d in tabs)
    feat = "".join(project_card(p) for p in PROJECTS[:4])
    body = f"""<section class="hero-section">
  <div class="hero-copy">
    <p class="hero-role">مهندس ورائد أعمال مصري. مقيم في الإمارات.</p>
    <h1>أبني الحلول وأنا أسأل «كيف؟» و«ليش؟»</h1>
    <p class="hero-lede">أحياناً تصير مشاريع جانبية، أو دروس تشكّل شخصيتي. بس دايماً تنتهي بأشياء ما تخيّلت يوم إني بسوّيها. وفي كل هذا، أسأل الله شي واحد: البركة في حياتي وحق أهلي، فبكون ممنون لو تدعي لوالديّ.</p>
    <p class="dua-verse">﴿رَّبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا﴾</p>
    <div class="hero-actions"><a class="primary-action" href="#work">شوف شغلي</a><a class="secondary-action" href="{RESUME}" target="_blank" rel="noopener">السيرة الذاتية</a></div>
  </div>
  <div class="hero-card">
    <img class="hero-photo" src="/assets/ammar.jpg" alt="صورة عمّار بن ياسر" width="900" height="1350">
    <div class="status-note"><span>الحالة الحين</span><strong>مهندس برمجيات. أدوّر أترك بصمات استثنائية في العالم اللي حولي.</strong></div>
  </div>
</section>
""" + home_sections() + coffee_section("ar", False)
    w("", "عمّار بن ياسر | مهندس", body)

def about():
    stack = "".join(f'<div><h3>{e(g)}</h3><div class="stack-list">{"".join(f"<span>{e(x)}</span>" for x in xs)}</div></div>' for g, xs in STACK)
    h2s = 'style="font-size:clamp(2rem,3.6vw,3.2rem);line-height:1.25;font-weight:400"'
    body = head("نبذة عنّي", "هاردوير بالدراسة، ذكاء اصطناعي بالرسالة، وبزنس بالعادة.",
                "مهندس إلكترونيات واتصالات (بكالوريوس) وباحث ماجستير في هندسة الحاسبات، أربط الهندسة والبحث التطبيقي باحتياجات البزنس الحقيقية.") + f"""
<section class="section intro-section">
  <div><h2>الدوائر أول، بعدين الموديل، وبعدين دراسة الجدوى.</h2></div>
  <div class="intro-grid body-copy">
    <p>عندي أكثر من 3 سنين خبرة عملية في مشاريع تطوير المنتجات. مشاريعي تغطي الـIoT، والذكاء الاصطناعي، وتعلّم الآلة، وتصميم الهاردوير الرقمي على الـFPGA، وتحليل البيانات بـSQL وPower BI، ومنها مشاريع في NASA Space Apps.</p>
    <p>يوم اشتغلت على منتجات في AgriTech وSportsTech وEdTech، تعلّمت أفهم أي مجال جديد بسرعة، وأحدد التحديات العملية فيه، وأحوّل الأفكار الهندسية لحلول تشتغل وتكلفتها معقولة.</p>
    <p>اللي يحرّكني الفضول وحب حل المشاكل، ودايماً أشوف أبعد من المهمة اللي قدامي عسب أفهم كيف يشتغل النظام كامل. الهدف دايماً أداء أحسن للنظام، وكفاءة تشغيلية وإنتاجية أعلى، وشغل تقني يطلع منه قيمة حقيقية للبزنس.</p>
  </div>
</section>
<section class="stats-section wrap" style="padding-top:0">
  <div class="card stat-card"><div class="stat-card-copy"><strong>3 مجالات</strong><span>منتجات في AgriTech وSportsTech وEdTech</span></div><div class="stat-card-foot">التنوّع</div></div>
  <div class="card stat-card"><div class="stat-card-copy"><strong>+100 طالب</strong><span>درّبتهم على Scratch وApp Inventor وArduino وPython وتحليل البيانات</span></div><div class="stat-card-foot">التدريس</div></div>
  <div class="card stat-card"><div class="stat-card-copy"><strong>لغتين</strong><span>العربي (اللغة الأم) والإنجليزي (B2)</span></div><div class="stat-card-foot">اللغات</div></div>
</section>
<section class="wrap">
  <div class="card stack-section">
    <div><h2 {h2s}>الأدوات اللي أستخدمها يوم المشكلة ترفض تنحل.</h2></div>
    <div class="stack-groups">{stack}</div>
  </div>
  <div class="card character-section">
    {slot("مكان صورة", "عمّار بن ياسر", "", "ammar-portrait")}
    <div>
      <h2 {h2s}>كيف أشتغل صدق.</h2>
      <div class="principles">
        <p>الفضول أول، وحل المشاكل وراه على طول.</p>
        <p>أشوف أبعد من المهمة اللي قدامي عسب أفهم كيف يشتغل النظام كامل.</p>
        <p>مجال جديد؟ أتعلّمه بسرعة وأدوّر على التحدي العملي فيه.</p>
        <p>إذا مب شغّال وتكلفته مب معقولة، يعني بعده ما خلص.</p>
        <p>الشغل التقني لازم يطلع بنتيجة لها معنى وقيمة حقيقية للبزنس.</p>
      </div>
    </div>
  </div>
</section>"""
    w("about", "نبذة عنّي" + SUFFIX, body)

def experience():
    tl = "".join(f"""<article class="card timeline-item">
  <div><p class="when">{e(j['w'])}</p><h3>{e(j['t'])}</h3><span class="org">{e(j['o'])}</span></div>
  <p class="desc">{e(" ".join(j["b"]))}</p>
  {slot("مكان صورة", j['ph'], "timeline-photo", j.get('img'))}
</article>""" for j in JOBS)
    tr = "".join(f'<div class="card train-card"><span class="when">{e(a)}</span><h3>{e(t)}</h3><span class="label-sm">{e(o)}</span><p>{e(d)}</p></div>' for a, t, o, d in TRAIN)
    body = head("خبراتي", "شو أسوّي يوم حد معتمد عليّ.",
                "تحكيم، واحتضان مشاريع، وتطوير أعمال، وتدريس، وفوقهم ست تدريبات خلّت 2023 سنة زحمة وايد.") + work_quote("ar") + f"""
<section class="section" style="padding-top:2rem"><div class="timeline">{tl}</div></section>
<section class="section">
  <div class="feature-grid">
    <div class="feature-copy">
      <h2>تدريبي في الهاردوير كان في أبوظبي.</h2>
      <p class="body-copy">من يوليو لين أغسطس 2022 في Life Medical Equipment. تعلّمت كيف الأجهزة الطبية الحقيقية تشتغل وتنصان، مب نسخة البروشور.</p>
      <p class="body-copy">درست تشغيل وصيانة أجهزة DVT-2600 وDTS-3000 وأنظمة الكيّ بالترددات الراديوية، واشتغلت ويّا زملاء وعملاء من الإمارات والهند والفلبين.</p>
    </div>
    <div class="feature-photos">{slot("مكان صورة", "أبوظبي، 2022")}{slot("مكان صورة", "ويّا الأجهزة")}</div>
  </div>
  <div class="quote-card">
    <span class="quote-flag">اقرا هذا أول</span>
    <button class="quote-toggle" type="button" aria-expanded="false">
      <h3>المركز الأول عالمياً في Startup Grind 2025.</h3>
      <span class="quote-meta">Dignotix · مطوّر أعمال</span>
      <span class="quote-cta" data-open="افتحها واقرا ←" data-close="سكّرها ↑">افتحها واقرا ←</span>
    </button>
    <div class="quote-panel"><div><div class="inner">
      <p>Dignotix تقنية صحية تعتمد على الذكاء الاصطناعي: جهاز تحاليل طبية رخيص يجمع الذكاء الاصطناعي وتقنية النانو، وموجّه للمستشفيات اللي مواردها محدودة.</p>
      <p>طوّرت نموذج العمل وخطة التسويق التجاري، وشاركت في خطة العمل اللي خذت المركز الأول عالمياً في مؤتمر Startup Grind Global 2025، بعد تسع جولات تصفية فيها أكثر من 2,200 فريق.</p>
    </div></div></div>
  </div>
</section>
<section class="section">
  <div class="section-heading"><h2>ست شارات متدرّب… و2023 كانت مليانة.</h2></div>
  <div class="train-grid">{tr}</div>
</section>"""
    w("experience", "خبراتي" + SUFFIX, body)

def projects():
    cards = "".join(project_card(p) for p in PROJECTS)
    body = head("مشاريعي", "هندسة، وبحث، والشركات الناشئة اللي طلعت منهم.",
                "كل كرت يفتح ملف كامل: الفكرة، وشو انبنى، والنتايج.") + f"""
<section class="section" style="padding-top:2rem"><div class="project-grid">{cards}</div></section>"""
    w("projects", "مشاريعي" + SUFFIX, body)
    n = len(PROJECTS)
    for i, p in enumerate(PROJECTS):
        rail = "".join(f'<a href="#{cid}"><span>{k+1:02d}</span>{e(lab)}</a>' for k, (cid, lab, *_r) in enumerate(p["chapters"]))
        ch = "".join(f'<section class="dossier-chapter" id="{cid}"><p class="dossier-chapter-label">{k+1:02d} · {e(lab)}</p><h2>{e(h)}</h2>{html}</section>'
                     for k, (cid, lab, h, html) in enumerate(p["chapters"]))
        prev = PROJECTS[i-1] if i > 0 else None
        nxt = PROJECTS[i+1] if i < n-1 else None
        pl = f'<a class="dossier-pager-link" href="/ar/projects/{prev["slug"]}/"><span>→ السابق</span><strong>{e(prev["name"])}</strong></a>' if prev else '<span class="empty"></span>'
        nl = f'<a class="dossier-pager-link next" href="/ar/projects/{nxt["slug"]}/"><span>التالي ←</span><strong>{e(nxt["name"])}</strong></a>' if nxt else '<span class="empty"></span>'
        body = f"""<article class="dossier">
  <p class="crumbs"><a href="/ar/projects/">مشاريعي</a> / {e(p['name'])}</p>
  <header class="dossier-masthead">
    <div class="dossier-masthead-copy">
      <p class="dossier-index">ملف {i+1:02d} / {n:02d}</p>
      <h1>{e(p['name'])}</h1>
      <p class="dossier-lede">{e(p['lede'])}</p>
      <div class="dossier-meta">{"".join(f"<span>{e(m)}</span>" for m in p['meta'])}</div>
      <div class="dossier-stack">{"".join(f"<span>{e(s)}</span>" for s in p['stack'])}</div>
    </div>
    <div class="dossier-cover">{slot("مكان صورة الغلاف", p['name'], "", COVERS.get(p['slug']))}</div>
  </header>
  <div class="dossier-body">
    <nav class="dossier-rail" aria-label="فصول الملف">{rail}</nav>
    <div class="dossier-chapters">{ch}</div>
  </div>
  <nav class="dossier-pager" aria-label="مشاريع ثانية">{pl}<a class="dossier-pager-home" href="/ar/projects/">كل المشاريع</a>{nl}</nav>
</article>"""
        w(f"projects/{p['slug']}", p["name"] + SUFFIX, body, p["lede"])

def awards():
    medal = {"1": ("", "أول"), "2": (" silver", "ثاني"), "r": (" star", "★")}
    cards = "".join(f'<div class="card award" data-k="{k}"><span class="medal{medal[k][0]}">{medal[k][1]}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for k, t, d in AWARDS)
    c1 = sum(1 for a in AWARDS if a[0] == "1"); c2 = sum(1 for a in AWARDS if a[0] == "2"); cr = sum(1 for a in AWARDS if a[0] == "r")
    body = head("الجوايز والتكريمات", "رفّ الكؤوس… احتاج تدعيم.",
                "مسابقات، وهاكاثونات، وحاضنات، وملعب باسكت، ومرتّبة عسب تقدر تفلترها.") + f"""
<section class="section" style="padding-top:2rem">
  <div class="campus-stats">
    <div class="card campus-stat"><span>المراكز الأولى</span><strong>{c1}</strong><p>من NASA Space Apps وIntel ISEF لين Startup Grind Global.</p></div>
    <div class="card campus-stat"><span>المراكز الثانية</span><strong>{c2}</strong><p>هاكاثون EUI للذكاء الاصطناعي التوليدي ومركز Orange الرقمي.</p></div>
    <div class="card campus-stat"><span>متأهل وتكريمات</span><strong>{cr}</strong><p>ضمن أفضل خمسة عالمياً في Hult Prize، وأفضل مشروع تخرج، وغيرها.</p></div>
  </div>
  <div class="filters" role="group" aria-label="فلترة الجوايز">
    <button type="button" data-f="all" aria-pressed="true">الكل</button>
    <button type="button" data-f="1" aria-pressed="false">المركز الأول</button>
    <button type="button" data-f="2" aria-pressed="false">المركز الثاني</button>
    <button type="button" data-f="r" aria-pressed="false">متأهل وتكريمات</button>
  </div>
  <div class="award-grid">{cards}</div>
</section>"""
    w("awards", "جوايزي" + SUFFIX, body)

def education():
    rs = "".join(f'<div class="card campus-stat"><span>{e(s)}</span><strong>{e(t)}</strong></div>' for t, s in RESEARCH)
    body = head("الدراسة والبحث", "شهادتين من المنصورة، ورسالة ما أقدر أوقف سوالف عنها.") + lantern_quote("ar") + f"""
<section class="section" style="padding-top:2rem">
  <div class="degree-grid">
    <article class="card degree">
      <p class="when">2025 – الحين</p>
      <h3>ماجستير هندسة الحاسبات</h3>
      <span class="label-sm">جامعة المنصورة · قسم هندسة الحاسبات والتحكم الآلي</span>
      <p class="body-copy">معدّل الماجستير: <b>3.875 / 4.00 (A-)</b></p>
      <p class="dossier-pull" style="margin-top:1rem">الرسالة: استخدام النماذج اللغوية الكبيرة في توليد تصاميم الـPCB، والـAgentic AI في أتمتة سير العمل.</p>
    </article>
    <article class="card degree">
      <p class="when">2019 – 2024</p>
      <h3>بكالوريوس هندسة الإلكترونيات والاتصالات</h3>
      <span class="label-sm">جامعة المنصورة</span>
      <p class="body-copy">مشروع التخرج: <b>نظام ذكي لمراقبة الأبقار باستخدام الـIoT والذكاء الاصطناعي لاكتشاف الشبق</b>. التقدير: امتياز.</p>
      <p class="body-copy"><a class="text-link" href="/ar/projects/dg-collar/">اقرا ملف DG Collar ←</a></p>
    </article>
  </div>
</section>
<section class="section">
  <div class="section-heading"><h2>وين يروح بالي يوم محد معطيني مهمة.</h2></div>
  <div class="campus-stats">{rs}</div>
</section>"""
    w("education", "دراستي" + SUFFIX, body)

def contact():
    w("contact", "تواصل" + SUFFIX, coffee_section("ar", True))

def not_found():
    body = head("404", "هالصفحة احترقت.", 'جرّب <a class="text-link" href="/ar/">الصفحة الرئيسية</a>.')
    write("ar/404", page("404", "مب موجودة" + SUFFIX, body))

def build_all():
    home(); about(); experience(); projects(); awards(); education(); contact(); not_found()
