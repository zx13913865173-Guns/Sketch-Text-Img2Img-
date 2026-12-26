# ------------------------------------------------------------------
# 01. Table 1 main quality outcomes
# Reference: manuscript Table 1, Section 3.1
# ------------------------------------------------------------------
import pandas as pd

table1 = pd.DataFrame({
    "outcome": [
        "Global quality",
        "Creativity",
        "Visual impact",
        "Spatial composition accuracy",
        "Concept clarity",
        "Task fit",
    ],
    "text_only":   [5.8, 6.1, 5.8, 5.4, 5.9, 5.6],
    "sketch_loop": [7.4, 7.2, 7.8, 7.5, 7.3, 6.4],
    "delta_reported": [1.6, 1.1, 2.0, 2.1, 1.4, 0.8],
    "p_reported": [0.001, 0.02, 0.001, 0.001, 0.01, 0.10],
})

table1["delta_recomputed"] = (table1["sketch_loop"] - table1["text_only"]).round(2)
table1["delta_match"] = (table1["delta_recomputed"] == table1["delta_reported"])

if __name__ == "__main__":
    print(table1.to_string(index=False))
