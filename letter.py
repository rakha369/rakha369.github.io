# "To employers and recruiters" letter on the About page (EN + AR). AR text is Ammar's own, verbatim.
from html import escape as e

AR = dict(title="إلى أصحاب العمل ومسؤولي التوظيف", kicker="رسالة", sign="عمّار ياسر رخا", parts=[
 ("lead", "وضوح المسار، وتنوع الخبرات، والالتزام بالمسؤولية."),
 ("p", "تتمثل توجهاتي المهنية الأساسية في العمل كمهندس بيانات (Data Engineer)، أو محاضر في أحد فروع الرياضيات، وهما المجالان اللذان أسعى إلى توظيف معارفي وقدراتي فيهما لتحقيق قيمة حقيقية ومستدامة."),
 ("p", "قد يلفت انتباهك أثناء تصفح موقعي تنوع مشروعاتي وإنجازاتي وتجربتي في مجالات متعددة. وما تحقق من ذلك هو أولًا فضل من الله، ثم ثمرة لشخصية تؤمن بالتعلم المستمر والمبادرة والاستكشاف وتحويل الأفكار إلى واقع ملموس."),
 ("p", "إن تنوع خبراتي لا يعني غياب الوضوح في مساري المهني، بل يعكس قدرتي على التفكير من زوايا مختلفة، والتكيف مع التحديات، وفهم المشكلات بصورة أعمق، وتقديم حلول تتجاوز حدود التنفيذ التقليدي."),
 ("h", "ماذا يمكنك أن تتوقع مني كموظف؟"),
 ("p", "لن تجد شخصًا يكتفي بتنفيذ المهام الموكلة إليه، بل شخصًا يسعى إلى فهم أهداف المؤسسة، وتحسين آليات العمل، واقتراح الحلول، واستثمار قدراته بما يخدم نجاح الفريق، مع احترام الهيكل المؤسسي والأولويات المهنية."),
 ("p", "وأتفهم جيدًا تطلعات أصحاب العمل وحرصهم على استقطاب أشخاص يتمتعون بالاستقرار والالتزام، ويدركون قيمة الاستثمار في الكفاءات البشرية."),
 ("p", "بالنسبة إليّ، فإن قبول فرصة عمل هو قرار واعٍ والتزام حقيقي، وليس مجرد محطة عابرة. وطموحي الشخصي لا يتعارض مع التزامي المؤسسي، بل أراه دافعًا لبذل المزيد وتحقيق نتائج أفضل."),
 ("p", "كما أن الأمانة والإتقان والوفاء بالمسؤولية ليست بالنسبة إليّ مجرد قيم مهنية، وإنما مبادئ راسخة تنبع من إيماني واستشعاري للمسؤولية أمام الله، واستحضاري للآخرة في عملي وحياتي."),
 ("q", "لذلك، أدعوك إلى تقييم تنوع مسيرتي من خلال القيمة التي يمكن أن أضيفها إلى مؤسستك، لا من خلال تعدد المسارات وحده."),
 ("p", "فأنا لا أبحث عن وظيفة لمجرد الحصول عليها، وإنما عن بيئة مهنية أستطيع أن أنمو فيها، وأسهم في نموها، وأبني معها علاقة قائمة على الثقة والاحترام والنجاح المشترك."),
 ("p", "إن وجدت في خبراتي وشخصيتي ما يتوافق مع احتياجات مؤسستك، فسيسعدني أن نناقش فرص التعاون والعمل معًا."),
 ("p", "وإن لم تتوافق مسيرتي مع متطلباتك الحالية، فأقدّر وقتك واهتمامك بالتعرف عليّ."),
 ("dua", "وأسأل الله أن يرزقني وإياك بالأصلح، وأن يبارك لنا في أعمالنا ومساعينا."),
])

EN = dict(title="To employers and recruiters", kicker="A letter", sign="Ammar Yasser Rakha", parts=[
 ("lead", "A clear path, a range of experience, and a commitment to responsibility."),
 ("p", "My core career direction is to work as a Data Engineer, or as a lecturer in a branch of mathematics. These are the two fields where I aim to put my knowledge and abilities to work and create real, lasting value."),
 ("p", "As you browse my site, you may notice how varied my projects, achievements and experience are. Whatever I have achieved is first a blessing from Allah, then the result of a character that believes in continuous learning, taking initiative, exploring, and turning ideas into something real."),
 ("p", "The range of my experience does not mean my career path lacks clarity. It reflects my ability to think from different angles, adapt to challenges, understand problems more deeply, and deliver solutions that go beyond routine execution."),
 ("h", "What can you expect from me as an employee?"),
 ("p", "You won’t find someone who stops at the tasks assigned to them. You will find someone who works to understand the organisation’s goals, improve how work gets done, propose solutions, and put their abilities to work for the team’s success, while respecting the organisational structure and professional priorities."),
 ("p", "I fully understand that employers look for people who bring stability and commitment, and who appreciate the value of investing in talent."),
 ("p", "For me, accepting a job offer is a deliberate decision and a real commitment, not a passing stop. My personal ambition does not conflict with my commitment to the organisation; I see it as a drive to give more and deliver better results."),
 ("p", "Integrity, excellence and keeping my responsibilities are not just professional values to me. They are firm principles rooted in my faith, in my sense of accountability before Allah, and in keeping the Hereafter in mind in my work and my life."),
 ("q", "So I invite you to judge the range of my career by the value I can add to your organisation, not by the number of paths alone."),
 ("p", "I am not looking for a job just to have one. I am looking for a professional environment where I can grow, help it grow, and build a relationship founded on trust, respect and shared success."),
 ("p", "If you find in my experience and character what your organisation needs, I would be glad to discuss how we could work together."),
 ("p", "And if my path does not match your current requirements, I appreciate your time and your interest in getting to know me."),
 ("dua", "I ask Allah to grant both of us what is best, and to bless our work and our efforts."),
])

def block(lang):
    d = AR if lang == "ar" else EN
    out = []
    for kind, t in d["parts"]:
        t = e(t)
        out.append({"lead": f'<p class="hire-lead"><strong>{t}</strong></p>',
                    "p": f"<p>{t}</p>",
                    "h": f"<h3>{t}</h3>",
                    "q": f'<blockquote class="hire-q"><strong>{t}</strong></blockquote>',
                    "dua": f'<p class="hire-dua">{t}</p>'}[kind])
    to = d["title"]
    hint = "Tap to open" if lang == "en" else "اضغط عسب تفتحها"
    out = [o.replace("<", f'<', 1) for o in out]
    out = [o.replace(">", f' style="--i:{i + 2}">', 1) for i, o in enumerate(out)]
    return f"""
<section class="wrap hire-sec" id="employers">
  <button class="env" type="button" aria-label="{e(hint)}">
    <span class="env-back"></span>
    <span class="env-flap"></span>
    <span class="env-front"><span class="env-to">{e(to)}</span><span class="env-hint">{e(hint)}</span></span>
    <span class="env-seal" aria-hidden="true">{"AR" if lang == "en" else "ع"}</span>
  </button>
  <article class="card hire-letter">
    <p class="hire-kicker" style="--i:0">{e(d["kicker"])}</p>
    <h2 style="--i:1">{e(d["title"])}</h2>
    {"".join(out)}
    <p class="hire-sign" style="--i:{len(out) + 2}">{e(d["sign"])}</p>
  </article>
</section>"""
