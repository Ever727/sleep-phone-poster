# Smartphone Use and Sleep Quality

An exploratory student survey poster by **Huang Chenyu, Qin Tieying, Luo Shichen, Cai Zixi**, Tsinghua University. Final revision: 3 December 2026.

This edition uses the **62-response student survey only**. The supplied **900 × 1200 mm** canvas, bed, pillow, phone, seven original illustration regions and 65 native decorative icon shapes are preserved. Interior content comprises Introduction, a Methods flow, four Results figures, Discussion and Key message.

## Deliverables

- [Editable PowerPoint](exports/Sleep_Poster_Editable.pptx)
- [LaTeX print PDF](delivery/Sleep_Poster_Print.pdf)
- [Full poster preview](delivery/Sleep_Poster_Preview.png)
- [Four independent SVG, PDF and transparent 600 dpi PNG figures](figures/)
- [中文汇报解读](notes/中文汇报解读.txt)
- [Figure values, effect sizes, confidence intervals, p and q](tables/)
- [Design and source record](notes/Design_and_Sources.txt)

![Poster preview](delivery/Sleep_Poster_Preview.png)

## Findings

1. The derived time-budget difference is positive for 45/62 respondents. Its quality association does not pass FDR and weakens after sleep-duration adjustment. Shared arithmetic components prevent calling it an objective timing error.
2. Respondents reporting video have longer after-bed phone use: median 60 versus 12.5 min, Cliff’s δ = 0.685, q = 0.016. Other activity contrasts do not pass FDR. Multiple-choice activity groups overlap across rows.
3. Overall phone-duration associations with quality are close to zero. Subgroup directions differ, but all 12 heatmap cells fail their original FDR thresholds; the adjusted after-bed phone × stage interaction has p = 0.171.
4. Of 42 respondents reporting at least 7 hours and very/fairly good quality, 14 report weekly difficulty staying awake: 33.3%, Wilson 95% CI 21.0–48.4%. All 62 respondents remain visible. Seven hours is a descriptive threshold, not an individual clinical assessment.

Higher quality scores mean **poorer** quality: 0 very good to 3 very poor. Actual collected Question 6 does **not** impose a one-hour window, so Figure 3 correctly says **Before bed**. The collected XLSX headers take precedence over the earlier questionnaire draft. See [variable definitions](inputs/Questionnaire_Definitions.txt).

## Editing

Poster text, Methods arrows and plotted marks are native editable PowerPoint objects. Ungroup figures to edit individual labels, colors or marks. These are grouped vectors, **not Excel-linked charts**; regenerate from code for data changes. The scientific text and figures are vector, while decorations retain the original raster artwork. The official Tsinghua emblem is transparent.

The original bitmap is 1086 × 1448 px, about 31 ppi at full poster size. Its existing softness is retained to preserve the supplied artwork; scientific content remains independently sharp.

## Reproduction

Install the versions in `requirements.txt` in Python and make **Arial** available. Arial is not redistributed. From the repository root:

```sh
python -m pip install -r requirements.txt
python code/recompute_statistics.py
python code/draw_figures_1_2_3.py
python code/draw_figure4.py
python code/build_poster.py
```

The analysis verifies frozen results. Drawing writes figures and tables. The builder writes `exports/Sleep_Poster_Editable.pptx` and `latex/poster.tex` from one layout specification. Compile the print PDF with Tectonic and Arial:

```sh
cd latex
tectonic poster.tex
```

`assets/template_decorations.pdf` supplies the unchanged original artwork and decorative icons. It need not be regenerated for content changes. The inspected print export is already in `delivery/`.

## Verification and sources

Recomputation reproduced **84 rows exactly** for n, effects, pointwise 95% CIs, p and q. The joint interaction and Wilson interval were verified separately. Original seeds and BH-FDR families are retained; the four selected figures are not treated as a new test family. Pointwise CIs are not multiplicity-adjusted.

Reports: [exact reproduction](validation/recomputed/exact_reproduction.json), [editability and original decoration](validation/native_editability.json), [final export checks](validation/final_delivery_checks.json). Visual review used LibreOffice and LaTeX PDF rendering, not an interactive Microsoft PowerPoint session.

Inputs are de-identified analytical rows. Raw submission timestamps, names, IP addresses and locations are excluded. Original synced project files were not modified.

The emblem uses original paths from page 5 of the [official Tsinghua VIS manual](https://vi.tsinghua.edu.cn/download/VisualIdentity-cn.pdf); a source-page extract and provenance record are included. Typography follows relevant ranges in the [University of Calgary guide](https://grad.ucalgary.ca/sites/default/files/teams/3/academic-posters-updated-powerpoint.pdf), with readable sans-serif type and central Results consistent with [University of Florida guidance](https://brandcenter.phhp.ufl.edu/templates/research-posters/). Title: 80 pt; headings: 42–44 pt; body: 30 pt; captions: 24 pt; figure labels: approximately 24.5 pt in print.

BH-FDR: Benjamini Y, Hochberg Y. *JRSS B*. 1995;57:289–300. [doi:10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x). The university logo and supplied template remain subject to their owners’ rights.
