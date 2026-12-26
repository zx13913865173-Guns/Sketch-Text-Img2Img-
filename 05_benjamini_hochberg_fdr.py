# ------------------------------------------------------------------
# 05. Benjamini-Hochberg FDR within the five exploratory dimensions
# Reference: manuscript Table 1 Note
# Input: the five p values reported in Table 1
# ------------------------------------------------------------------
import numpy as np
import statsmodels.stats.multitest as smm

pvals = np.array([0.02, 0.0001, 0.0001, 0.01, 0.10])
labels = [
    "Creativity",
    "Visual impact",
    "Spatial composition accuracy",
    "Concept clarity",
    "Task fit",
]

reject, p_adj, _, _ = smm.multipletests(pvals, method="fdr_bh")

if __name__ == "__main__":
    for lab, p, q, r in zip(labels, pvals, p_adj, reject):
        print(f"{lab:30s}  p={p:<8.4f}  q={q:<8.4f}  reject={r}")
