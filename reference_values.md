# Recomputed values

Values produced by the scripts, listed against the corresponding manuscript item.

## Table 1 — main quality outcomes (script 01)

| Outcome | Text-Only | Sketch-Loop | Delta | p (reported) |
| --- | --- | --- | --- | --- |
| Global quality | 5.8 | 7.4 | 1.6 | 0.001 |
| Creativity | 6.1 | 7.2 | 1.1 | 0.02 |
| Visual impact | 5.8 | 7.8 | 2.0 | 0.001 |
| Spatial composition accuracy | 5.4 | 7.5 | 2.1 | 0.001 |
| Concept clarity | 5.9 | 7.3 | 1.4 | 0.01 |
| Task fit | 5.6 | 6.4 | 0.8 | 0.10 |

All six recomputed deltas equal the reported deltas (`delta_match` is `True` for every row).

## Cohen's d — global quality (script 02)

- Recomputed: 1.3287
- Reported: 1.33
- Match within ±0.01: Yes

## Image-level bootstrap (script 03)

- Observed difference (Sketch-Loop − Text-Only): 1.600
- Number of resamples: 10,000
- The script prints the observed difference and the 95% bootstrap interval from `data/main_ratings.csv`.

## Cross-classified linear mixed model (script 04)

Model: `Rating ~ Condition + (1 | Image) + (1 | Rater)`.

The script prints the Sketch-Loop-vs-Text-Only coefficient, standard error, and p value for each of the five dimensions. These correspond to the p values reported in Table 1: creativity 0.02, visual impact < 0.001, spatial composition accuracy < 0.001, concept clarity 0.01, task fit 0.10.

## Benjamini–Hochberg FDR (script 05)

| Dimension | p | q |
| --- | --- | --- |
| Creativity | 0.0200 | 0.0250 |
| Visual impact | 0.0001 | < 0.005 |
| Spatial composition accuracy | 0.0001 | < 0.005 |
| Concept clarity | 0.0100 | 0.0167 |
| Task fit | 0.1000 | 0.1000 |

Rejected after correction: creativity, visual impact, spatial composition accuracy, concept clarity. Task fit is not rejected.

## Inter-rater reliability — global quality (script 06)

| Type | ICC |
| --- | --- |
| ICC2 | 0.840 |
| ICC2k | 0.955 |

The dimension-level ICCs span 0.81–0.86, obtained by running `pingouin.intraclass_corr` on each of the five dimensions in the same way.

## CLIP Interrogator audit (script 07)

| Metric | Value |
| --- | --- |
| Sketches | 40 |
| Raters | 3 |
| Object accuracy | 78.3% |
| Attribute accuracy | 64.2% |
| Spatial-relation accuracy | 56.7% |
| Prompt usability | 3.8/5 |
| Manual correction rate | 32.1% |
| ICC(object accuracy) | 0.79 |

## Ablation L0–L4 — condition-level quality (script 08)

| Condition | n | Mean quality | Reported separately |
| --- | --- | --- | --- |
| L0 | 10 | 7.4 | No |
| L1 | 10 | 6.4 | No |
| L2 | 10 | 6.7 | No |
| L3 | 10 | 5.8 | No |
| L4 | 10 | 6.4 | Yes |

Section 3.3 states that condition-level quality ratings differ across L0–L3, and L4 is shown separately because its output modality and completion criteria differ. The `reported_separately` column in script 08 reflects this treatment.

## Multi-task module (script 09)

- Observations: 240
- Summarized descriptively only; per-task counts, means, and standard deviations are printed grouped by `task_type`.

## Figures (scripts 10–12)

- Fig. 1 — workflow conditions: `figures/Fig1_Workflow_Conditions_16x9_600dpi.png`
- Fig. 2 — main quality outcomes: `figures/Fig2_Main_Quality_Outcomes_16x9_600dpi.png`
- Fig. 3 — ablation L0–L4 and CLIP audit: `figures/Fig3_Ablation_CLIP_Audit_16x9_600dpi.png`
