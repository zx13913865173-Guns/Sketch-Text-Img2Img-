# ------------------------------------------------------------------
# 09. Multi-task module: descriptive statistics
# Reference: manuscript Section 3.4, 240 observations, descriptive only
# Input: data/multitask.csv  (columns: participant_id, task_id, task_type, quality)
# ------------------------------------------------------------------
from pathlib import Path

import pandas as pd

DATA_FILE = Path("data/multitask.csv")


def main():
    df = pd.read_csv(DATA_FILE)

    print("n_observations:", len(df))
    print("n_participants:", df["participant_id"].nunique())
    print("n_tasks       :", df["task_id"].nunique())
    print("quality mean  :", round(df["quality"].mean(), 2))
    print("quality SD    :", round(df["quality"].std(ddof=1), 2))

    by_task = (
        df.groupby("task_type")["quality"]
          .agg(["count", "mean", "std"])
          .round(2)
          .reset_index()
    )
    print(by_task.to_string(index=False))


if __name__ == "__main__":
    if not DATA_FILE.exists():
        raise SystemExit(f"Missing input file: {DATA_FILE}. See data/README.md.")
    main()
