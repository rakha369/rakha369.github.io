# Education page: "Volunteer life" section (EN + AR)

ITEMS = [
 (["vol-league-cup", "vol-league-team"],
  "First place in the sports forum league",
  "Being an engineering student and an athlete at the same time takes a high level of discipline, time management and, before anything, a true passion for what you do. In life we learn in different ways, and any job with the right management and self-discipline becomes a lifelong passion, with new challenges to break and achieve every day. Here I receive the league cup for winning first place under the Faculty’s name.",
  "المركز الأول في دوري الملتقى الرياضي",
  "إنك تكون طالب هندسة ورياضي في نفس الوقت يحتاج انضباط عالي، وتنظيم وقت، وقبل أي شي شغف حقيقي باللي تسوّيه. في الحياة نتعلّم بطرق مختلفة، وأي شغل ويّا الإدارة الصح والانضباط الذاتي يصير شغف العمر، وفيه تحديات جديدة نكسرها ونحققها كل يوم. وهني أستلم كأس الدوري بعد ما فزنا بالمركز الأول باسم الكلية."),
 (["vol-dean-honour"],
  "Honoured by the Dean",
  "After a long period of volunteering with Students for Egypt, it was time to end my journey with them. The Dean, Dr. Mohammed Abd El Azem, the supervisor of student activities, Dr. Mohamed Sabry, and Capt. Ahmed Abu El Khair honoured me for my efforts, and it was a great pleasure for me.",
  "تكريم من عميد الكلية",
  "بعد فترة طويلة من التطوّع ويّا طلاب من أجل مصر، جا وقت أختم رحلتي معاهم. كرّمني عميد الكلية د. محمد عبد العظيم، ومشرف الأنشطة الطلابية د. محمد صبري، والكابتن أحمد أبو الخير على مجهودي، وكانت فرحة كبيرة لي."),
 (["vol-nrsc"],
  "38th National Radio Science Conference (NRSC 2021)",
  "I was an organiser at NRSC 2021, where I helped coordinate the RC Rover and Line Follower competitions. It built my event management, technical coordination and robotics skills, and I’m proud to have contributed to an event that brought together tech enthusiasts and innovators.",
  "المؤتمر القومي الـ38 لعلوم الراديو (NRSC 2021)",
  "كنت من منظّمي مؤتمر NRSC 2021، وساعدت في تنسيق مسابقات RC Rover وLine Follower. التجربة قوّت مهاراتي في إدارة الفعاليات، والتنسيق التقني، والروبوتات، وفخور إني ساهمت في حدث جمع المهتمين بالتقنية والمبتكرين."),
 (["vol-exam-day"],
  "Entrance Exam Day",
  "Organising the entrance exams for national universities like King Salman International University, Galala University, Alamein International University and New Mansoura University. The electronic exam centre at Mansoura University was one of the places where general secondary students sat the exam.",
  "يوم امتحانات القبول",
  "نظّمنا امتحانات القبول للجامعات الأهلية مثل جامعة الملك سلمان الدولية، وجامعة الجلالة، وجامعة العلمين الدولية، وجامعة المنصورة الجديدة. ومركز الامتحانات الإلكترونية في جامعة المنصورة كان من الأماكن اللي امتحن فيها طلاب الثانوية العامة."),
 (["vol-forum"],
  "First Engineering Forum 1.0",
  "Volunteering can be a humbling experience that lets you see the world differently. Whether you volunteer for several months in a row or one day a week, your impact could be life-changing. I took part with Students for Egypt to improve students’ lives at university.",
  "الملتقى الهندسي الأول 1.0",
  "التطوّع ممكن يكون تجربة تعلّمك التواضع وتخلّيك تشوف العالم بشكل مختلف. سواء تطوّعت كم شهر ورا بعض أو يوم في الأسبوع، أثرك ممكن يغيّر حياة ناس. شاركت ويّا طلاب من أجل مصر عسب نحسّن حياة الطلاب في الجامعة."),
]


def block(lang):
    h, sub = ("Volunteer life.", "Before the startups: the student years.") if lang == "en" else ("حياة التطوّع.", "قبل الشركات الناشئة: سنين الطلبة.")
    cards = []
    for imgs, te, be, ta, ba in ITEMS:
        t, b = (te, be) if lang == "en" else (ta, ba)
        figs = "".join(f'<figure class="vol-fig"><img src="/assets/photos/{i}.jpg" alt="{t}" loading="lazy"></figure>' for i in imgs)
        cards.append(f'<article class="vol-card"><div class="vol-media n{len(imgs)}">{figs}</div><div class="vol-copy"><h3>{t}</h3><p>{b}</p></div></article>')
    return f'''<section id="volunteer" class="section">
  <div class="section-heading"><h2>{h}</h2><p class="sub arena-sub">{sub}</p></div>
  <div class="vol-list">{"".join(cards)}</div>
</section>'''


BLOCK = {"en": block("en"), "ar": block("ar")}
