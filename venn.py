# About page: three-circle product diagram (desirability, feasibility, viability), EN + AR
from html import escape as e

T = {
 "en": dict(F=("Feasibility", "Technical", ["Can we build it,", "and will it work?"]),
            D=("Desirability", "Human", ["Is there a customer", "willing to pay for it?"]),
            V=("Viability", "Business", ["Does the value", "outweigh the costs?"]),
            star="Sweet spot", fd="Won’t pay for itself", fv="Not fit for purpose", dv="Can’t deliver",
            aria="Venn diagram: desirability, feasibility and viability overlap at the innovation sweet spot",
            cap="An analytical, connective mind: I tie every project back to the real world, to what customers and people actually need, what engineering can build, and what the business can sustain."),
 "ar": dict(F=("قابلية التنفيذ", "تقني", ["نقدر نبنيه،", "وبيشتغل صدق؟"]),
            D=("الرغبة", "إنسان", ["فيه عميل", "مستعد يدفع فيه؟"]),
            V=("الجدوى", "بزنس", ["القيمة أكبر", "من التكلفة؟"]),
            star="نقطة الابتكار", fd="ما يغطّي تكلفته", fv="ما يناسب الغرض", dv="ما ينفع يتنفّذ",
            aria="رسم فن: الرغبة وقابلية التنفيذ والجدوى يتقاطعون عند نقطة الابتكار",
            cap="عقلية تحليلية تربط الأشياء ببعض: أربط أي مشروع بأرض الواقع، باحتياجات العملاء والناس، باللي تقدر الهندسة تبنيه، وباللي يقدر البزنس يستمر عليه."),
}

def _lbl(x, y, t, lang):
    title, sub, q = t
    lines = "".join(f'<tspan x="{x}" dy="{1.25 if i else 0}em">{e(l)}</tspan>' for i, l in enumerate(q))
    return (f'<text class="v-t" x="{x}" y="{y}">{e(title)}</text>'
            f'<text class="v-s" x="{x}" y="{y + 20}">{e(sub)}</text>'
            f'<text class="v-q" x="{x}" y="{y + 44}">{lines}</text>')

CARDS = {
 "en": dict(title="How I manage the Cards.", kicker="Every task is a card",
            note="Every task gets dealt through the same three circles before it earns a place on my board.",
            cards=[("d", "01", "Human", "Desirability", "Who needs it, and would they pay for it? I start from the person, not the tech."),
                   ("f", "02", "Technical", "Feasibility", "Can we build it, and will it work? I prototype the riskiest part first."),
                   ("v", "03", "Business", "Viability", "Does the value outweigh the cost? I run the numbers before I scale."),
                   ("s", "★", "Execution", "Sweet spot", "Only cards that pass all three go on my board. The rest wait or get dropped.")]),
 "ar": dict(title="طريقة إدارتي للمهام.", kicker="كل مهمة كرت",
            note="كل مهمة تمرّ على نفس الدواير الثلاث قبل ما تاخذ مكانها في لوحتي.",
            cards=[("d", "01", "إنسان", "الرغبة", "منو محتاجه، ومستعد يدفع فيه؟ أبدأ من الإنسان مب من التقنية."),
                   ("f", "02", "تقني", "قابلية التنفيذ", "نقدر نبنيه، وبيشتغل صدق؟ أجرّب أصعب جزء أول."),
                   ("v", "03", "بزنس", "الجدوى", "القيمة أكبر من التكلفة؟ أحسبها قبل ما أكبّر."),
                   ("s", "★", "التنفيذ", "نقطة الابتكار", "بس الكروت اللي تعدّي الثلاث تدخل لوحتي. الباقي يستنّى أو ينشال.")]),
}

def section(lang):
    c = CARDS[lang]; t = T[lang]
    deck = "".join(f'<li class="mc mc-{k}" data-c="{k}" tabindex="0" style="--i:{i}"><span class="mc-n">{e(n)}</span>'
                   f'<span class="mc-tag">{e(tag)}</span><h3>{e(h)}</h3><p>{e(p)}</p></li>'
                   for i, (k, n, tag, h, p) in enumerate(c["cards"]))
    return (f'<section class="section manage-section" id="cards"><div class="manage-head"><span class="label-sm">{e(c["kicker"])}</span>'
            f'<h2>{e(c["title"])}</h2><p class="manage-cap">{e(t["cap"])}</p></div>'
            f'<div class="manage-grid"><ol class="mc-deck">{deck}</ol>{block(lang, cap=False)}</div>'
            f'<p class="manage-note">{e(c["note"])}</p></section>')

def block(lang, cap=True):
    t = T[lang]
    star = "M340,238 l9,19 21,3 -15,14 4,21 -19,-10 -19,10 4,-21 -15,-14 21,-3z"
    svg = f'''<svg class="venn" viewBox="0 0 680 560" role="img" aria-label="{e(t["aria"])}" font-family="inherit">
  <g class="v-c">
    <circle class="vc vf" data-c="f" cx="340" cy="200" r="150"/>
    <circle class="vc vd" data-c="d" cx="255" cy="345" r="150"/>
    <circle class="vc vv" data-c="v" cx="425" cy="345" r="150"/>
  </g>
  {_lbl(340, 112, t["F"], lang)}
  {_lbl(178, 392, t["D"], lang)}
  {_lbl(502, 392, t["V"], lang)}
  <path class="v-star" d="{star}"/>
  <text class="v-st" x="340" y="318">{e(t["star"])}</text>
  <text class="v-e" x="112" y="200">{e(t["fd"])}</text><path class="v-ar" d="M150,212 L215,252"/>
  <text class="v-e" x="568" y="200">{e(t["fv"])}</text><path class="v-ar" d="M530,212 L465,252"/>
  <text class="v-e" x="340" y="548">{e(t["dv"])}</text><path class="v-ar" d="M340,528 L340,470"/>
</svg>'''
    return f'<div class="venn-wrap">{svg}' + (f'<p class="venn-cap">{e(t["cap"])}</p>' if cap else '') + '</div>'
