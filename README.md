# Smartphone Use Before Bedtime and Sleep Quality

**Huang Chenyu, Qin Tieying, Luo Shichen, Cai Zixi**

**Tsinghua University · Group 1**

Motivation and legend-spacing revision, 3 December 2026.

This poster presents the **62-response student survey only**. The supplied **900 × 1200 mm** canvas, bed, pillow, phone and original section regions are retained. The new reference image informs the serif text hierarchy, unboxed figure interpretations and concise discussion. All scientific values are unchanged. The activity-plot legend is lowered by 6.19 mm at poster size. The opening section is now Motivation and contains only the approved background, question and approach.

## Deliverables

- [Editable PowerPoint](exports/Sleep_Poster_Editable.pptx)
- [LaTeX print PDF](delivery/Sleep_Poster_Print.pdf)
- [Full poster preview](delivery/Sleep_Poster_Preview.png)
- [Four independent SVG, PDF and transparent 600 dpi PNG figures](figures/)
- [中文汇报解读](notes/中文汇报解读.txt)
- [Values, effect sizes, 95% confidence intervals, p and q](tables/)
- [Full references and claim mapping](notes/References.txt)
- [Design and source record](notes/Design_and_Sources.txt)

![Poster preview](delivery/Sleep_Poster_Preview.png)

## Findings

1. The derived time-budget difference is positive for 45/62 respondents. Its quality association does not pass FDR and weakens after sleep-duration adjustment. Shared arithmetic components prevent calling it an objective timing error.
2. Respondents reporting video have longer after-bed phone use: median 60 versus 12.5 min, Cliff’s δ = 0.685, q = 0.016. Other plotted activity contrasts do not pass FDR. Activity count is associated with phone duration (ρ = 0.404, q = 0.0092), while the video–quality association is small. Multiple-choice activity groups overlap across rows.
3. Overall phone-duration associations with quality are close to zero. Subgroup directions differ, but all 12 heatmap cells fail their original FDR thresholds; the adjusted after-bed phone × stage interaction has p = 0.171.
4. Of 42 respondents reporting at least 7 hours and very/fairly good quality, 14 report weekly difficulty staying awake: 33.3%, Wilson 95% CI 21.0–48.4%. All 62 respondents remain visible. Seven hours is a descriptive threshold, not an individual clinical assessment.

Higher quality scores mean **poorer** quality: 0 very good to 3 very poor. Actual collected Question 6 does **not** impose a one-hour window, so Figure 3 says **Before bed**. The collected XLSX headers take precedence over the earlier questionnaire draft. See [variable definitions](inputs/Questionnaire_Definitions.txt).

## Editing and print quality

Poster text, Methods labels and connectors, figure captions and plotted marks are native editable PowerPoint objects. Ungroup figures to edit individual labels, colors or marks. These are grouped vectors, not Excel-linked charts; regenerate from code for data changes. The official transparent Tsinghua emblem uses original vector paths in both PPTX and print PDF. Six generated whale-girl illustrations are independent transparent pictures: three illustrate the workflow and three interact with the original frame edges. Four new poses were generated in this revision; the phone and sleeping poses were enlarged.

Typography: Times New Roman for the poster narrative and headings, Arial for scientific plots. Title 80 pt; authors 44 pt; school 40 pt; Group 1 32 pt; module headings 44 pt; main prose 30–31 pt; continuous figure captions 28 pt with bold topic leads; Methods headings 30 pt, diagram labels 19.5–28 pt and statistical notes 20 pt. References remain 16 pt, one full-width line per entry, without a References heading. These sizes refer to the original 900 × 1200 mm print size. Printing smaller also reduces all type proportionally.

The original SVG and PDF **contain a 1086 × 1448 px bitmap illustration**. This revision fixes the earlier JPEG conversion: original background pixels are embedded with lossless compression, with equality checked against the source. Preserving them does not create missing detail; the decoration remains about 31 ppi at full poster size. Text, plots, diagrams and the university emblem remain vector. The generated whale-girl decorations are high-resolution transparent PNGs; see its [provenance and prompt](notes/Illustration_Provenance.txt).

## Reproduction

Install the versions in `requirements.txt`, make **Times New Roman and Arial** available, and install LibreOffice, Tectonic and Poppler (`pdftoppm`). Fonts are not redistributed. From the repository root:

```sh
python -m pip install -r requirements.txt
python code/recompute_statistics.py
python code/draw_figures_1_2_3.py
python code/draw_figure4.py
python code/build_poster.py
python code/export_poster.py
```

Analysis writes only `validation/recomputed/` and verifies frozen results. Drawing writes figures and tables. The builder writes the editable PPTX and matching LaTeX from one layout. The exporter regenerates the original decorations with **lossless compression and no resolution reduction**, compiles the print PDF, and renders the preview. Use the included `assets/template_decorations_lossless.pdf` when compiling LaTeX directly without changing section heading positions.

## Verification and sources

The preceding exact recomputation reproduced **84 rows** for n, effects, pointwise 95% CIs, p and q. This revision retains analytical inputs, statistics and tables byte-for-byte. Figures 1, 3 and 4 are also byte-identical; Figure 2 changes only legend position, with plotted values and all other visible geometry verified unchanged. The joint interaction and Wilson interval were verified separately. Original seeds and BH-FDR families are retained; selected poster figures are not a new test family. Pointwise CIs are not multiplicity-adjusted.

Reports: [exact reproduction](validation/recomputed/exact_reproduction.json), [native editability](validation/native_editability.json), [background audit](validation/background_source_audit.json), [final checks](validation/final_delivery_checks.json). Visual review uses LibreOffice and LaTeX PDF rendering, not an interactive Microsoft PowerPoint session.

Inputs are de-identified analytical rows. Raw submission timestamps, names, IP addresses and locations are excluded. Original synced project sources were not modified. The emblem comes from page 5 of the [official Tsinghua VIS manual](https://vi.tsinghua.edu.cn/download/VisualIdentity-cn.pdf). The university logo and supplied template remain subject to their owners’ rights. The poster’s literature references, distinct from design references, are listed in [References.txt](notes/References.txt).

## Methods source and completed study

The supplied [Methods document](sources/Smartphone_Use_and_Sleep_Method.pdf) contains a proposed questionnaire and early analysis plan. The poster uses its research logic while reporting the completed 62-response survey and the actual collected question wording. It does not claim that the proposed pilot, 20–30 target responses or external-data analyses were completed in this poster. The workflow follows three actions: **questionnaire and sample → data preparation → four exploratory analyses**. The first step uses a sample tree with the actual counts (12 undergraduate, 13 master's and 37 doctoral students), plus pictograms for phone, sleep and daytime function. The second displays hours × 60 → minutes, the four-point quality coding, and the exact derived time-budget formula. The third uses four labeled pictogram branches corresponding to the four scientific figures. The pictograms are conceptual labels, not additional result plots or invented data. Selected sleep items are project-specific and no standard PSQI total is computed. Stage interaction models adjust for stress, evening caffeine and late study/work. Detailed estimates remain in the statistical tables.

Character design follows the user-requested [whale-girl community resource](https://treapgogo.github.io/deepseek-whale-girl/). New poses were generated specifically for this poster; the university emblem remains the official vector source.

New illustration prompts and local-generation records are in [New_Illustration_Provenance.json](notes/New_Illustration_Provenance.json). The reference character sheet itself is not redistributed. [Methods detail](delivery/Methods_Detail.png) and [footer detail](delivery/Footer_Detail.png) provide enlarged layout previews.
