# ------------------------------------------------------------------
# 03. Image-level bootstrap 95% CI for the global quality difference
# Method: 10,000 resamples at the image level within each condition
# Reference: manuscript Section 2.8
# Input: data/main_ratings.csv  (columns: image_id, condition, global_quality)
# ------------------------------------------------------------------
from pathlib import Path

import numpy as np
import pandas as pd

DATA_FILE = Path("data/main_ratings.csv")


def main():
    df = pd.read_csv(DATA_FILE)
    img = (
        df.groupby(["image_id", "condition"])["global_quality"]
          .mean()
          .reset_index()
    )

    text = img.loc[img["condition"] == "Text-Only", "global_quality"].to_numpy()
    sketch = img.loc[img["condition"] == "Sketch-Loop", "global_quality"].to_numpy()

    rng = np.random.default_rng(42)
    n_boot = 10_000
    diffs = np.empty(n_boot)
    for i in range(n_boot):
        t = rng.choice(text, size=len(text), replace=True)
        s = rng.choice(sketch, size=len(sketch), replace=True)
        diffs[i] = s.mean() - t.mean()

    observed = sketch.mean() - text.mean()
    ci_low, ci_high = np.percentile(diffs, [2.5, 97.5])

    print(f"Observed difference : {observed:.3f}")
    print(f"Bootstrap 95% CI    : [{ci_low:.3f}, {ci_high:.3f}]")
    print(f"Number of resamples : {n_boot}")


if __name__ == "__main__":
    if not DATA_FILE.exists():
        raise SystemExit(f"Missing input file: {DATA_FILE}. See data/README.md.")
    main()
