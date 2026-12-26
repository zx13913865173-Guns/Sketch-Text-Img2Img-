# ------------------------------------------------------------------
# 08. Exploratory ablation: L0-L4 condition-level quality
# Reference: manuscript Section 3.3, Fig. 3A
# L4 is reported separately (different output modality)
# Input: data/ablation_condition_level.csv  (columns: condition, n, mean_quality)
# ------------------------------------------------------------------
from pathlib import Path

import pandas as pd

DATA_FILE = Path("data/ablation_condition_level.csv")


def main():
    df = pd.read_csv(DATA_FILE)
    df["reported_separately"] = df["condition"].astype(str).str.upper().eq("L4")
    print(df.to_string(index=False))


if __name__ == "__main__":
    if not DATA_FILE.exists():
        raise SystemExit(f"Missing input file: {DATA_FILE}. See data/README.md.")
    main()
