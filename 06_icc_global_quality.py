# ------------------------------------------------------------------
# 06. ICC(2,1) and ICC(2,k) for global quality
# Uses pingouin intraclass_corr
# Reference: manuscript Section 3.1, ICC = 0.84
# Input: data/main_ratings.csv  (columns: image_id, rater_id, global_quality)
# ------------------------------------------------------------------
from pathlib import Path

import pandas as pd
import pingouin as pg

DATA_FILE = Path("data/main_ratings.csv")

# Two-way mixed-effect labels used across pingouin releases.
ICC_21_LABELS = {"ICC2", "ICC(A,1)"}     # single-measure, ICC(2,1)
ICC_2K_LABELS = {"ICC2k", "ICC(A,k)"}    # average-measure, ICC(2,k)


def main():
    df = pd.read_csv(DATA_FILE)

    icc = pg.intraclass_corr(
        data=df,
        targets="image_id",
        raters="rater_id",
        ratings="global_quality",
    )

    ci_col = "CI95%" if "CI95%" in icc.columns else "CI95"
    keep = icc["Type"].isin(ICC_21_LABELS | ICC_2K_LABELS)
    icc_out = (
        icc.loc[keep, ["Type", "ICC", ci_col]]
           .rename(columns={ci_col: "CI95%"})
    )
    print(icc_out.to_string(index=False))


if __name__ == "__main__":
    if not DATA_FILE.exists():
        raise SystemExit(f"Missing input file: {DATA_FILE}. See data/README.md.")
    main()
