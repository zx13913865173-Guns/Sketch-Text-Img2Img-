# ------------------------------------------------------------------
# 04. Cross-classified linear mixed model for the five dimensions
# Model: Rating ~ Condition + (1 | Image) + (1 | Rater)
# Reference: manuscript Section 2.8
# Input: data/main_ratings.csv
# ------------------------------------------------------------------
from pathlib import Path

import pandas as pd
import statsmodels.formula.api as smf

DATA_FILE = Path("data/main_ratings.csv")

DIMENSIONS = [
    "creativity",
    "visual_impact",
    "task_fit",
    "spatial_composition_accuracy",
    "concept_clarity",
]


def main():
    df = pd.read_csv(DATA_FILE)

    rows = []
    for outcome in DIMENSIONS:
        d = df.rename(columns={outcome: "rating"}).copy()
        d["condition"] = pd.Categorical(
            d["condition"], categories=["Text-Only", "Sketch-Loop"]
        )
        md = smf.mixedlm(
            "rating ~ condition",
            data=d,
            groups=d["image_id"],
            vc_formula={"rater": "0 + C(rater_id)"},
        )
        mdf = md.fit(reml=True)
        rows.append({
            "outcome": outcome,
            "coef_sketch_vs_text": mdf.params.get("condition[T.Sketch-Loop]"),
            "se": mdf.bse.get("condition[T.Sketch-Loop]"),
            "p": mdf.pvalues.get("condition[T.Sketch-Loop]"),
        })

    lmm_results = pd.DataFrame(rows)
    print(lmm_results.to_string(index=False))


if __name__ == "__main__":
    if not DATA_FILE.exists():
        raise SystemExit(f"Missing input file: {DATA_FILE}. See data/README.md.")
    main()
