# Experience page: "The part school didn't grade." (high-school steps that shaped Ammar)

STEPS = [
 (["school-reading"],
  ("Arab Reading Challenge", "Won at governorate level.",
   ["I won the Arab Reading Challenge at the level of my governorate and got to meet the Minister of Education, Tarek Shawki. The challenge was under the patronage of His Highness Sheikh Mohammed bin Rashid Al Maktoum.",
    "I read more than 100 books in science, literature and art. Maybe that is what made me multi-talented.",
    "From the UAE I learned that “jack of all trades, master of none” has its exceptions. Dubai raised the ceiling of my dreams, taught me that impossible is just a word, and that a nation’s children must be armed with knowledge, boldness and the courage to try what has never been done."]),
  ("تحدي القراءة العربي", "فزت على مستوى محافظتي.",
   ["فزت في تحدي القراءة العربي على مستوى محافظتي، وقدرت أقابل وزير التربية والتعليم د. طارق شوقي. وكان التحدي برعاية صاحب السمو الشيخ محمد بن راشد آل مكتوم.",
    "قريت فوق 100 كتاب في العلوم والأدب والفن، ويمكن هذا اللي خلّاني متعدد المواهب.",
    "وتعلّمت من الإمارات إن جملة “jack of all trades, master of none” لها استثناءات. ودبي رفعت عندي سقف الأحلام، وعلّمتني إن المستحيل مجرد كلمة، وإن الوطن أبناءه لازم يكونون متسلّحين بالعلم والجرأة وتجربة الغير مسبوق."])),
 (["school-isef-solar"],
  ("Intel ISEF", "A solar water unit, in 2016.",
   ["I exhibited at the Intel ISEF fair (IBASEF 2016/2017 at the Bibliotheca Alexandrina) and won at the level of my governorate.",
    "I built a water treatment unit powered by solar energy with an RO membrane, in 2016. For a student that age, that technology was new."]),
  ("Intel ISEF", "وحدة مياه بالطاقة الشمسية، في 2016.",
   ["عرضت في معرض Intel ISEF (IBASEF 2016/2017 في مكتبة الإسكندرية) وفزت على مستوى محافظتي.",
    "وسوّيت مشروع وحدة معالجة مياه بالطاقة الشمسية وRO membrane في سنة 2016، وهذي كانت تكنولوجيا يديدة على طالب في هالعمر."])),
 (["school-dpworld-helmet"],
  ("Training at the ports of Dubai", "Trade, logistics and the Gulf.",
   ["My training at the ports of Dubai shaped my awareness of trade and logistics, and of Dubai’s distinctive location on the Arabian Gulf.",
    "It was how I saw the UAE in the industry its people are most gifted in: the Emiratis were pearl divers and masters of ships."]),
  ("تدريب في موانئ دبي", "التجارة، واللوجستيات، والخليج.",
   ["تدريبي في موانئ دبي شكّل عندي الوعي بالتجارة واللوجستيات، وبموقع دبي المميّز على الخليج العربي.",
    "وكانت الطريقة اللي شفت فيها الإمارات في أكثر صناعة أهلها موهوبين فيها: الإماراتيين كانوا صيّادين اللؤلؤ وأرباب السفن."])),
]


def block(lang):
    h, sub = ("The part school didn’t grade.", "High school: the steps that shaped who I am, in order.") if lang == "en" else ("الجزء اللي المدرسة ما حطّت له درجة.", "الثانوي: الخطوات اللي شكّلت شخصيتي، بالترتيب.")
    more = "Read more →" if lang == "en" else "اقرا أكثر ←"
    cards = []
    for n, (imgs, en, ar) in enumerate(STEPS, 1):
        t, k, ps = en if lang == "en" else ar
        full = "".join(f"<p>{p}</p>" for p in ps)
        media = f'<figure class="sc-fig"><img src="/assets/photos/{imgs[0]}.jpg" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure>'
        cards.append(f'<article class="sc-col" tabindex="0" role="button" aria-haspopup="dialog">{media}<div class="sc-copy"><p class="st-num">0{n} · {k}</p><h3>{t}</h3><p class="sc-excerpt">{ps[0]}</p><span class="sc-more">{more}</span></div><div class="sc-full" hidden><p class="st-num">0{n} · {k}</p><h3>{t}</h3>{full}</div></article>')
    return f'''<section id="school" class="section">
  <div class="section-heading"><h2>{h}</h2><p class="sub arena-sub">{sub}</p></div>
  <div class="sc-row">{"".join(cards)}</div>
</section>'''


BLOCK = {"en": block("en"), "ar": block("ar")}
