# Hoops Data Pipeline dossier: chapters + charts drawn from the pipeline's real exports (EN + AR)
import json
from html import escape as e
from pathlib import Path

D = Path(__file__).parent / "assets/data/hoops"
REPO = "https://github.com/rakha369/hoops-data-pipeline"
load = lambda n: json.loads((D / f"{n}.json").read_text())


def _line(rows, x, y, fmt, w=640, h=260, label="", lang="en", ymin=None, ymax=None, xlab=str):
    xs = [r[x] for r in rows]; ys = [r[y] for r in rows]
    lo = ymin if ymin is not None else min(ys); hi = ymax if ymax is not None else max(ys)
    L, R, T, B = 48, 16, 16, 34
    px = lambda i: L + (w - L - R) * i / (len(xs) - 1)
    py = lambda v: T + (h - T - B) * (1 - (v - lo) / (hi - lo))
    pts = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(ys))
    grid = "".join(f'<line class="hc-grid" x1="{L}" x2="{w-R}" y1="{py(g):.1f}" y2="{py(g):.1f}"/><text class="hc-ax" x="{L-8}" y="{py(g)+4:.1f}" text-anchor="end">{fmt(g)}</text>'
                   for g in [lo, (lo + hi) / 2, hi])
    step = max(1, len(xs) // 7)
    ticks = "".join(f'<text class="hc-ax" x="{px(i):.1f}" y="{h-10}" text-anchor="middle">{e(xlab(xs[i]))}</text>' for i in range(0, len(xs), step))
    dots = "".join(f'<g class="hc-pt"><circle cx="{px(i):.1f}" cy="{py(v):.1f}" r="9" class="hc-hit"/><circle cx="{px(i):.1f}" cy="{py(v):.1f}" r="4" class="hc-dot"/>'
                   f'<title>{e(xlab(xs[i]))}: {e(fmt(v))}</title></g>' for i, v in enumerate(ys))
    return (f'<svg class="hc" viewBox="0 0 {w} {h}" role="img" aria-label="{e(label)}" direction="ltr">{grid}{ticks}'
            f'<polyline class="hc-line" points="{pts}"/>{dots}</svg>')


T = {
 "en": dict(
   kind="Data pipeline", lede="An end-to-end data pipeline: 126,314 rows of basketball results turned into a validated DuckDB warehouse and analytics marts, with a quality gate that stops bad data.",
   meta=["Data Engineering", "Python · SQL · DuckDB", "Tests + CI", "Dec 2026"],
   stack=["Python", "SQL", "DuckDB", "Parquet", "pytest", "GitHub Actions", "ETL"],
   brief=("Brief", "Make raw game data trustworthy.",
          "<p>At RakTech Sports we analyse basketball for clubs and players. Analysis is only as good as the data under it, so I built the data side properly: a pipeline that takes 69 seasons of public professional basketball results (1946–2015), checks them, models them and serves them as clean tables any analyst or dashboard can use.</p>"),
   flow=("Pipeline", "Five steps, each one testable.", [
          ("Extract", "Download once, write atomically, record size and SHA-256."),
          ("Load", "Into DuckDB with an explicit 23-column schema, no type guessing."),
          ("Quality gate", "10 SQL checks must return zero rows, or the run stops."),
          ("Model", "Star schema: one fact row per game, franchise and season dimensions."),
          ("Serve", "Five analytics marts exported to JSON and Parquet.")]),
   quality=("Quality", "Bad data never reaches a chart.",
          "<p>Every check is a SQL query that must return nothing: no null keys, exactly two mirrored rows per game, both copies agree on the score, the result matches the score, probabilities sit between 0 and 1, ratings stay in range, every venue and date is valid.</p>"
          "<p><b>A real bug, caught on the first run:</b> 530 rows had a comma inside a quoted note (“at Hartford, CT”), which breaks naive CSV parsing. I fixed the loader and added a test so it stays fixed. Seven tests now cover the loader, the gate (clean data plus four kinds of broken data) and a full end-to-end run.</p>"),
   ins=("Insights", "What the marts show.", "Home teams’ win rate by decade", "Average total points per game, by season",
        "Home court is worth less than it used to be: home teams won 64.8% of games in the 1980s and 59.5% in the 2010s.",
        "Scoring peaked at 237.5 points a game in 1962, bottomed out in the late 1990s, and was back to 200 by 2015.",
        "Biggest upsets (pre-game win probability)", ["Date", "Winner", "Loser", "Score", "Chance"]),
   code=("Code", "Read it, run it.",
          "Open the repository on GitHub", "Clone it, install two packages, and the whole pipeline runs in about 2.3 seconds, download included. GitHub Actions re-runs the tests and the pipeline on every push and every week."),
   numbers=[("126,314", "raw rows"), ("63,157", "games modelled"), ("10", "quality checks"), ("~2.3 s", "full run")],
   src='Data: FiveThirtyEight NBA Elo, CC BY 4.0.'),
 "ar": dict(
   kind="Data pipeline", lede="Pipeline بيانات كامل: 126,314 صف من نتايج مباريات كرة السلة تتحوّل لمستودع DuckDB متحقَّق منه وجداول تحليلية، وفيه بوابة جودة توقف أي داتا غلط.",
   meta=["هندسة بيانات", "Python · SQL · DuckDB", "اختبارات + CI", "ديسمبر 2026"],
   stack=["Python", "SQL", "DuckDB", "Parquet", "pytest", "GitHub Actions", "ETL"],
   brief=("الفكرة", "نخلّي داتا المباريات الخام شي نعتمد عليه.",
          "<p>في RakTech Sports نحلّل كرة السلة حق الأندية واللاعبين، والتحليل قوّته من قوّة الداتا اللي تحته. فبنيت جانب الداتا صح: pipeline ياخذ نتايج 69 موسم من كرة السلة الاحترافية (1946–2015) من مصدر مفتوح، يتحقق منها، ويرتّبها في نموذج بيانات، ويقدّمها كجداول نظيفة لأي محلّل أو داشبورد.</p>"),
   flow=("الـPipeline", "خمس خطوات، وكل وحدة لها اختبار.", [
          ("Extract", "تحميل مرة وحدة، كتابة آمنة، وتسجيل الحجم والـSHA-256."),
          ("Load", "لـDuckDB بـschema صريحة من 23 عمود، بدون تخمين أنواع."),
          ("Quality gate", "10 فحوصات SQL لازم ترجع صفر صفوف، وإلا التشغيل يوقف."),
          ("Model", "Star schema: صف fact واحد لكل مباراة، وأبعاد للفرق والمواسم."),
          ("Serve", "خمس جداول تحليلية (marts) تطلع JSON وParquet.")]),
   quality=("الجودة", "الداتا الغلط ما توصل لأي رسم.",
          "<p>كل فحص استعلام SQL لازم ما يرجّع شي: ما في مفاتيح فاضية، كل مباراة لها صفّين بالضبط، الصفّين متفقين على النتيجة، الفوز والخسارة مطابقين للنتيجة، الاحتمالات بين 0 و1، التقييمات في حدودها، وكل ملعب وتاريخ صحيح.</p>"
          "<p><b>Bug حقيقي انمسك من أول تشغيل:</b> 530 صف فيهم فاصلة داخل ملاحظة بين علامات تنصيص («at Hartford, CT»)، وهذا يكسر أي قراءة CSV بسيطة. صلّحت الـloader وزدت اختبار عسب ما يرجع. والحين فيه 7 اختبارات تغطي الـloader، والبوابة (داتا سليمة وأربع أنواع داتا خربانة)، وتشغيل كامل من البداية للنهاية.</p>"),
   ins=("النتايج", "شو تقول الجداول.", "نسبة فوز صاحب الأرض حسب العقد", "متوسط مجموع النقاط في المباراة، حسب الموسم",
        "اللعب على أرضك صار يفرق أقل: أصحاب الأرض فازوا بـ64.8% من المباريات في الثمانينات، وبـ59.5% في العقد الأول بعد 2010.",
        "التسجيل وصل قمّته 237.5 نقطة في المباراة سنة 1962، ونزل لأقل شي آخر التسعينات، ورجع لـ200 في 2015.",
        "أكبر المفاجآت (فرصة الفوز قبل المباراة)", ["التاريخ", "الفايز", "الخسران", "النتيجة", "الفرصة"]),
   code=("الكود", "اقرأه وشغّله.",
          "افتح الـrepository على GitHub", "تسوّي clone، تنزّل حزمتين، والـpipeline كامل يشتغل في حوالي 2.3 ثانية مع التحميل. وGitHub Actions يعيد الاختبارات والتشغيل مع كل push وكل أسبوع."),
   numbers=[("126,314", "صف خام"), ("63,157", "مباراة في النموذج"), ("10", "فحوصات جودة"), ("~2.3 ث", "تشغيل كامل")],
   src="الداتا: FiveThirtyEight NBA Elo، رخصة CC BY 4.0."),
}


def project(lang):
    t = T[lang]
    ha = load("home_advantage_by_decade"); sc = load("scoring_by_season"); up = load("biggest_upsets")[:5]
    nums = "".join(f'<div class="hd-num"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in t["numbers"])
    flow = "".join(f'<li class="hd-step{" is-gate" if i == 2 else ""}"><span>{i+1:02d}</span><b>{e(a)}</b><p>{e(b)}</p></li>' for i, (a, b) in enumerate(t["flow"][2]))
    pct = lambda v: f"{v*100:.0f}%" if abs(v * 100 - round(v * 100)) < 1e-9 else f"{v*100:.1f}%"
    c1 = _line(ha, "decade", "home_win_pct", pct, label=t["ins"][2], ymin=.55, ymax=.70, xlab=lambda d: f"{d}s")
    c2 = _line(sc, "season", "avg_total_points", lambda v: f"{v:.0f}", label=t["ins"][3], ymin=130, ymax=250)
    th = "".join(f"<th>{e(h)}</th>" for h in t["ins"][7])
    tr = "".join(f'<tr><td>{r["game_date"]}</td><td>{e(r["winner"])}</td><td>{e(r["loser"])}</td><td>{r["winner_pts"]}–{r["loser_pts"]}</td><td>{r["winner_prob"]*100:.1f}%</td></tr>' for r in up)
    hidden = lambda rows, a, b, f: "<table class='hd-table'>" + "".join(f"<tr><td>{r[a]}</td><td>{f(r[b])}</td></tr>" for r in rows) + "</table>"
    more = "Data table" if lang == "en" else "جدول الداتا"
    chapters = [
        ("brief", t["brief"][0], t["brief"][1], f'<div class="hd-nums">{nums}</div>' + t["brief"][2]),
        ("pipeline", t["flow"][0], t["flow"][1], f'<ol class="hd-flow">{flow}</ol>'),
        ("quality", t["quality"][0], t["quality"][1], t["quality"][2]),
        ("insights", t["ins"][0], t["ins"][1],
         f'<figure class="hd-chart"><figcaption>{e(t["ins"][2])}</figcaption>{c1}<p>{e(t["ins"][4])}</p><details><summary>{more}</summary>{hidden(ha, "decade", "home_win_pct", pct)}</details></figure>'
         f'<figure class="hd-chart"><figcaption>{e(t["ins"][3])}</figcaption>{c2}<p>{e(t["ins"][5])}</p><details><summary>{more}</summary>{hidden(sc, "season", "avg_total_points", lambda v: v)}</details></figure>'
         f'<figure class="hd-chart"><figcaption>{e(t["ins"][6])}</figcaption><div class="hd-scroll"><table class="hd-table hd-upsets" dir="ltr"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div></figure>'
         f'<p class="hd-src">{e(t["src"])}</p>'),
        ("code", t["code"][0], t["code"][1],
         f'<p>{e(t["code"][3])}</p><a class="primary-action hd-repo" href="{REPO}" target="_blank" rel="noopener">{e(t["code"][2])} →</a>'),
    ]
    return dict(slug="hoops-data", name="Hoops Data Pipeline", mark="HD", kind=t["kind"], lede=t["lede"],
                meta=t["meta"], stack=t["stack"], chapters=chapters)
