# Smartphone Use Before Bedtime and Sleep Quality

**Huang Chenyu, Qin Tieying, Luo Shichen, Cai Zixi**

**Tsinghua University**

Contact: **cy-huang22@mails.tsinghua.edu.cn**

Inset Methods frames and a concise statistical footnote, 6 December 2026.

This poster presents the **62-response student survey only**. The supplied **900 × 1200 mm** canvas, original section regions, bed, pillow and phone are retained. Methods now pairs eight questionnaire dimensions with four illustrated research topics. The LaTeX equation is retained. Both dashed frames now sit inside the original Methods module, clear of its title bar and lower bevel. All method labels stay at 22 pt and share the same offset from their card bottom. The five activities occupy two short rows above side-by-side selection groups and total in-bed phone time. Header cartoons have reserved clear space above the content. The sleepiness criteria explicitly name sleep duration (At least 7 hours) and sleep quality (Very good or fairly good). A small shared Methods footnote identifies BH-FDR correction; the former full-width banner is removed. The Questionnaire icons retain pastel backgrounds with clearer inner margins. The lower-middle character stays below the analytical content. The left Methods character moves down to leave the correction footnote clear. The five bedtime activities are listed explicitly: Video, Study/work, Reading/browsing, Social/messaging and Gaming. The first method label reads “Spearman correlation with sleep quality”. Methods and the Results heatmap use the requested labels overall, undergraduate, master and doctor, with no “students” suffix. The poster uses **Daytime sleepiness** for the questionnaire's difficulty-staying-awake item. Motivation increases from 30 to 36 pt, and the supplied email replaces Group 1. All statistical values, Results captions, team Discussion and approved Key Insight remain unchanged. All four scientific figures remain unchanged in this spacing revision. Results-caption revisions are a separate pending step.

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

Poster text, Methods labels and connectors, figure captions and plotted marks are native editable PowerPoint objects. Ungroup figures to edit individual labels, colors or marks. These are grouped vectors, not Excel-linked charts; regenerate from code for data changes. The official transparent Tsinghua emblem uses original vector paths in both PPTX and print PDF. Seven generated whale-girl illustrations are independent transparent pictures: three interact with the workflow panel edges (presenter at lower left, questionnaire at lower middle, laptop at upper right), three retain the preceding frame-edge poses (the upper phone pose moves 10 mm upward for clearance), and an enlarged magnifying-glass pose looks inward from the upper-right Key Insight edge. Fifteen colored cartoon pictograms are native editable vector objects covering measured dimensions, topic headings and analytical diagrams. The two dashed rounded panels, workflow arrow, four analysis cards and diagram connectors are editable native shapes. The formula is compiled with LaTeX, then included as grouped vector outlines in PPTX and vector PDF in print. It stays sharp when enlarged, but is not a native PowerPoint equation: edit `latex/Methods_Sleep_Formula.tex` and rerun its renderer to change the formula.

Typography: Times New Roman for the poster narrative and headings, Arial for scientific plots. Title 80 pt; authors 44 pt; school 40 pt; contact email 32 pt; module headings 44 pt; Motivation 36 pt, other main prose 30–31 pt, Key Insight 29 pt; continuous figure captions 28 pt with bold topic leads; Methods questionnaire heading 34 pt, analysis headings 27 pt, short diagram labels 21.5–23 pt and four uniformly aligned 22 pt method labels, questionnaire labels 22.5 pt and the shared BH-FDR footnote 20 pt. The LaTeX formula occupies 100 mm in width, with conventional mathematical subscripts. The former Methods footer is removed. References remain 16 pt, one full-width line per entry, without a References heading. These sizes refer to the original 900 × 1200 mm print size. Printing smaller also reduces all type proportionally.

The original SVG and PDF **contain a 1086 × 1448 px bitmap illustration**. This revision fixes the earlier JPEG conversion: original background pixels are embedded with lossless compression, with equality checked against the source. Preserving them does not create missing detail; the decoration remains about 31 ppi at full poster size. Text, plots, diagrams and the university emblem remain vector. The generated whale-girl decorations are high-resolution transparent PNGs; see its [provenance and prompt](notes/Illustration_Provenance.txt).

## Reproduction

Install the versions in `requirements.txt`, make **Times New Roman and Arial** available, and install LibreOffice, Tectonic and Poppler (`pdftoppm`). Fonts are not redistributed. From the repository root:

```sh
python -m pip install -r requirements.txt
python code/recompute_statistics.py
python code/draw_figures_1_2_3.py
python code/draw_figure4.py
python code/render_methods_formula.py
python code/build_poster.py
python code/export_poster.py
```

Analysis writes only `validation/recomputed/` and verifies frozen results. Drawing writes figures and tables. The formula renderer compiles its editable LaTeX source and creates a cropped vector PDF and SVG. The builder writes the editable PPTX and matching LaTeX from one layout. The exporter regenerates the original decorations with **lossless compression and no resolution reduction**, compiles the print PDF, and renders the preview. Use the included `assets/template_decorations_lossless.pdf` when compiling LaTeX directly without changing section heading positions.

## Verification and sources

The preceding exact recomputation reproduced **84 rows** for n, effects, pointwise 95% CIs, p and q. This revision retains all analytical inputs, statistical tables and all four figures byte-for-byte from v29. Checks include full dashed-stroke containment inside a conservative inset of the original template module, independent text-frame overlap, header-icon clearance, and exported glyph and character overlap. The previous 6.19 mm legend-spacing adjustment is retained. The joint interaction and Wilson interval were verified separately. Original seeds and BH-FDR families are retained; selected poster figures are not a new test family. Pointwise CIs are not multiplicity-adjusted.

Reports: [exact reproduction](validation/recomputed/exact_reproduction.json), [native editability](validation/native_editability.json), [background audit](validation/background_source_audit.json), [final checks](validation/final_delivery_checks.json). Visual review uses LibreOffice and LaTeX PDF rendering, not an interactive Microsoft PowerPoint session.

Inputs are de-identified analytical rows. Raw submission timestamps, names, IP addresses and locations are excluded. Original synced project sources were not modified. The emblem comes from page 5 of the [official Tsinghua VIS manual](https://vi.tsinghua.edu.cn/download/VisualIdentity-cn.pdf). The university logo and supplied template remain subject to their owners’ rights. The poster’s literature references, distinct from design references, are listed in [References.txt](notes/References.txt).

## Methods source and completed study

The supplied [Methods document](sources/Smartphone_Use_and_Sleep_Method.pdf) contains a proposed questionnaire and early analysis plan. The poster uses its research logic while reporting the completed 62-response survey and actual collected wording. No standard PSQI total is computed. Methods retains the eight questionnaire dimensions and expands the analysis area into four topics:

- **Sleep duration estimates:** D = reported sleep − calculated sleep. Calculated sleep is time in bed minus time to fall asleep and total phone use in bed. Time in bed is the overnight interval between bedtime (Q12) and the next rise time (Q13), independent of the sleep-duration answer (Q15). All durations are converted to minutes. Spearman correlation assesses whether the sleep-estimate difference is associated with sleep quality. This is a consistency comparison of self-reports, not an objective sleep measurement. The equality to the plotted difference is checked for all 62 rows.
- **Bedtime activities:** compare total phone use in bed between students selecting each activity and those not selecting it, using Mann–Whitney U tests. The five activities are Video, Study/work, Reading/browsing, Social/messaging and Gaming. Respondents could select multiple activities; not selecting an activity does not mean reporting no phone use.
- **Phone use and sleep quality:** Spearman correlations overall and within study stage. The adjusted interaction tests whether the phone–quality association differs by stage, accounting for stress, evening caffeine, and study/work after midnight. This does not imply that all possible confounding is removed or that the interaction is established.
- **Daytime sleepiness:** among students reporting at least 7 hours and very/fairly good quality, count those reporting difficulty staying awake at least weekly. Report the proportion and Wilson 95% confidence interval. The 7-hour threshold describes the subgroup and is not an individual clinical assessment.

The small footnote below Questionnaire identifies the BH-FDR correction [3] used for the original correlation and activity test families. Reference [3] is Benjamini and Hochberg (1995). The Wilson interval is pointwise; its placement does not imply an FDR-adjusted proportion interval. Routine response organization and unit coding are retained in the analysis material rather than occupying a separate poster stage. Full definitions and detailed estimates remain in the inputs, code and tables.

Character design follows the user-requested [whale-girl community resource](https://treapgogo.github.io/deepseek-whale-girl/). New poses were generated specifically for this poster; the university emblem remains the official vector source.

New illustration prompts and local-generation records are in [New_Illustration_Provenance.json](notes/New_Illustration_Provenance.json). The reference character sheet itself is not redistributed. [Methods detail](delivery/Methods_Detail.png) and [footer detail](delivery/Footer_Detail.png) provide enlarged layout previews.

## Team contribution and revised insights

Discussion wording is taken verbatim from [the supplied team member deck](sources/Team_Member_Sleep_Poster_Revised.pptx), with only line wrapping changed. The three Key Insight points cover context beyond duration, consistency in reported time, and daytime function. [The magnifying-glass character prompt and provenance](notes/Insight_Illustration_Provenance.json) record the built-in image-generation source. Native Methods pictograms are authored in `code/cartoon_icons.py`; they do not rely on generated text or data.
