#!/usr/bin/env python3
"""
06_admin_forms.py — Print-ready administration forms for the session.

Produces the paperwork the run protocol calls for but the questionnaire booklet
does not contain: the researcher's session log, the post-session debrief sheet
(bilingual, handed over only after the booklet is sealed), and the recruitment
log template.

Usage:  python3 06_admin_forms.py
Output: materials/session_log_sheet.html/.pdf
        materials/debrief_sheet.html/.pdf
        materials/recruitment_log.csv
"""

import csv
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "materials")
os.makedirs(OUT, exist_ok=True)

CSS = """
@page { size: A4; margin: 16mm; }
body { font-family:"DejaVu Sans",Arial,sans-serif; font-size:10pt; color:#111; line-height:1.45; }
h1 { font-size:15pt; margin:0 0 2px; }
h2 { font-size:11pt; margin:14px 0 5px; border-bottom:1px solid #bbb; padding-bottom:2px; }
.sub { color:#555; font-size:9pt; margin-bottom:10px; }
table { width:100%; border-collapse:collapse; font-size:9.5pt; margin:6px 0; }
td,th { border:1px solid #999; padding:5px 6px; vertical-align:top; }
th { background:#f0f0f0; text-align:left; }
.fill { height:26px; }
.ar { direction:rtl; text-align:right; }
.box { border:1px solid #999; padding:8px 10px; margin:8px 0; }
.warn { border:2px solid #B03A2E; padding:8px 10px; margin:10px 0; background:#fdf3f2; }
ul { margin:4px 0 4px 18px; padding:0; }
li { margin:2px 0; }
.sig { margin-top:22px; display:flex; gap:30px; }
.sig div { flex:1; border-top:1px solid #333; padding-top:4px; font-size:9pt; }
"""

SESSION_LOG = """
<h1>Session Log Sheet</h1>
<div class="sub">Researcher-completed. One per session. Fill in immediately after the
session, not later the same day. Store with the response booklets, apart from consent forms.</div>

<table>
<tr><th style="width:32%">Participant number</th><td class="fill"></td>
    <th style="width:18%">Date</th><td class="fill"></td></tr>
<tr><th>Start time</th><td class="fill"></td><th>End time</th><td class="fill"></td></tr>
<tr><th>Booklet version (A / B / C)</th><td class="fill"></td>
    <th>Language column used</th><td class="fill"></td></tr>
<tr><th>Location (facility / university / other)</th><td colspan="3" class="fill"></td></tr>
<tr><th>Cards completed (of 12)</th><td class="fill"></td>
    <th>Break taken</th><td class="fill"></td></tr>
</table>

<h2>Session conduct</h2>
<table>
<tr><th style="width:62%">Item</th><th>Yes / No — detail</th></tr>
<tr><td>Interruptions (phone, production call, third party entering)</td><td class="fill"></td></tr>
<tr><td>Participant noticed that a card repeated</td><td class="fill"></td></tr>
<tr><td>Participant asked whether the recommendations had been checked / verified</td><td class="fill"></td></tr>
<tr><td>Q1–Q3 researcher-transcribed rather than participant-written</td><td class="fill"></td></tr>
<tr><td>Participant recognised the dataset or product (road lenses)</td><td class="fill"></td></tr>
<tr><td>Booklet sealed in the participant's presence</td><td class="fill"></td></tr>
<tr><td>Debrief sheet handed over after sealing</td><td class="fill"></td></tr>
<tr><td>Participant asked for a results summary</td><td class="fill"></td></tr>
</table>

<h2>Anything said in the room that could have influenced the answers</h2>
<div class="warn"><b>Including anything the researcher said and should not have.</b>
This field is what keeps the study honest. An empty box here on every sheet in the
set is not credible — write what actually happened.</div>
<div class="box" style="height:78px"></div>

<h2>Observations</h2>
<div class="box" style="height:78px"></div>

<div class="sig"><div>Researcher signature</div><div>Date</div></div>
"""

DEBRIEF = """
<h1>Study Debrief &nbsp;|&nbsp; <span class="ar">إفادة ما بعد الدراسة</span></h1>
<div class="sub">Hand this over only AFTER the booklet has been sealed.
&nbsp;|&nbsp; يُسلَّم هذا النموذج بعد إغلاق الكرّاس فقط.</div>

<h2>What was held back, and why</h2>
<p>You were not told that a second, independently trained model checks every
recommendation the system produces. Some of the cards you saw carried a
recommendation that this second model agreed with; the rest carried one it did not.
You were not told which was which, because knowing would have shaped your ratings
around my design rather than around your own professional judgement.</p>

<p class="ar">لم يُذكر لك أثناء الجلسة أن هناك نموذجاً ثانياً مُدرَّباً بشكل مستقل يقوم
بفحص كل توصية يُنتجها النظام. بعض البطاقات التي راجعتها حملت توصيات وافق عليها هذا
النموذج الثاني، والبعض الآخر حمل توصيات لم يوافق عليها. ولم يُوضَّح لك أيٌّ من أيّ،
لأن معرفة ذلك كانت ستوجّه تقييماتك نحو تصميم الدراسة بدلاً من حكمك المهني.</p>

<h2>Why it matters</h2>
<p>On the full held-out test data the system produces roughly 140 corrective
recommendations, and the independent model confirms only a small fraction of them.
The question this thesis asks is whether an experienced engineer can tell those two
kinds apart simply by reading them. Whatever you answered today is a real answer to
that question — <b>including if you rated them all much the same, which is itself
the finding.</b></p>

<p class="ar">على بيانات الاختبار الكاملة، يُنتج النظام نحو 140 توصية تصحيحية،
ولا يؤكّد النموذج المستقل سوى نسبة صغيرة منها. والسؤال الذي تطرحه هذه الرسالة هو:
هل يستطيع مهندس ذو خبرة أن يميّز بين النوعين بمجرد قراءتهما؟ وأي إجابة قدّمتها اليوم
هي إجابة حقيقية على هذا السؤال — <b>بما في ذلك إن كنت قد قيّمتها جميعاً بدرجات
متقاربة، فذلك في حد ذاته نتيجة.</b></p>

<div class="warn">
<b>Nothing on any card you saw is a verified machine instruction. Please do not take
any of it to a machine.</b><br>
<span class="ar"><b>لا شيء مما ورد في البطاقات يُعدّ تعليمات تشغيل مُتحقَّقاً منها.
يُرجى عدم تطبيق أي منها على آلة فعلية.</b></span>
</div>

<h2>Your data</h2>
<ul>
<li>Your answers are recorded against a participant number only. Your name and your
employer appear nowhere in the thesis or in any publication from it.</li>
<li>Your employer will not be told whether you took part or what you answered.</li>
<li>You may still withdraw. If you want your booklet destroyed, contact me and give
me the participant number on your consent form — no reason needed.</li>
</ul>
<ul class="ar">
<li>تُسجَّل إجاباتك مقابل رقم مشارك فقط، ولن يظهر اسمك أو اسم جهة عملك في الرسالة
أو في أي منشور ناتج عنها.</li>
<li>لن يُبلَّغ صاحب العمل بمشاركتك أو بمحتوى إجاباتك.</li>
<li>يمكنك الانسحاب لاحقاً. لإتلاف الكرّاس، تواصل معي مع ذكر رقم المشارك المدوَّن
على نموذج الموافقة، دون الحاجة إلى إبداء أي سبب.</li>
</ul>

<h2>Questions or a copy of the results</h2>
<p>Researcher: Eng. Obadah AlQawasema — Intelligent Systems Master Program,
Palestine Polytechnic University. &nbsp;Contact: ____________________<br>
Supervisor: ____________________</p>
<p>Thank you — the disagreements you recorded are more useful to this work than the
agreements. &nbsp;|&nbsp;
<span class="ar">شكراً لك — إن اعتراضاتك المهنية أنفع لهذا البحث من موافقتك.</span></p>
"""


def doc(body, title):
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title>"
            f"<style>{CSS}</style></head><body>{body}</body></html>")


def to_pdf(path):
    pdf = path.replace(".html", ".pdf")
    for exe in ("/opt/pw-browsers/chromium", "chromium", "chromium-browser"):
        try:
            subprocess.run([exe, "--headless", "--no-sandbox", "--disable-gpu",
                            f"--print-to-pdf={pdf}", "--no-pdf-header-footer",
                            f"file://{path}"], check=True, capture_output=True,
                           timeout=120)
            return pdf
        except Exception:
            continue
    return None


def main():
    for name, body, title in (("session_log_sheet", SESSION_LOG, "Session Log Sheet"),
                              ("debrief_sheet", DEBRIEF, "Study Debrief")):
        p = os.path.join(OUT, f"{name}.html")
        open(p, "w", encoding="utf-8").write(doc(body, title))
        print("wrote", p, "->", to_pdf(p) or "(no PDF)")

    p = os.path.join(OUT, "recruitment_log.csv")
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date_contacted", "facility_or_institution", "route",
                    "contact_role", "n_invited", "n_agreed", "outcome",
                    "reason_if_declined", "participant_codes_assigned", "notes"])
    print("wrote", p)


if __name__ == "__main__":
    main()
