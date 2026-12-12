# Education page: "Student activities" (college-era volunteering at CAT Reloaded and Momentum), EN + AR.
# Short cards: title, one line, "Learn more" opens the full note (same pop-up as the high-school cards).

ITEMS = [
 ("col-cat-prfr",
  ("PR & FR Family", "CAT Reloaded", ["Learned public speaking, presenting, and how to reach sponsors and close deals."]),
  ("عائلة PR & FR", "CAT Reloaded", ["تعلّمت الإلقاء والعرض، وكيف أتواصل ويّا الرعاة وأقفل الصفقات."])),
 ("col-cat-scope21",
  ("Scope 21", "CAT Reloaded", ["MC and presenter on day one of Scope 21, CAT Reloaded’s biggest annual event.",
                                "I also supported Eng. Mohamed Talaat’s session, “AI in cybersecurity and its new features”."]),
  ("Scope 21", "CAT Reloaded", ["كنت الـMC والمقدّم في أول يوم من Scope 21، أكبر فعالية سنوية لـCAT Reloaded.",
                                "وساعدت م. محمد طلعت في سيشن “الذكاء الاصطناعي في الأمن السيبراني ومزاياه اليديدة”."])),
 ("col-cat-board22",
  ("PR Head, Board 2022", "CAT Reloaded", ["Led a committee of 80+ members.",
                                           "Trained members in public speaking, closed five major deals including one with ITI, and raised 20k+ EGP that launched the PodCat project."]),
  ("رئيس PR، بورد 2022", "CAT Reloaded", ["قدت لجنة فيها فوق 80 عضو.",
                                         "درّبت الأعضاء على الإلقاء، وقفلت خمس صفقات كبيرة منها وحدة ويّا ITI، وجمعت فوق 20 ألف جنيه أطلقنا فيها مشروع PodCat."])),
 ("col-cat-cyber",
  ("Cyber Security Circle", "CAT Reloaded", ["Worked through the circle’s security roadmap, module by module, then shared what I learned with the members."]),
  ("دائرة الأمن السيبراني", "CAT Reloaded", ["مشيت على خطة الدائرة في الأمن السيبراني موديول ورا موديول، وبعدها شاركت اللي تعلّمته ويّا الأعضاء."])),
 ("col-mom-orientation",
  ("Business committee", "Momentum", ["One of only six people accepted onto the team’s business committee.",
                                      "Momentum’s motto: “زكاة العلم نشره”, the alms of knowledge is sharing it."]),
  ("لجنة البزنس", "Momentum", ["كنت واحد من ستة بس انقبلوا في لجنة البزنس حق الفريق.",
                               "وشعار Momentum: «زكاة العلم نشره»."])),
 ("col-mom-gfhs",
  ("Global Forum for Higher Education", "Momentum", ["Represented the team at the 2nd GFHS, held by the Ministry of Higher Education, with Mansoura University’s water-cleaning robot."]),
  ("المنتدى العالمي للتعليم العالي", "Momentum", ["مثّلت الفريق في النسخة الثانية من المنتدى العالمي للتعليم العالي والبحث العلمي، اللي نظّمته وزارة التعليم العالي، ويّا روبوت تنظيف المياه حق جامعة المنصورة."])),
 ("col-mom-robot",
  ("Water Cleaning Robot", "Momentum", ["Supported the team behind the robot that won the Dassault Systèmes Worldwide Competition 2021, Dragon Summit Camp 2021 and the 14th UGRF Special Edition."]),
  ("روبوت تنظيف المياه", "Momentum", ["دعمت الفريق اللي فاز بالروبوت في مسابقة Dassault Systèmes العالمية 2021، وDragon Summit Camp 2021، والنسخة الخاصة الـ14 من UGRF."])),
]


def block(lang):
    h, sub = ("Student activities.", "College years with CAT Reloaded and Momentum.") if lang == "en" else ("أنشطة الكلية.", "سنين الكلية ويّا CAT Reloaded وMomentum.")
    more = "Learn more →" if lang == "en" else "اعرف أكثر ←"
    cards = []
    for n, (img, en, ar) in enumerate(ITEMS, 1):
        t, k, ps = en if lang == "en" else ar
        full = "".join(f"<p>{p}</p>" for p in ps)
        cards.append(f'<article class="sc-col" tabindex="0" role="button" aria-haspopup="dialog"><figure class="sc-fig"><img src="/assets/photos/{img}.jpg" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure><div class="sc-copy"><p class="st-num">0{n} · {k}</p><h3>{t}</h3><span class="sc-more">{more}</span></div><div class="sc-full" hidden><p class="st-num">0{n} · {k}</p><h3>{t}</h3>{full}</div></article>')
    return f'''<section id="college" class="section">
  <div class="section-heading"><h2>{h}</h2><p class="sub arena-sub">{sub}</p></div>
  <div class="sc-row college-row">{"".join(cards)}</div>
</section>'''


BLOCK = {"en": block("en"), "ar": block("ar")}
