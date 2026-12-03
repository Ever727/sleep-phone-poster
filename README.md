# Smartphone Use Before Bedtime and Sleep Quality

**Huang Chenyu, Qin Tieying, Luo Shichen, Cai Zixi**

**Tsinghua University · Group 1**

Methods and Key Insight illustration layout revision, 4 December 2026.

This poster presents the **62-response student survey only**. The supplied **900 × 1200 mm** canvas, bed, pillow, phone and original section regions are retained. The reference image informs the serif text hierarchy, unboxed figure interpretations and concise discussion. All four verified scientific figures, statistical values and poster wording are unchanged from the preceding version. Methods retains three rounded dashed panels joined by bold right arrows. The questionnaire icons are more compact; the analysis badges form a two-by-two grid above a wide, shallow research-direction cloud. The three workflow mascots are enlarged to 50 mm high and overlap the first panel’s lower-left, second panel’s upper-right and third panel’s lower-middle edges. The cloud points toward the third character. The Key Insight character is enlarged to 94 mm high and lowered by 21 mm.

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

Poster text, Methods labels and connectors, figure captions and plotted marks are native editable PowerPoint objects. Ungroup figures to edit individual labels, colors or marks. These are grouped vectors, not Excel-linked charts; regenerate from code for data changes. The official transparent Tsinghua emblem uses original vector paths in both PPTX and print PDF. Seven generated whale-girl illustrations are independent transparent pictures: three interact with the workflow panel edges, three retain the preceding frame-edge poses, and an enlarged magnifying-glass pose looks inward from the upper-right Key Insight edge. Fifteen colored cartoon pictograms are native editable vector objects: eight measured dimensions, three preparation actions and four research directions. The three dashed rounded panels, two filled arrows, colored preparation cards, statistical badges and pointed cloud are editable native shapes too.

Typography: Times New Roman for the poster narrative and headings, Arial for scientific plots. Title 80 pt; authors 44 pt; school 40 pt; Group 1 32 pt; module headings 44 pt; main prose 30–31 pt, Key Insight 29 pt; continuous figure captions 28 pt with bold topic leads; Methods panel headings 29.5 pt, preparation headings 23.5 pt with 19.5 pt supporting text, pictogram labels 20.5 pt and statistical badge labels 18.5–21.5 pt. The former Methods footer is removed. References remain 16 pt, one full-width line per entry, without a References heading. These sizes refer to the original 900 × 1200 mm print size. Printing smaller also reduces all type proportionally.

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

The preceding exact recomputation reproduced **84 rows** for n, effects, pointwise 95% CIs, p and q. This revision retains all analytical inputs, statistical tables and all four figures byte-for-byte from v23. The previous 6.19 mm legend-spacing adjustment is retained. The joint interaction and Wilson interval were verified separately. Original seeds and BH-FDR families are retained; selected poster figures are not a new test family. Pointwise CIs are not multiplicity-adjusted.

Reports: [exact reproduction](validation/recomputed/exact_reproduction.json), [native editability](validation/native_editability.json), [background audit](validation/background_source_audit.json), [final checks](validation/final_delivery_checks.json). Visual review uses LibreOffice and LaTeX PDF rendering, not an interactive Microsoft PowerPoint session.

Inputs are de-identified analytical rows. Raw submission timestamps, names, IP addresses and locations are excluded. Original synced project sources were not modified. The emblem comes from page 5 of the [official Tsinghua VIS manual](https://vi.tsinghua.edu.cn/download/VisualIdentity-cn.pdf). The university logo and supplied template remain subject to their owners’ rights. The poster’s literature references, distinct from design references, are listed in [References.txt](notes/References.txt).

## Methods source and completed study

The supplied [Methods document](sources/Smartphone_Use_and_Sleep_Method.pdf) contains a proposed questionnaire and early analysis plan. The poster uses its research logic while reporting the completed 62-response survey and the actual collected question wording. It does not claim that the proposed pilot, 20–30 target responses or external-data analyses were completed in this poster. The workflow follows three actions in three rounded dashed panels: **questionnaire and sample → prepare the data → exploratory analyses**, connected by two bold right arrows. The first groups eight questionnaire dimensions: phone use, activity type, sleep timing, perceived quality, stress, caffeine, late study/work and daytime sleepiness. The second contains three colored rounded cards: **Organize responses** (one record per participant), **Align units and scales** (make responses comparable for analysis), and **Check time consistency** (cross-check reported night-time durations). “Align units and scales” refers to the actual duration-unit harmonization and response coding; it does not claim z-score standardization. The third retains colored badges for correlations (Spearman ρ), group comparisons (Mann–Whitney U), adjusted models (regression and interaction) and multiple-testing correction (BH-FDR [3]), with a pointed cloud of time-budget, activity, context and sleepiness directions. These are examples, not an exhaustive account of all explorations. The former standalone sample count, formula and statistical footer remain absent. The full sample size remains in Motivation and Results, and score definitions and full methods remain in the notes, code and tables. Selected sleep items are project-specific and no standard PSQI total is computed. Stage interaction models adjust for stress, evening caffeine and late study/work. Detailed estimates remain in the statistical tables.

Character design follows the user-requested [whale-girl community resource](https://treapgogo.github.io/deepseek-whale-girl/). New poses were generated specifically for this poster; the university emblem remains the official vector source.

New illustration prompts and local-generation records are in [New_Illustration_Provenance.json](notes/New_Illustration_Provenance.json). The reference character sheet itself is not redistributed. [Methods detail](delivery/Methods_Detail.png) and [footer detail](delivery/Footer_Detail.png) provide enlarged layout previews.

## Team contribution and revised insights

Discussion wording is taken verbatim from [the supplied team member deck](sources/Team_Member_Sleep_Poster_Revised.pptx), with only line wrapping changed. The three Key Insight points cover context beyond duration, consistency in reported time, and daytime function. [The magnifying-glass character prompt and provenance](notes/Insight_Illustration_Provenance.json) record the built-in image-generation source. Native Methods pictograms are authored in `code/cartoon_icons.py`; they do not rely on generated text or data.
