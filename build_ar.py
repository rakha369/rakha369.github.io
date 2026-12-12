"""Arabic (Emirati dialect) version of the site, built under /ar/. Run via: python3 build.py"""
from build import e, bullets, slot, FEATURED, HOME_STACK, lantern_quote, work_quote, write, ROOT, VER, EMAIL, PHONE, PHONE_TEL, LINKEDIN, RAKTECH_LI, RESUME, site_footer, coffee_section, COVERS, COVER_CONTAIN, gallery, mark_html, photo_wall, modes_section, EDU_VERSE, WORK_HADITH, story_media
import dg_story
import actvex_story
import nafees_story
import volunteer
import school
import college
STORIES = {"dg-collar": dg_story, "nafees-ai": nafees_story}

NAV = [("about", "نبذة عنّي"), ("education", "دراستي"), ("experience", "خبراتي"),
       ("contact", "تواصل")]
SUFFIX = " | عمّار بن ياسر"
FONTS = '<link rel="preload" href="/assets/fonts/ibm-plex-sans-arabic-arabic-700-normal.woff2" as="font" type="font/woff2" crossorigin>'

def page(slug, title, body, desc="عمّار بن ياسر: مهندس وباحث ويسوّي منتجات."):
    links = "".join(f'<a href="/ar/{s}/"{" aria-current=page" if slug.split("/")[0] == s or (s == "experience" and slug.startswith("projects")) else ""}>{n}</a>' for s, n in NAV)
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
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%A7%91%E2%80%8D%F0%9F%9A%80%3C/text%3E%3C/svg%3E">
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
    dict(w="أكتوبر 2026 – لين الحين", t="محاضر رياضيات خصوصي أونلاين", o="عمل حر · أونلاين",
         b=["من شهرين وأنا أدرّس طلاب الجامعة دروس خصوصية أونلاين: التفاضل والتكامل (Math 1)، بنوتس أكتبها بنفسي."],
         ph="نوتس Math 1، الجزء الأول", img="math1-cover"),
    dict(w="نوفمبر 2024 – لين الحين", t="مؤسس وشريك مدير", o="RakTech Sports · مدينة نصر، القاهرة · دوام كامل",
         b=["ريادي أعمال ماسك الشغل اليومي والتنظيم: الإدارة المالية، والتسويق، وتجهيز العقود ويّا وكلاء اللاعبين."],
         ph="RakTech Sports", img="ammar-raktech-founders"),
    dict(w="Startup Power · الموسم الثالث", t="مطوّر أعمال", o="Actvex",
         b=["باسم شركة Actvex، فزنا في مسابقة أحمد أبو هشيمة لريادة الأعمال Startup Power، واحدة من أقوى المسابقات في مصر، واللي نسبة الفوز فيها ما تتعدى 1% من الشركات المتقدمة."],
         ph="تكريم من أحمد أبو هشيمة، Startup Power الموسم الثالث", img="actvex-abuhashima"),
    dict(w="مارس 2022 – أكتوبر 2026", t="مالك المنتج II", o="NaFees AI · هجين",
         b=["كبرت ويّا NaFees AI من مطوّر أعمال (مارس 2022 – فبراير 2024) لين مالك المنتج (فبراير 2024 – يناير 2025) وبعدها مالك المنتج II (يناير 2025 – أكتوبر 2026).",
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
     "واحد من 60 متدرّب انقبلوا في برنامج Orange Digital Center (ODC) من بين أكثر من 3,000 متقدّم. طبّقت تعلّم الآلة على حالة زراعية وخذت المركز الثاني في المشروع النهائي."),
    ("يوليو – أغسطس 2022", "متدرّب صيانة هاردوير", "Life Medical Equipment · أبوظبي",
     "درست تشغيل وصيانة أجهزة DVT-2600 وDTS-3000 وأنظمة الكيّ بالترددات الراديوية."),
]

PROJECTS = [
    dict(slug="raktech-sports", name="RakTech Sports", mark="RT", kind="تحليل الأداء الرياضي",
         lede="تحليل أداء وفيديو للأندية واللاعبين: تحليل المباريات، وتقارير الاستكشاف، وفيديوهات أبرز لقطات اللاعبين.",
         meta=["SportsTech", "شركة ناشئة"],
         stack=["الأداء الرياضي"],
         chapters=[
             ("results", "النتايج", "السجل.",
              bullets(["<b>المركز الأول</b>، حاضنة وزارة الشباب والرياضة، من بين أكثر من 90 شركة ناشئة."])),
         ]),
    dict(slug="nafees-ai", name="NaFees AI", mark="NF", kind="ذكاء اصطناعي للتعليم",
         lede="نموذج لغوي طبي (LLM) يساعد الطلاب. بدا باسم Anatomy Lab، لتدريب طلاب الطب على الجراحة بالواقع الافتراضي.",
         meta=["EdTech", "شركة ناشئة", "اسمها السابق Anatomy Lab"],
         stack=["ذكاء اصطناعي توليدي", "تعليم"],
         chapters=[
             ("results", "النتايج", "السجل.",
              bullets(["<b>المركز الثاني</b> في مسار الشركات الناشئة، هاكاثون EUI للذكاء الاصطناعي التوليدي في التعليم 2026: واحد من 32 فريق متأهل من بين 228 فريق و1,000 مسجّل.",
                       "<b>أفضل شركة ناشئة في التعليم لسنة 2024</b>."])),
         ]),
    dict(slug="dg-collar", name="DG Collar", mark="DG", kind="طوق ذكي للأبقار",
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
    dict(slug="sheblanga", name="Sheblanga", mark="SH", kind="تطبيق تتبّع شمسي",
         lede="نظام تتبّع شمسي ويّا تطبيق موبايل: تدخل موقعك ويقولك إذا الطاقة الشمسية تناسبه، وشدّة الإشعاع، وكم لوح تحتاج، وسعة البطاريات، والتكلفة التقريبية للتركيب.",
         meta=["المركز الأول", "قائد الفريق", "NASA Space Apps المنصورة", "أكتوبر 2021"],
         stack=["تتبّع شمسي", "ميكروكنترولر + حسّاسات", "تطبيق موبايل", "GPS + بيانات NASA POWER", "IoT", "طاقة لاسلكية"],
         chapters=[
             ("brief", "الفكرة", "هي حقّنا.",
              '<div class="dossier-figs n1"><figure><img src="/assets/photos/sheb-banner.jpg" alt="Sheblangaa: شمسنا… وحدتنا…" loading="lazy"><figcaption>Sheblangaa: شمسنا… وحدتنا…</figcaption></figure></div>'
              "<p>Sheblangaa معناها “She Belongs To Us”، يعني “هي حقّنا”، و“هي” هنا الشمس. ورقم 369 تحية لنيكولا تسلا وحلمه إنه ينقل الطاقة لمسافات بعيدة، وإحنا نلحق هالحلم بالـIoT والذكاء الاصطناعي والثورة الصناعية الرابعة.</p>"
              "<p>المشروع يجمع خوارزميات سوفتوير ويّا هاردوير: نظام تتبّع شمسي آمن مربوط بميكروكنترولر وحسّاسات ووحدة تحكّم، وكله تتابعه من تطبيق موبايل، ومبني على فكرة نقل الطاقة لاسلكياً. الهدف إنّا نساعد العالم يحلّ مشكلة الطاقة بمصادر متجددة، خصوصاً في أفريقيا اللي وايد من صناعتها معتمدة على الشمس.</p>"),
             ("who", "لمنو", "أربع أنواع مستخدمين.",
              bullets(["<b>الحكومات وقطاع توليد الكهرباء العام</b>: يطلعون بأقصى فايدة من محطات الطاقة الشمسية، بخوارزميات GPS والتاريخ والوقت.",
                       "<b>شركات الطاقة المتجددة</b>: يتابعون الاستهلاك والطقس وحالة النظام بالرسوم البيانية.",
                       "<b>الناس العاديين في البيت</b>: تتابع استهلاكك وترشّده من التطبيق، سواء كنت في البيت أو برّا.",
                       "<b>الجيولوجيين والباحثين</b>: يعرفون إذا المنطقة تصلح لتوليد الطاقة الشمسية، وياخذون بيانات إشعاع جيوفيزيائية لدراساتهم."])),
             ("how", "كيف يشتغل", "تبدأ من موقعك.",
              "<p><b>ما عندك نظام شمسي للحين؟</b> التطبيق يحدد موقعك بالـGPS، ويسحب البيانات عن طريق الـAPIs، ويقولك:</p>"
              + bullets(["إذا الطاقة الشمسية تستاهل في موقعك.", "شدّة الإشعاع.", "كم لوح تحتاج.", "التكلفة التقريبية للتركيب.", "سعة البطاريات اللي تحتاجها."])
              + "<p><b>عندك نظام؟</b> تتابع استهلاكك والطقس وحالة النظام برسوم ومخططات. تختار التتبّع بمحور واحد أو محورين، سلبي أو نشط، والتطبيق يمشي ويّا استخدامك.</p>"
              + '<div class="dossier-figs n2"><figure><img src="/assets/photos/sheb-dual-axis.jpg" alt="تتبّع بمحور واحد ومحورين" loading="lazy"><figcaption>تتبّع بمحور واحد ومحورين</figcaption></figure><figure><img src="/assets/photos/sheb-tracking.jpg" alt="آلية التتبّع" loading="lazy"><figcaption>آلية التتبّع</figcaption></figure></div>'),
             ("built", "شو انبنى", "نموذج حقيقي مسوّى باليد.",
              "<p>فيه وضعين: وحدة <b>صناعية</b> تشغّل شغلة معيّنة (توليد، أو ضخ، أو توزيع)، ووضع <b>منزلي</b> يشغّل البيت على الطاقة الشمسية. والثنين فيهم نفس الأساس:</p>"
              + bullets(["وحدة تحكّم.", "أنظمة مدمجة ويّا موديولات Wi-Fi وحسّاسات وكنترولر.", "نظام إدارة البطاريات (BMS).", "إنفرترات.", "أسلاك توصيل."])
              + "<p>ويعطيك شدّة الإشعاع وأحسن مكان للألواح، والبيئة اللي حوالين النظام، ومعدّل الاستهلاك والطاقة الموزّعة، وحالة الوحدة (الأجزاء الميكانيكية، وسطح الألواح، ووحدة التحكّم، وأي خطر)، ومستوى شحن البطاريات.</p>"
              + '<div class="dossier-figs n1"><figure><img src="/assets/photos/sheb-prototype.jpg" alt="النموذج المسوّى باليد" loading="lazy"><figcaption>النموذج المسوّى باليد</figcaption></figure></div>'),
             ("hurdles", "التحديات", "شو اللي تعبنا.",
              bullets(["استخدام الـAPIs لتحديد المواقع والإشعاع كان صعب.",
                       "ما قدرنا نركّب نظام تتبّع كامل، فاستخدمنا الأجزاء الأساسية عسب نوضّح الفكرة.",
                       "البيانات تحتاج سيرفرات قوية، فطبّقناها على مواقع محددة عسب نثبت الفكرة."])),
             ("results", "النتيجة", "كيف خلصت.",
              '<p class="dossier-pull">المركز الأول، NASA Space Apps 2021، المنصورة.</p>'
              + bullets(["يعرف عن بُعد إذا الموقع يصلح للطاقة الشمسية، بمعلومات بسيطة وسهلة.",
                         "يعطي الباحثين بيانات جيوفيزيائية لدراساتهم وتجاربهم.",
                         "يبسّط البيانات للمستخدم العادي."])
              + '<p><a class="text-link" href="https://www.youtube.com/watch?v=-DqGyiizPH8" target="_blank" rel="noopener">شوف الفيديو ←</a> &nbsp; <a class="text-link" href="https://drive.google.com/file/d/1vTW-LD0teLCdttOZrrWH8so-qYI6r8uO/view?usp=sharing" target="_blank" rel="noopener">شوف التطبيق ←</a></p>'),
             ("next", "الجاي", "وين بيروح بعدين.",
              bullets(["نقل الطاقة لاسلكياً لمسافات بعيدة، مثل اللي تطوّره EMROD.",
                       "IoT يربط وحدات شمسية وايد ويسهّل المتابعة وجمع البيانات.",
                       "تعلّم الآلة والذكاء الاصطناعي عسب نطوّر الخوارزميات."])
              + '<div class="dossier-figs n3"><figure><img src="/assets/photos/sheb-wireless-relay.jpg" alt="هوائي الإرسال، والمُرحّل، والريكتينا" loading="lazy"><figcaption>هوائي الإرسال، والمُرحّل، والريكتينا</figcaption></figure><figure><img src="/assets/photos/sheb-wireless-circuit.jpg" alt="الطاقة اللاسلكية: المرسل والمستقبل" loading="lazy"><figcaption>الطاقة اللاسلكية: المرسل والمستقبل</figcaption></figure><figure><img src="/assets/photos/sheb-iot.jpg" alt="IoT بين الوحدات الشمسية" loading="lazy"><figcaption>IoT بين الوحدات الشمسية</figcaption></figure></div>'),
         ]),
]

AWARDS = [
    ("1", "NASA Space Apps 2021، المنصورة", "مسابقة محلية · مشروع Sheblanga"),
    ("1", "Made in Egypt 2024", "مسار البزنس وأفضل Business Model Canvas، من بين أكثر من 400 فريق"),
    ("1", "Eduvation Catalyst 2024", "من بين أكثر من 40 شركة ناشئة في الشرق الأوسط وشمال أفريقيا"),
    ("1", "حاضنة وزارة الشباب والرياضة", "RakTech Sports، من بين أكثر من 90 شركة ناشئة"),
    ("1", "RC Rover", "المؤتمر الوطني الـ38 لعلوم الراديو"),
    ("1", "Intel ISEF", "المسابقة الإقليمية لمحافظة الغربية"),
    ("1", "روبوت Momentum لتنظيف المياه", "دعمت الفريق الفايز في مسابقة Dassault Systèmes العالمية 2021، وDragon Summit Camp 2021، والنسخة الخاصة الـ14 من UGRF"),
    ("1", "IEEE Victoris 2.0", "وفوقها Victoris Best Design وIoT Best Design (NTRA)"),
    ("1", "إبداع، جامعة المنصورة", "DG Collar · مسار ريادة الأعمال"),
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
    return (f'<a class="card project-card{" is-featured" if p["slug"] in FEATURED else ""}" href="/ar/projects/{p["slug"]}/">{mark_html(p)}'
            f'<span class="kind">{e(p["kind"])}</span><h3>{e(p["name"])}</h3><p>{e(p["lede"])}</p><span class="cta">افتح الملف ←</span></a>')

def home_sections():
    tl = "".join(f"""<article class="card timeline-item">
  <div><p class="when">{e(j['w'])}</p><h3>{e(j['t'])}</h3><span class="org">{e(j['o'])}</span></div>
  <p class="desc">{e(" ".join(j["b"]))}</p>
  {slot("مكان صورة", j['ph'], "timeline-photo", j.get('img'))}
</article>""" for j in JOBS[:3])
    cards = "".join(project_card(p) for p in PROJECTS)
    chips = "".join(f"<span>{e(x)}</span>" for x in HOME_STACK)
    return f"""
<section id="about" class="section intro-section">
  <div><h2>من 9 لـ 5 على الساعة.<br>وكذا أدفع الفواتير.</h2></div>
  <div class="intro-grid body-copy">
    <p>تخرّجت من كلية الهندسة في جامعة المنصورة، قسم هندسة الإلكترونيات والاتصالات، دفعة <span class="yr-cap">2024</span>، وبعدها دخلت برنامج الماجستير في هندسة الحاسبات والتحكم الآلي. بالنهار أدرّس طلاب الجامعة <span class="co-link">التفاضل والتكامل والرياضيات البحتة</span>.</p>
    <p>وبالليل أنا Managing Partner في <a class="co-link" href="{RAKTECH_LI}" target="_blank" rel="noopener">RakTech Sports</a>، وريادي أعمال ماسك الشغل اليومي والتنظيم: الإدارة المالية، والتسويق، وتجهيز العقود ويّا وكلاء اللاعبين.</p>
  </div>
</section>
{modes_section("ar")}

<section id="projects" class="section">
  <div class="section-heading"><h2>مشاريع جانبية كبرت لين صارت إرث.</h2></div>
  <div class="project-grid">{cards}</div>
</section>

{school.BLOCK["ar"]}
<section id="work" class="section">
  <div class="section-heading"><h2>رحلة الكفاح.</h2><p class="sub arena-sub">حِرَف تعلّمتها من الميادين.</p></div>
  <div class="timeline">{tl}</div>
  <div class="learn-more"><a class="primary-action" href="/ar/experience/">اعرف أكثر ←</a></div>
</section>


<section id="stack" class="wrap">
  <div class="card stack-section">
    <div><h2 class="stack-title">الأدوات اللي أستخدمها يوم المشكلة ترفض تنحل.</h2></div>
    <div class="stack-list" dir="ltr">{chips}</div>
  </div>
</section>

<section id="campus" class="section">
  <div class="section-heading"><h2>الجزء اللي الجامعة ما حطّت عليه درجات.</h2></div>
  <p class="campus-lede body-copy">في جامعة المنصورة لعبت ويّا فريق كرة السلة حق الكلية، وخذت المركز الأول في IEEE Victoris 2.0، وتكرّمت من عميد الكلية وممثل Huawei في مسابقة Huawei ICT.</p>
  <div class="campus-photos">{slot("مكان صورة", "فريق كرة السلة حق الكلية", "", "vol-league-team")}{slot("مكان صورة", "IEEE Victoris 2.0", "", "ibdaa-mansoura")}{slot("مكان صورة", "تكريم من عميد الكلية وممثل Huawei", "", "ammar-huawei-ict-honour")}</div>
  <div class="campus-stats">
    <div class="card campus-stat"><span>كرة السلة في الكلية</span><strong>بطل 3 مرات</strong><p>فريق الكلية في جامعة المنصورة: 2019 و2021 و2022.</p></div>
    <div class="card campus-stat"><span>IEEE Victoris 2.0</span><strong>المركز الأول</strong><p>وفوقها Victoris Best Design وIoT Best Design (NTRA).</p></div>
    <div class="card campus-stat"><span>Huawei HCIA-AI V3.0</span><strong>900 من 1000</strong><p>اجتزت الاختبار التجريبي لشهادة HCIA-AI V3.0 بنجاح.</p></div>
  </div>
</section>

<section id="life" class="section">
  <div class="section-heading"><h2>بعيد عن الدوام: أنقل الخبرة.</h2></div>
  <div class="life-grid">
    <article class="card life-card ep-card"><span class="label-sm">نقل الخبرة</span><h3>أنقل الخبرة للأجيال الجاية.</h3><p>ضيف في بودكاست MEGast، الحلقة 1: مشاريع التخرّج.</p><a class="ep-btn" href="https://www.youtube.com/watch?v=Uu553EFht8Q" target="_blank" rel="noopener">شوف الحلقة ←</a><a class="ep-play" href="https://www.youtube.com/watch?v=Uu553EFht8Q" target="_blank" rel="noopener" aria-label="شغّل حلقة MEGast على يوتيوب">{slot("مكان صورة", "ضيف في بودكاست MEGast", "", "ammar-megast-podcast")}<span class="ep-play-icon" aria-hidden="true"></span></a></article>
    <article class="card life-card"><span class="label-sm">التدريس</span><h3><span dir="ltr">100+</span> طالب والعدد يزيد.</h3><p>Scratch وApp Inventor وArduino وPython وتحليل البيانات.</p>{slot("مكان صورة", "ويّا طلابي", "", "isef-01")}</article>
  </div>
</section>


<section class="wrap">
  <div class="card character-section">
    <div class="char-photo"><span class="doc-bubble doc-ar" aria-hidden="true">مرحبا الساع!</span>{slot("مكان صورة", "عمّار بن ياسر", "", "ammar-howiroll")}<div class="char-sticker"><p class="char-fun">أضيف المرح للتعلّم، لأني من جيل شباب المستقبل.</p><img class="st-sticker" src="/assets/photos/spacetoon-sticker.png" alt="Spacetoon" loading="lazy"></div></div>
    <div>
      <h2 class="stack-title">كيف أشتغل صدق.</h2>
      <div class="principles">
        <p>الفضول أول، وحل المشاكل وراه على طول.</p>
        <p>أشوف أبعد من المهمة اللي قدامي عسب أفهم كيف يشتغل النظام كامل.</p>
        <p>مجال جديد؟ أتعلّمه بسرعة وأدوّر على التحدي العملي فيه.</p>
        <p>الشغل التقني لازم يطلع بنتيجة لها معنى وقيمة حقيقية للبزنس.</p>
      </div>
    </div>
  </div>
</section>
"""

def home():
    tabs = [
        ("about", "نبذة عنّي", "منو أنا، وكيف أشتغل، والأدوات اللي أعتمد عليها."),
        ("education", "دراستي", "شهادتين من جامعة المنصورة، ورسالة عن الـLLMs والـPCB، واهتماماتي البحثية."),
        ("experience", "خبراتي", "RakTech Sports وNaFees AI، وسبع ملفات مشاريع، وتحكيم، واحتضان، وتدريس، وست تدريبات."),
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
    <div class="status-note"><span>هدفي الحين</span><strong>أدوّر أترك بصمات استثنائية في العالم.</strong></div>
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
    <div class="char-photo"><span class="doc-bubble doc-ar" aria-hidden="true">مرحبا الساع!</span>{slot("مكان صورة", "عمّار بن ياسر", "", "ammar-howiroll")}<div class="char-sticker"><p class="char-fun">أضيف المرح للتعلّم، لأني من جيل شباب المستقبل.</p><img class="st-sticker" src="/assets/photos/spacetoon-sticker.png" alt="Spacetoon" loading="lazy"></div></div>
    <div>
      <h2 {h2s}>كيف أشتغل صدق.</h2>
      <div class="principles">
        <p>الفضول أول، وحل المشاكل وراه على طول.</p>
        <p>أشوف أبعد من المهمة اللي قدامي عسب أفهم كيف يشتغل النظام كامل.</p>
        <p>مجال جديد؟ أتعلّمه بسرعة وأدوّر على التحدي العملي فيه.</p>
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
    body = WORK_HADITH + work_quote("ar") + head("خبراتي", "شو أسوّي يوم حد معتمد عليّ.",
                "تحكيم، واحتضان مشاريع، وتطوير أعمال، وتدريس، وفوقهم ست تدريبات خلّت 2023 سنة زحمة وايد.") + f"""
<section class="section" style="padding-top:2rem"><div class="timeline">{tl}</div></section>
{actvex_story.BLOCK["ar"]}
{photo_wall("experience", "ar")}
<section id="projects" class="section" style="padding-top:0">
  <div class="section-heading"><h2>مشاريع جانبية كبرت لين صارت إرث.</h2></div>
  <div class="project-grid">{"".join(project_card(p) for p in PROJECTS)}</div>
</section>
<section class="section">
  <div class="feature-grid">
    <div class="feature-copy">
      <h2>تدريبي في الهاردوير كان في أبوظبي.</h2>
      <p class="body-copy">من يوليو لين أغسطس 2022 في Life Medical Equipment. تعلّمت كيف الأجهزة الطبية الحقيقية تشتغل وتنصان، مب نسخة البروشور.</p>
      <p class="body-copy">درست تشغيل وصيانة أجهزة DVT-2600 وDTS-3000 وأنظمة الكيّ بالترددات الراديوية، واشتغلت ويّا زملاء وعملاء من الإمارات والهند والفلبين.</p>
    </div>
    <div class="feature-photos">{slot("مكان صورة", "Life Medical Equipment، أبوظبي", "", "ammar-lifemedical-device")}{slot("مكان صورة", "ويّا الأجهزة", "", "ammar-lifemedical-board")}</div>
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
    write("ar/projects", '<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>مشاريعي | عمّار بن ياسر</title><meta http-equiv="refresh" content="0; url=/ar/experience/#projects"></head><body><a href="/ar/experience/#projects">المشاريع صارت تحت خبراتي</a></body></html>')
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
  <p class="crumbs"><a href="/ar/experience/#projects">خبراتي</a> / {e(p['name'])}</p>
  <header class="dossier-masthead">
    <div class="dossier-masthead-copy">
      <p class="dossier-index">ملف {i+1:02d} / {n:02d}</p>
      <h1>{e(p['name'])}</h1>
      <p class="dossier-lede">{e(p['lede'])}</p>
      <div class="dossier-meta">{"".join(f"<span>{e(m)}</span>" for m in p['meta'])}</div>
      <div class="dossier-stack">{"".join(f"<span>{e(s)}</span>" for s in p['stack'])}</div>
    </div>
    <div class="dossier-cover">{slot("مكان صورة الغلاف", p['name'], "cover-contain" if p['slug'] in COVER_CONTAIN else "", COVERS.get(p['slug']))}</div>
  </header>
  {STORIES[p["slug"]].render("ar", story_media("ar"), e) if p["slug"] in STORIES else f'<div class="dossier-body"><nav class="dossier-rail" aria-label="فصول الملف">{rail}</nav><div class="dossier-chapters">{ch}</div></div>{photo_wall(p["slug"], "ar")}'}
  <nav class="dossier-pager" aria-label="مشاريع ثانية">{pl}<a class="dossier-pager-home" href="/ar/experience/#projects">كل المشاريع</a>{nl}</nav>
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
    <div class="card campus-stat"><span>المراكز الأولى</span><strong>{c1}</strong><p>من NASA Space Apps لين Intel ISEF.</p></div>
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
    import os; os.makedirs("ar/awards", exist_ok=True); open("ar/awards/index.html","w").write('<!DOCTYPE html><html lang="ar"><head><meta charset="utf-8"><title>عمّار بن ياسر</title><meta http-equiv="refresh" content="0; url=/ar/"><link rel="canonical" href="/ar/"></head><body><a href="/ar/">الرئيسية</a></body></html>')

TP_SECTION_AR = """<section id="turning-point" class="section">
  <div class="section-heading"><h2>نقطة التحوّل.</h2><p class="sub arena-sub">قبل المنصورة.</p></div>
  <div class="tp-grid">
    <div class="tp-copy"><p>قبل ما يمنّ الله سبحانه وتعالى عليّ بالدراسة في جامعة المنصورة وبالإنجازات اللي حققتها، كنت خذت منحة من MIT: مركز التميّز في الطاقة، بتمويل من الوكالة الأمريكية للتنمية الدولية وتنفيذ معهد ماساتشوستس للتكنولوجيا، عسب أدرس برنامج الطاقة والطاقة المتجددة في جامعة عين شمس.</p><p>بس جات كورونا، والجهة الممولة لغت البرنامج والمنحة التابعة له.</p><p>وقتها سلّمت أمري لله وسألته يختار لي الأنسب، وكانت هذي بداية رحلة استثنائية.</p></div>
    <div class="tp-media">
      <figure class="tp-fig"><img src="/assets/photos/mit-usaid-logos.jpg" alt="الوكالة الأمريكية للتنمية الدولية وMIT" loading="lazy"><figcaption>الوكالة الأمريكية للتنمية الدولية وMIT</figcaption></figure>
      <figure class="tp-fig letter"><img src="/assets/photos/mit-letter.jpg" alt="الرسالة: وقف المشروع والمنحة التابعة له" loading="lazy"><figcaption>الرسالة: وقف المشروع والمنحة التابعة له</figcaption></figure>
    </div>
  </div>
</section>"""

def education():
    rs = "".join(f'<div class="card campus-stat"><span>{e(s)}</span><strong>{e(t)}</strong></div>' for t, s in RESEARCH)
    body = EDU_VERSE + lantern_quote("ar") + head("الدراسة والبحث", "شهادتين من المنصورة، ورسالة ما أقدر أوقف سوالف عنها.") + TP_SECTION_AR + f"""
<section class="section" style="padding-top:2rem">
  <div class="degree-grid">
    <article class="card degree">
      <p class="when">2025 – الحين</p>
      <h3>ماجستير هندسة الحاسبات</h3>
      <span class="label-sm">جامعة المنصورة · قسم هندسة الحاسبات والتحكم الآلي</span>
      <p class="body-copy">معدّل الماجستير: <b>3.875 / 4.00 (A-)</b></p>
      <p class="dossier-pull" style="margin-top:1rem">الرسالة: استخدام النماذج اللغوية الكبيرة في توليد تصاميم الـPCB، والـAgentic AI في أتمتة سير العمل.</p>
      <figure class="degree-photo"><img src="/assets/photos/msc-transcript-v2.jpg" alt="إفادة درجات الماجستير، جامعة المنصورة" loading="lazy"><figcaption>إفادة درجات الماجستير، جامعة المنصورة</figcaption></figure>
    </article>
    <article class="card degree">
      <p class="when">2019 – 2024</p>
      <h3>بكالوريوس هندسة الإلكترونيات والاتصالات</h3>
      <span class="label-sm">جامعة المنصورة</span>
      <p class="body-copy">مشروع التخرج: <b>نظام ذكي لمراقبة الأبقار باستخدام الـIoT والذكاء الاصطناعي لاكتشاف الشبق</b>. التقدير: امتياز.</p>
      <p class="body-copy"><a class="text-link" href="/ar/projects/dg-collar/">اقرا ملف DG Collar ←</a></p>
          <figure class="degree-photo"><img src="/assets/photos/bsc-graduation.jpg" alt="يوم التخرّج، كلية الهندسة، جامعة المنصورة" loading="lazy"><figcaption>يوم التخرّج، كلية الهندسة، جامعة المنصورة</figcaption></figure>
    </article>
  </div>
</section>
"""
    body += college.BLOCK["ar"] + volunteer.BLOCK["ar"]
    w("education", "دراستي" + SUFFIX, body)

def contact():
    w("contact", "تواصل" + SUFFIX, coffee_section("ar", True))

def not_found():
    body = head("404", "هالصفحة احترقت.", 'جرّب <a class="text-link" href="/ar/">الصفحة الرئيسية</a>.')
    write("ar/404", page("404", "مب موجودة" + SUFFIX, body))

def build_all():
    home(); about(); experience(); projects(); awards(); education(); contact(); not_found()
