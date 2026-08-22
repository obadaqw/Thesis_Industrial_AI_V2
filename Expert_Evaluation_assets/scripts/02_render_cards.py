#!/usr/bin/env python3
"""
02_render_cards.py — Render print-ready bilingual Case Cards from cases_master.json.

One card per A4 page. Card order follows the requested booklet version.
Nothing on a card discloses the verifier verdict, the tier, the test-split index,
the ground-truth photometric class, or whether a card repeats.

Usage:  python3 02_render_cards.py [A|B|C]
Output: materials/case_cards_v{V}.html   (+ .pdf if chromium is available)
        materials/practice_card.html
        materials/answer_key_DO_NOT_PRINT.csv
"""

import csv
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(os.path.join(ROOT, "data", "cases_master.json")))
OUT = os.path.join(ROOT, "materials")
os.makedirs(OUT, exist_ok=True)

AR, UNITS, ARC = M["arabic_names"], M["units"], M["arabic_classes"]
BY_UID = {c["uid"]: c for c in M["cards"]}

CSS = """
@page { size: A4; margin: 12mm; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Sans", Arial, sans-serif; margin:0; color:#111; }
.card { page-break-after: always; border:2px solid #222; padding:0; height:265mm;
        display:flex; flex-direction:column; }
.card:last-child { page-break-after: auto; }
.hdr { background:#222; color:#fff; padding:6px 10px; display:flex;
       justify-content:space-between; font-size:15pt; font-weight:bold; }
.blk { border-top:1px solid #999; padding:6px 10px; }
.blk h3 { margin:0 0 4px; font-size:9.5pt; letter-spacing:.06em; color:#444;
          text-transform:uppercase; display:flex; justify-content:space-between; }
table { width:100%; border-collapse:collapse; font-size:8.6pt; }
td, th { padding:1.6px 4px; border-bottom:1px solid #eee; }
th { background:#f4f4f4; text-align:left; font-size:8pt; }
.num { text-align:right; font-variant-numeric:tabular-nums; }
.ar { direction:rtl; color:#555; font-size:8pt; }
.two { display:flex; gap:10px; }
.two > div { flex:1; }
.cls { font-size:15pt; font-weight:bold; }
.conf { font-size:9pt; color:#444; }
.bar { height:11px; background:#c62828; display:inline-block; vertical-align:middle; }
.bar.pos { background:#c62828; } .bar.neg { background:#1565c0; }
.axis { position:relative; height:13px; }
.mid { position:absolute; left:50%; top:0; bottom:0; border-left:1px dotted #999; }
.adj th { background:#e8e8e8; }
.adj .d { font-weight:bold; }
.proj { display:flex; gap:14px; align-items:baseline; }
.note { font-size:7.5pt; color:#666; padding:4px 10px; }
.plain { font-size:8.4pt; color:#333; margin-top:3px; line-height:1.35; }
"""

PLAIN = {
    "Melt temperature": ("melt temperature", "درجة حرارة المصهور"),
    "Mold temperature": ("mold temperature", "درجة حرارة القالب"),
    "time_to_fill": ("fill time", "زمن الملء"),
    "ZDx - Plasticizing time": ("plasticizing time", "زمن اللدونة"),
    "ZUx - Cycle time": ("cycle time", "زمن الدورة"),
    "SKx - Closing force": ("closing force", "قوة الغلق"),
    "SKs - Clamping force peak value": ("clamping force peak", "ذروة قوة التثبيت"),
    "Ms - Torque peak value current cycle": ("torque peak", "ذروة العزم"),
    "Mm - Torque mean value current cycle": ("mean torque", "متوسط العزم"),
    "APSs - Specific back pressure peak value": ("back pressure peak", "ذروة الضغط الخلفي"),
    "APVs - Specific injection pressure peak value": ("injection pressure peak", "ذروة ضغط الحقن"),
    "CPn - Screw position at the end of hold pressure": ("screw position at end of hold", "موضع اللولب"),
    "SVo - Shot volume": ("shot volume", "حجم الحقنة"),
}


def fmt(v):
    return f"{v:,.3f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


def params_table(case):
    items = list(case["original_values"].items())
    half = (len(items) + 1) // 2
    cols = [items[:half], items[half:]]
    out = '<div class="two">'
    for col in cols:
        out += "<div><table><tr><th>Parameter / المُعامل</th><th>Value</th></tr>"
        for k, v in col:
            out += (f'<tr><td>{k}<br><span class="ar">{AR[k]}</span></td>'
                    f'<td class="num">{fmt(v)} {UNITS[k]}</td></tr>')
        out += "</table></div>"
    return out + "</div>"


def shap_block(case):
    adj = case["adjustments"]
    mx = max(abs(a["shap"]) for a in adj) or 1.0
    rows = ""
    for a in adj:
        w = abs(a["shap"]) / mx * 46
        pos = a["shap"] >= 0
        bar = (f'<div class="axis"><span class="mid"></span>'
               f'<span class="bar {"pos" if pos else "neg"}" style="width:{w:.1f}%;'
               f'margin-left:{50 if pos else 50 - w:.1f}%"></span></div>')
        rows += (f'<tr><td>{a["feature"]}<br><span class="ar">{AR[a["feature"]]}</span></td>'
                 f'<td style="width:55%">{bar}</td>'
                 f'<td class="num">{a["shap"]:+.3f}</td></tr>')
    names = ", ".join(PLAIN[a["feature"]][0] for a in adj)
    ar_names = "، ".join(PLAIN[a["feature"]][1] for a in adj)
    plain = (f'<div class="plain">The classification was driven mainly by '
             f'<b>{names}</b>. Red = pushed toward the assigned class; '
             f'blue = pushed away from it.'
             f'<br><span class="ar">استند التصنيف بشكل رئيسي إلى: <b>{ar_names}</b>. '
             f'الأحمر يدفع نحو التصنيف المُسنَد، والأزرق يدفع بعيداً عنه.</span></div>')
    return f"<table>{rows}</table>{plain}"


def adj_table(case):
    rows = ""
    for a in case["adjustments"]:
        rows += (f'<tr><td>{a["feature"]}<br><span class="ar">{AR[a["feature"]]}</span></td>'
                 f'<td class="num">{fmt(a["current"])}</td>'
                 f'<td class="num">{fmt(a["suggested"])}</td>'
                 f'<td class="num d">{a["delta"]:+.4f}</td>'
                 f'<td style="text-align:center">{a["direction"]}</td>'
                 f'<td>{a["unit"]}</td></tr>')
    return ('<table class="adj"><tr><th>Parameter / المُعامل</th><th>Current<br>الحالي</th>'
            '<th>Suggested<br>المقترح</th><th>Δ</th><th>Dir</th><th>Unit</th></tr>'
            f"{rows}</table>")


def render_card(n, card):
    c = card["case"]
    top = max(c["cf_proba"], key=c["cf_proba"].get)
    return f"""
<div class="card">
  <div class="hdr"><span>CASE CARD #{n}</span><span>بطاقة الحالة رقم {n}</span></div>

  <div class="blk"><h3><span>1 — Measured cycle</span><span class="ar">دورة الإنتاج المقاسة</span></h3>
    {params_table(c)}
  </div>

  <div class="blk"><h3><span>2 — System classification</span><span class="ar">تصنيف النظام</span></h3>
    <div class="proj">
      <span class="cls">{c['predicted_label']} / {ARC[c['predicted_label']]}</span>
      <span class="conf">Model confidence in this class:
        <b>{max(c['original_proba'].values()):.1%}</b> &nbsp;|&nbsp;
        Conforming confidence P(Acceptable)+P(Target):
        <b>{c['original_conforming_confidence']:.1%}</b></span>
    </div>
  </div>

  <div class="blk"><h3><span>3 — Why the system decided this</span><span class="ar">سبب التصنيف</span></h3>
    {shap_block(c)}
  </div>

  <div class="blk"><h3><span>4 — Recommended adjustments</span><span class="ar">التعديلات الموصى بها</span></h3>
    {adj_table(c)}
  </div>

  <div class="blk"><h3><span>5 — Projected result</span><span class="ar">النتيجة المتوقعة</span></h3>
    <div class="proj">
      <span class="cls">{top} / {ARC[top]}</span>
      <span class="conf">Conforming confidence after adjustment:
        <b>{c['cf_conforming_confidence']:.1%}</b>
        (was {c['original_conforming_confidence']:.1%})</span>
    </div>
  </div>

  <div class="note">Now complete the block marked <b>Case {n}</b> in your booklet.
    &nbsp;|&nbsp; <span class="ar">أكمل الآن الجزء المخصص للحالة {n} في الكرّاس.</span></div>
</div>"""


PRACTICE = """
<div class="card">
  <div class="hdr"><span>PRACTICE CARD — not scored</span><span class="ar">بطاقة تدريبية — غير محتسبة</span></div>
  <div class="blk"><h3><span>1 — Measured cycle</span><span class="ar">دورة الإنتاج المقاسة</span></h3>%s</div>
  <div class="blk"><h3><span>2 — System classification</span><span class="ar">تصنيف النظام</span></h3>
    <div class="proj"><span class="cls">Acceptable / مقبول</span>
    <span class="conf">Conforming confidence: <b>96.7%%</b></span></div></div>
  <div class="blk"><h3><span>3 — Why</span><span class="ar">السبب</span></h3>
    <div class="plain">This cycle already meets the quality threshold, so the system
    makes no recommendation. Cards in the study will all carry a recommendation.
    <br><span class="ar">هذه الدورة تحقق عتبة الجودة أصلاً، لذا لا يقدّم النظام أي توصية.
    أما بطاقات الدراسة فستتضمن جميعها توصيات.</span></div></div>
  <div class="blk"><h3><span>4 — Recommended adjustments</span><span class="ar">التعديلات</span></h3>
    <div class="plain">— none —</div></div>
  <div class="note">Use this card only to get familiar with the layout.</div>
</div>"""


def html_doc(body, title):
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title>"
            f"<style>{CSS}</style></head><body>{body}</body></html>")


def to_pdf(html_path):
    pdf = html_path.replace(".html", ".pdf")
    for exe in ("/opt/pw-browsers/chromium", "chromium", "chromium-browser",
                "google-chrome"):
        try:
            subprocess.run([exe, "--headless", "--no-sandbox", "--disable-gpu",
                            f"--print-to-pdf={pdf}", "--no-pdf-header-footer",
                            f"file://{html_path}"],
                           check=True, capture_output=True, timeout=120)
            return pdf
        except Exception:
            continue
    return None


def main():
    version = (sys.argv[1] if len(sys.argv) > 1 else "A").upper()
    order = M["booklet_versions"][version]

    body = "".join(render_card(i, BY_UID[uid]) for i, uid in enumerate(order, 1))
    p = os.path.join(OUT, f"case_cards_v{version}.html")
    open(p, "w").write(html_doc(body, f"Case Cards — Booklet Version {version}"))
    print("wrote", p, "->", to_pdf(p) or "(no PDF: chromium unavailable)")

    ex = BY_UID[order[0]]["case"]
    pp = os.path.join(OUT, "practice_card.html")
    open(pp, "w").write(html_doc(PRACTICE % params_table(ex), "Practice Card"))
    print("wrote", pp, "->", to_pdf(pp) or "(no PDF)")

    key = os.path.join(OUT, "answer_key_DO_NOT_PRINT.csv")
    with open(key, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["booklet_version", "card_position", "uid", "verifier_status",
                    "pair", "repeat_of", "test_index", "true_label"])
        for v, o in M["booklet_versions"].items():
            for i, uid in enumerate(o, 1):
                c = BY_UID[uid]
                w.writerow([v, i, uid, c["status"], c["pair"], c["repeat_of"] or "",
                            c["case"]["index"], c["case"]["true_label"]])
    print("wrote", key, "— keep this away from the session room")


if __name__ == "__main__":
    main()
