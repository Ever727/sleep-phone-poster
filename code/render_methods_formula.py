"""Typeset the Methods equation in LaTeX and export vector PDF/SVG assets."""
from pathlib import Path
import json
import subprocess
import fitz

ROOT = Path(__file__).resolve().parents[1]
source = r'''\documentclass{article}
\usepackage[paperwidth=180mm,paperheight=55mm,margin=0mm]{geometry}
\usepackage{xcolor,fontspec}
\setmainfont{Times New Roman}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\definecolor{ink}{HTML}{243B50}
\begin{document}
\color{ink}\fontsize{22bp}{26bp}\selectfont
\vspace*{2mm}
\noindent $\displaystyle
\begin{array}{@{}r@{\;}l@{}}
\multicolumn{2}{@{}l@{}}{\mbox{Difference} = \mbox{Reported sleep} - \mbox{Calculated sleep}}\\[4pt]
\mbox{Calculated sleep} &= \mbox{Time in bed}\\[-2pt]
&\quad- \mbox{Time to fall asleep}\\[-2pt]
&\quad- \mbox{Phone time in bed}
\end{array}
$
\end{document}
'''
tex = ROOT / 'latex/Methods_Sleep_Formula.tex'
tex.parent.mkdir(exist_ok=True)
if not tex.exists():
    tex.write_text(source)
subprocess.run(['tectonic', str(tex), '--outdir', str(ROOT / 'build')], check=True)
with fitz.open(ROOT / 'build/Methods_Sleep_Formula.pdf') as doc:
    assert len(doc) == 1
    page = doc[0]
    boxes = [fitz.Rect(s['bbox']) for b in page.get_text('dict')['blocks']
             if 'lines' in b for line in b['lines'] for s in line['spans']
             if s['text'].strip()]
    boxes += [d['rect'] for d in page.get_drawings()]
    box = fitz.Rect(boxes[0])
    for other in boxes[1:]:
        box |= other
    box += (-1, -1, 1, 1)
    page.set_cropbox(box & page.rect)
    pdf = ROOT / 'assets/Methods_Sleep_Formula.pdf'
    doc.save(pdf, garbage=4, deflate=True)
with fitz.open(pdf) as doc:
    page = doc[0]
    svg = page.get_svg_image(text_as_path=True)
    assert '<image' not in svg
    (ROOT / 'assets/Methods_Sleep_Formula.svg').write_text(svg)
    (ROOT / 'validation/methods_equation.json').write_text(json.dumps({
        'source': 'latex/Methods_Sleep_Formula.tex',
        'formula': 'D = S_reported - (T - L - P)',
        'displayed_in_full_words': True,
        'display_text': 'Difference = Reported sleep - Calculated sleep; Calculated sleep = Time in bed - Time to fall asleep - Phone time in bed',
        'calculated_sleep': 'T - L - P',
        'T': 'overnight interval between bedtime and the next rise time',
        'L': 'reported time to fall asleep after stopping phone use and other activities',
        'P': 'total reported phone use in bed',
        'units': 'minutes',
        'vector_only': True,
        'width_mm': page.rect.width * 25.4 / 72,
        'height_mm': page.rect.height * 25.4 / 72,
    }, indent=2))
    print(json.dumps({'formula_pdf': str(pdf), 'width_mm': page.rect.width * 25.4 / 72,
                      'height_mm': page.rect.height * 25.4 / 72}))
