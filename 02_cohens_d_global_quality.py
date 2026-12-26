# ------------------------------------------------------------------
# 02. Cohen's d for global quality
# Formula: d = (M2 - M1) / sqrt((SD1^2 + SD2^2) / 2)
# Reference: manuscript Section 3.1, d = 1.33
# ------------------------------------------------------------------
import numpy as np

m1, sd1 = 5.8, 1.3   # Text-Only
m2, sd2 = 7.4, 1.1   # Sketch-Loop

d_recomputed = (m2 - m1) / np.sqrt((sd1 ** 2 + sd2 ** 2) / 2)
d_reported = 1.33

if __name__ == "__main__":
    print(f"Cohen's d recomputed: {d_recomputed:.4f}")
    print(f"Cohen's d reported  : {d_reported}")
    print(f"Match (±0.01)       : {abs(d_recomputed - d_reported) < 0.01}")
