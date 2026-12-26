# ------------------------------------------------------------------
# 11. Fig. 2 Main quality outcomes (Table 1)
# Reference: manuscript Fig. 2
# ------------------------------------------------------------------
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif"],
    "figure.dpi": 600, "savefig.dpi": 600,
    "axes.titlesize": 13, "axes.labelsize": 11,
    "xtick.labelsize": 10, "ytick.labelsize": 10,
})

BLUE = "#2F6DB3"; LIGHT_BLUE = "#DCEBFA"
PINK = "#C95B8A"; LIGHT_PINK = "#FBE4EF"
TEXT_DARK = "#1F1F1F"; GREY = "#555555"; GRID_GREY = "#CCCCCC"

labels = ["Global quality", "Creativity", "Visual impact",
          "Spatial composition\naccuracy", "Concept clarity", "Task fit"]
text_only = np.array([5.8, 6.1, 5.8, 5.4, 5.9, 5.6])
sketch_loop = np.array([7.4, 7.2, 7.8, 7.5, 7.3, 6.4])
text_sd, sketch_sd = 1.3, 1.1
stars = ["***", "*", "***", "***", "*", "ns"]

x = np.arange(len(labels)); width = 0.36
fig, ax = plt.subplots(figsize=(16, 9))

bars_t = ax.bar(x - width/2, text_only, width,
                color=LIGHT_BLUE, edgecolor=BLUE, linewidth=1.2,
                label="Text-Only", zorder=3)
bars_s = ax.bar(x + width/2, sketch_loop, width,
                color=LIGHT_PINK, edgecolor=PINK, linewidth=1.2,
                label="Sketch-Loop", zorder=3)

ax.errorbar([x[0] - width/2], [text_only[0]], yerr=[text_sd],
            fmt="none", ecolor="#333333", elinewidth=1.0,
            capsize=4, zorder=4)
ax.errorbar([x[0] + width/2], [sketch_loop[0]], yerr=[sketch_sd],
            fmt="none", ecolor="#333333", elinewidth=1.0,
            capsize=4, zorder=4)

for bars in (bars_t, bars_s):
    for b in bars:
        h = b.get_height()
        ax.text(b.get_x() + b.get_width()/2, h + 0.12, f"{h:.1f}",
                ha="center", va="bottom", fontsize=8.8,
                color=TEXT_DARK, zorder=5)

for i in range(len(labels)):
    y_star = 9.0 if i == 0 else max(text_only[i], sketch_loop[i]) + 0.62
    ax.text(i, y_star, stars[i], ha="center", va="bottom",
            fontsize=9.8, color=TEXT_DARK, zorder=6)

ax.set_title("Fig. 2. Main quality outcomes", loc="left",
             fontweight="bold", pad=12)
ax.set_ylabel("Mean rating (10-point scale)")
ax.set_xticks(x); ax.set_xticklabels(labels, ha="center")
ax.set_ylim(0, 10.8)
ax.grid(axis="y", linestyle="--", linewidth=0.6,
        color=GRID_GREY, alpha=0.7, zorder=0)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(loc="upper right", frameon=False, ncol=1)

fig.text(0.5, 0.050,
         "Global quality is shown as mean ± SD; dimension values are means only. "
         "Stars: * q < 0.05; *** q < 0.005; ns = not significant after BH-FDR.",
         ha="center", va="bottom", fontsize=8.8, color=GREY)
fig.subplots_adjust(left=0.07, right=0.98, top=0.90, bottom=0.17)
fig.savefig("figures/Fig2_Main_Quality_Outcomes_16x9_600dpi.png",
            dpi=600, facecolor="white", edgecolor="none")
plt.close(fig)
