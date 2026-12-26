# ------------------------------------------------------------------
# 07. CLIP Interrogator audit summary
# Reference: manuscript Section 3.3, 40 sketches x 3 raters
# Input: data/clip_audit.csv
# ------------------------------------------------------------------
from pathlib import Path

import pandas as pd
import pingouin as pg

DATA_FILE = Path("data/clip_audit.csv")

# Two-way mixed, single-measure labels used across pingouin releases.
ICC_21_LABELS = {"ICC2", "ICC(A,1)"}


def main():
    df = pd.read_csv(DATA_FILE)

    summary = {
        "n_sketches": int(df["sketch_id"].nunique()),
        "n_raters": int(df["rater_id"].nunique()),
        "object_accuracy_pct": round(float(df["object_accuracy"].mean() * 100), 1),
        "attribute_accuracy_pct": round(float(df["attribute_accuracy"].mean() * 100), 1),
        "spatial_relation_accuracy_pct": round(float(df["spatial_relation_accuracy"].mean() * 100), 1),
        "prompt_usability_5": round(float(df["prompt_usability"].mean()), 1),
        "manual_correction_rate_pct": round(float(df["manual_correction"].mean() * 100), 1),
    }
    print(summary)

    icc = pg.intraclass_corr(
        data=df,
        targets="sketch_id",
        raters="rater_id",
        ratings="object_accuracy",
    )
    icc_val = icc.loc[icc["Type"].isin(ICC_21_LABELS), "ICC"].iloc[0]
    print(f"ICC(object accuracy) = {icc_val:.2f}")

    if "final_quality" in df.columns:
        r = df["prompt_usability"].corr(df["final_quality"])
        print(f"Correlation prompt_usability vs final_quality = {r:.2f}")


if __name__ == "__main__":
    if not DATA_FILE.exists():
        raise SystemExit(f"Missing input file: {DATA_FILE}. See data/README.md.")
    main()
