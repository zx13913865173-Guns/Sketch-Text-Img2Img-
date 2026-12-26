# ------------------------------------------------------------------
# 12. Fig. 3 Exploratory ablation L0-L4 + CLIP Interrogator audit
# Reference: manuscript Fig. 3
# Panel A uses the condition-level quality values for L0-L4.
# Panel B uses the CLIP audit summary from script 07.
# ------------------------------------------------------------------
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif"],
    "figure.dpi": 600, "savefig.dpi": 600,
    "axes.titlesize": 13, "axes.labelsize": 11,
    "xtick.labelsize": 10, "ytick.labelsize": 10,
})

BLUE = "#2F6DB3"; LIGHT_BLUE = "#DCEBFA"; PALE_BLUE = "#EEF5FC"
TRANS_BLUE = to_rgba(BLUE, 0.28)
PINK = "#C95B8A"; LIGHT_PINK = "#FBE4EF"; TRANS_PINK = to_rgba(PINK, 0.25)
TEXT_DARK = "#1F1F1F"; GREY = "#555555"; GRID_GREY = "#CCCCCC"

# Condition-level quality for L0-L4
conds = ["L0", "L1", "L2", "L3", "L4"]
mids  = np.array([7.4, 6.4, 6.7, 5.8, 6.4])
los   = np.array([7.4, 6.3, 6.6, 5.8, 6.2])
his   = np.array([7.4, 6.5, 6.8, 5.8, 6.6])

# CLIP audit summary
clip_metrics = ["Object\naccuracy", "Attribute\naccuracy",
                "Spatial-relation\naccuracy", "Manual correction\nrate"]
clip_values = np.array([78.3, 64.2, 56.7, 32.1])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 9),
                               gridspec_kw={"width_ratios": [1.15, 1.0]})

x = np.arange(len(conds))
colors = [BLUE, LIGHT_BLUE, TRANS_BLUE, LIGHT_PINK, TRANS_PINK]
edges = [BLUE, BLUE, BLUE, PINK, PINK]
ax1.bar(x, mids, color=colors, edgecolor=edges, linewidth=1.2, zorder=3)

for i in range(len(conds)):
    lo, hi, mid = los[i], his[i], mids[i]
    if hi > lo:
        ax1.errorbar([x[i]], [mid], yerr=[[mid - lo], [hi - mid]],
                     fmt="none", ecolor="#333333",
                     elinewidth=1.0, capsize=4, zorder=4)
        lab = f"{lo:.1f}-{hi:.1f}"; yt = hi + 0.25
    else:
        lab = f"{mid:.1f}"; yt = mid + 0.25
    ax1.text(x[i], yt, lab, ha="center", va="bottom",
             fontsize=8.8, color=TEXT_DARK, zorder=5)

ax1.axvline(3.5, color="#777777", linestyle="--",
            linewidth=0.9, zorder=1)
ax1.text(3.5, 9.15, "L4 shown separately",
         ha="center", va="bottom", fontsize=8.5, color=GREY)
ax1.set_title("A. Condition-level quality (L0-L4)",
              loc="left", fontweight="bold")
ax1.set_ylabel("Mean quality rating (10-point)")
ax1.set_xticks(x); ax1.set_xticklabels(conds)
ax1.set_ylim(0, 9.6)
ax1.grid(axis="y", linestyle="--", linewidth=0.6,
         color=GRID_GREY, alpha=0.7, zorder=0)
ax1.set_axisbelow(True)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

y = np.arange(len(clip_metrics))
ccolors = [LIGHT_BLUE, PALE_BLUE, TRANS_BLUE, TRANS_PINK]
cedges = [BLUE, BLUE, BLUE, PINK]
ax2.barh(y, clip_values, height=0.55, color=ccolors,
         edgecolor=cedges, linewidth=1.2, zorder=3)
for yi, v in zip(y, clip_values):
    ax2.text(v + 1.5, yi, f"{v:.1f}%", va="center", ha="left",
             fontsize=9.0, color=TEXT_DARK, zorder=5)
ax2.set_title("B. CLIP Interrogator audit",
              loc="left", fontweight="bold")
ax2.set_yticks(y); ax2.set_yticklabels(clip_metrics)
ax2.invert_yaxis(); ax2.set_xlim(0, 100)
ax2.set_xlabel("Percentage / rate (%)")
ax2.grid(axis="x", linestyle="--", linewidth=0.6,
         color=GRID_GREY, alpha=0.7, zorder=0)
ax2.set_axisbelow(True)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.text(0.5, 0.050,
         "Panel A: condition-level quality for L0-L4; L4 is shown separately. "
         "Panel B: CLIP audit values; usability = 3.8/5; ICC = 0.79; r = 0.42.",
         ha="center", va="bottom", fontsize=8.6, color=GREY)
fig.subplots_adjust(left=0.07, right=0.98, top=0.90,
                    bottom=0.17, wspace=0.28)
fig.savefig("figures/Fig3_Ablation_CLIP_Audit_16x9_600dpi.png",
            dpi=600, facecolor="white", edgecolor="none")
plt.close(fig)
