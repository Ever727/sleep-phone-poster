# Bedtime Smartphone Use and Sleep Quality

**Huang Chenyu, Qin Tieying, Luo Shichen, Cai Zixi**

**Tsinghua University**

Contact: **cy-huang22@mails.tsinghua.edu.cn** · **Group 1**

Broader research Problem and deeper Discussion, 7 December 2026.

This poster presents the **62-response student survey only** on the supplied **900 × 1200 mm** canvas. The **Problem** now motivates a broader view of bedtime phone use and sleep health, without listing the Methods topics. **Discussion** develops possible explanations and useful next observations: study demands as a shared influence, activity stopping points, recall and perceived rest, and sleep health across day and night. These are proposed interpretations, not newly tested mechanisms. Terminal periods have been removed from the three **Key Insight** subheadings. All font sizes, frame geometry, character placements, four figures and captions are retained. All eight analytical inputs and eleven statistical tables remain unchanged from v40.

## Deliverables

- [Editable PowerPoint](exports/Sleep_Poster_Editable.pptx)
- [LaTeX print PDF](delivery/Sleep_Poster_Print.pdf)
- [Full poster preview](delivery/Sleep_Poster_Preview.png)
- [Results detail](delivery/Results_Detail.png)
- [Discussion and Key Insight detail](delivery/Discussion_Insight_Detail.png)
- [Four independent SVG, PDF and transparent 600 dpi PNG figures](figures/)
- [中文汇报解读](notes/中文汇报解读.txt)
- [Values, effect sizes, 95% confidence intervals, p and q](tables/)
- [Full references and claim mapping](notes/References.txt)
- [Design and source record](notes/Design_and_Sources.txt)

![Poster preview](delivery/Sleep_Poster_Preview.png)

## Motivation wording

**Background.** Bedtime phone use is linked to **poorer sleep quality** [1]. Its timing and activities may also matter.

**Problem.** For **Tsinghua students**, the role of bedtime phone use in sleep health remains unclear. A focus on duration alone may miss the wider context of daily routines and how students feel during the day.

[Motivation and Methods detail](delivery/Motivation_Methods_Detail.png) shows the declarative, unbulleted Motivation and unchanged Methods in the original regions.

## Discussion wording

**Phone use in context.** The weak overall association may reflect mixed patterns of use. Study demands could shape both phone use and sleep, making phone duration a marker of broader routines.

**Activities give context.** Activity purpose and stopping points may shape whether phone use delays sleep. Future work could track intended sleep times and when phone use ends.

**Interpreting the sleep estimates.** D may reflect recall and perceived rest because both estimates use self-reports. Diaries and objective monitoring could help separate perception from sleep timing.

**Sleep beyond the night.** Good sleep ratings can coexist with daytime sleepiness. Sleep timing and daily demands may contribute, so sleep health should be assessed across day and night [2].

The mechanistic explanations above are hypotheses motivated by the patterns, not causal findings. Reference [2] supports the multidimensional framing of sleep health. No new analyses have been added.

## Reading the Results

- **Heatmap:** All day, Before bed and In bed identify the phone-duration measures. Positive values mean longer **phone** use accompanies poorer sleep. Overall values are near zero; undergraduate correlations are positive and doctor correlations weakly negative. These describe this sample. The complete estimates and original inference are in the tables.
- **Activity boxes:** Selected activity and Not selected identify the answers to the multi-select question. The axis measures total phone time in bed, not time spent on one named activity. Video, Study/work and Read/browse have larger observed separations than Socialize/chat and Play games. A respondent can select several activities.
- **Sleep estimates:** The equation above the bars is D = reported sleep minus calculated sleep. Positive values occur in **36/46** respondents with very/fairly good quality versus **9/16** with fairly/very poor quality: **78.3% versus 56.3%**. This is a descriptive proportion comparison. Both duration estimates come from self-reports, not an objective sleep recording. The added summary table documents these counts without adding a hypothesis test.
- **Sleepiness scatter:** Dark dots identify 14 respondents who report weekly sleepiness despite at least 7 hours and good quality. Pale dots are the other 28 meeting both sleep criteria; hollow dots are outside that subgroup. The caption reports 14 of 42 (33%; rounded Wilson 95% CI 21–48%) and concludes that good sleep at night can coexist with daytime sleepiness. A short text cue and fine leader replace floating numeric labels.

## Findings

1. Overall phone-duration associations with quality are close to zero. Subgroup directions differ, but all 12 heatmap cells fail their original FDR thresholds; the adjusted after-bed phone × stage interaction has p = 0.171.
2. Respondents reporting video have longer after-bed phone use: median 60 versus 12.5 min, Cliff’s δ = 0.685, q = 0.016. Other plotted activity contrasts do not pass FDR. Activity count is associated with phone duration (ρ = 0.404, q = 0.0092), while the video–quality association is small. Multiple-choice activity groups overlap across rows.
3. The derived time-budget difference is positive for 45/62 respondents. Its quality association does not pass FDR and weakens after sleep-duration adjustment. Shared arithmetic components prevent calling it an objective timing error.
4. Of 42 respondents reporting at least 7 hours and very/fairly good quality, 14 report weekly difficulty staying awake: 33.3%, Wilson 95% CI 21.0–48.4%. All 62 respondents remain visible. Seven hours is a descriptive threshold, not an individual clinical assessment.

Figure filenames retain their original analysis IDs for reproducibility; the poster does not display figure numbers. Higher quality scores mean **poorer** quality: 0 very good to 3 very poor. Actual collected Question 6 does **not** impose a one-hour window, so Figure 3 says **Before bed**. The visible labels All day / Before bed / In bed correspond to Daily / Before bed / After going to bed in the unchanged analytical table. The collected XLSX headers take precedence over the earlier questionnaire draft. See [variable definitions](inputs/Questionnaire_Definitions.txt).

## Editing and print quality

Poster text, Methods labels and connectors, figure captions and plotted marks are native editable PowerPoint objects. Ungroup figures to edit individual labels, colors or marks. These are grouped vectors, not Excel-linked charts; regenerate from code for data changes. The official transparent Tsinghua emblem uses original vector paths in both PPTX and print PDF. Seven generated whale-girl illustrations are independent transparent pictures. The laptop pose is 68 mm high at Motivation upper left; the presenter is 77 mm high at Discussion upper left; the questionnaire pose is 66 mm high at Results upper center. The other four poses keep their preceding placements. Fifteen colored cartoon pictograms are native editable vector objects covering measured dimensions, topic headings and analytical diagrams. The two dashed rounded panels, workflow arrow, four analysis cards and diagram connectors are editable native shapes. The Methods formula is compiled with LaTeX, then included as grouped vector outlines in PPTX and vector PDF in print. The shorter D formula above the Results bars uses Computer Modern math rendered to vector outlines, with italic variables and roman subscripts. It stays sharp when enlarged, but is not a native PowerPoint equation: edit `latex/Methods_Sleep_Formula.tex` for the Methods equation, or `code/draw_figures_1_2_3.py` for the shorter Results equation, then rerender.

Typography: Times New Roman for the poster narrative and headings, Arial for scientific plots. Title 80 pt; authors 44 pt; school 40 pt; contact email 32 pt; module headings 44 pt; Motivation 41 pt; Discussion subheadings 40 pt and body 37 pt; Key Insight subheadings 42 pt and body 40 pt; continuous figure captions 32 pt with bold topic leads; Methods questionnaire heading 38 pt, with n = 62 at 26 pt, analysis headings 27 pt, short diagram labels 21.5–23 pt and 23 pt method labels with consistent bottom padding, questionnaire labels 22.5 pt and the shared BH-FDR footnote 20 pt. The LaTeX formula occupies 90 mm in width in its lower Methods card, with conventional mathematical subscripts and three cartoon keys. The former Methods footer is removed. References remain 16 pt, one full-width line per entry, without a References heading. These sizes refer to the original 900 × 1200 mm print size. Printing smaller also reduces all type proportionally.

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

The preceding exact recomputation reproduced **84 rows** for n, effects, pointwise 95% CIs, p and q. This revision retains all eight analytical input files and all eleven statistical tables byte-for-byte from v39. All sixteen independent figure files and four poster captions are also identical. The only changed text objects are Motivation and the colors of the three Key Insight subheadings. All seven character placements and all geometry remain fixed. Plotting checks verify bars, box statistics, correlation cells, respondent coordinates and categorical packing against the frozen inputs. Checks include full dashed-stroke containment inside a conservative inset of the original template module, independent text-frame overlap, header-icon clearance, and exported glyph and character overlap. The previous 6.19 mm legend-spacing adjustment is retained. The joint interaction and Wilson interval were verified separately. Original seeds and BH-FDR families are retained; selected poster figures are not a new test family. Pointwise CIs are not multiplicity-adjusted.

Reports: [exact reproduction](validation/recomputed/exact_reproduction.json), [native editability](validation/native_editability.json), [background audit](validation/background_source_audit.json), [final checks](validation/final_delivery_checks.json). Visual review uses LibreOffice and LaTeX PDF rendering, not an interactive Microsoft PowerPoint session.

Inputs are de-identified analytical rows. Raw submission timestamps, names, IP addresses and locations are excluded. Original synced project sources were not modified. The emblem comes from page 5 of the [official Tsinghua VIS manual](https://vi.tsinghua.edu.cn/download/VisualIdentity-cn.pdf). The university logo and supplied template remain subject to their owners’ rights. The poster’s literature references, distinct from design references, are listed in [References.txt](notes/References.txt).

## Methods source and completed study

The supplied [Methods document](sources/Smartphone_Use_and_Sleep_Method.pdf) contains a proposed questionnaire and early analysis plan. The poster uses its research logic while reporting the completed 62-response survey and actual collected wording. No standard PSQI total is computed. Methods retains the eight questionnaire dimensions and expands the analysis area into four topics:

- **Phone use and sleep quality:** Spearman correlations overall and within study stage. The adjusted interaction tests whether the phone–quality association differs by stage, accounting for stress, evening caffeine, and study/work after midnight. This does not imply that all possible confounding is removed or that the interaction is established.
- **Bedtime activities:** compare total phone use in bed between students selecting each activity and those not selecting it, using Mann–Whitney U tests. The five displayed activities are Video, Study/work, Read/browse, Socialize/chat and Play games. The wording maps to the same original answer choices; only the display labels change. Respondents could select multiple activities; not selecting an activity does not mean reporting no phone use.
- **Sleep duration estimates:** D = reported sleep − calculated sleep. Calculated sleep is time in bed minus time to fall asleep and total phone use in bed. Time in bed is the overnight interval between bedtime (Q12) and the next rise time (Q13), independent of the sleep-duration answer (Q15). All durations are converted to minutes. Spearman correlation assesses whether the sleep-estimate difference is associated with sleep quality. This is a consistency comparison of self-reports, not an objective sleep measurement. The equality to the plotted difference is checked for all 62 rows.
- **Daytime sleepiness:** among students reporting at least 7 hours and very/fairly good quality, count those reporting difficulty staying awake at least weekly. Report the proportion and Wilson 95% confidence interval. The 7-hour threshold describes the subgroup and is not an individual clinical assessment.

The poster uses these four parallel method sentences:

- Correlate phone time with sleep quality using Spearman correlation.
- Compare in-bed phone time by activity using Mann–Whitney U tests.
- Use Spearman for D and sleep quality.
- Estimate weekly sleepiness prevalence with a Wilson 95% confidence interval.

The fourth sentence describes the proportion reporting difficulty staying awake at least weekly among the subgroup defined above it: 14/42, or 33.3%, with a Wilson 95% interval of 21.0–48.4%. The interval quantifies uncertainty in this proportion; it is not a second outcome or an additional correlation test.

The small footnote below Questionnaire identifies the BH-FDR correction [3] used for the original correlation and activity test families. Reference [3] is Benjamini and Hochberg (1995). The Wilson interval is pointwise; its placement does not imply an FDR-adjusted proportion interval. Routine response organization and unit coding are retained in the analysis material rather than occupying a separate poster stage. Full definitions and detailed estimates remain in the inputs, code and tables.

Character design follows the user-requested [whale-girl community resource](https://treapgogo.github.io/deepseek-whale-girl/). New poses were generated specifically for this poster; the university emblem remains the official vector source.

New illustration prompts and local-generation records are in [New_Illustration_Provenance.json](notes/New_Illustration_Provenance.json). The reference character sheet itself is not redistributed. [Methods detail](delivery/Methods_Detail.png) and [footer detail](delivery/Footer_Detail.png) provide enlarged layout previews.

## Team contribution and revised insights

Discussion builds on [the supplied team member deck](sources/Team_Member_Sleep_Poster_Revised.pptx), with wording expanded at the user’s request to connect each observed pattern with its interpretation. It addresses study context, activity purpose, interpretation of two self-reported sleep estimates and the added value of daytime sleepiness. Key Insight gives three short implications: look beyond duration, clarify the nightly timeline and assess sleep across day and night. The original team deck is preserved unchanged. [The magnifying-glass character prompt and provenance](notes/Insight_Illustration_Provenance.json) record the built-in image-generation source. Native Methods pictograms are authored in `code/cartoon_icons.py`; they do not rely on generated text or data.


### Two distinct analyses

Spearman correlation estimates the phone-duration/quality association overall and within each study stage, as shown in the heatmap. The supplementary interaction is a joint Wald test of two in-bed-phone-time-by-stage coefficients in an OLS model adjusting for stress, evening caffeine and late study/work. It asks whether adjusted regression associations differ by stage; it is not a second name for Spearman or a direct equality test of the heatmap coefficients. The joint p is 0.170676. The diagram now names only the Spearman correlation, as requested. The existing supplementary interaction remains documented here, in the statistical table and speaker notes; its numerical result is unchanged. The Results caption now focuses on how to read the heatmap and the observed pattern.
