# ------------------------------------------------------------------
# 10. Fig. 1 Workflow conditions
# Reference: manuscript Fig. 1
# ------------------------------------------------------------------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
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
PINK = "#C95B8A"; LIGHT_PINK = "#FBE4EF"; PALE_PINK = "#FDF1F6"
TRANS_PINK = to_rgba(PINK, 0.25)
TEXT_DARK = "#1F1F1F"; GREY = "#555555"

fig, ax = plt.subplots(figsize=(16, 9))
ax.set_xlim(0, 16); ax.set_ylim(0, 9); ax.axis("off")


def box(cx, cy, w, h, text, fc, ec):
    ax.add_patch(FancyBboxPatch(
        (cx - w/2, cy - h/2), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.12",
        linewidth=1.2, edgecolor=ec, facecolor=fc, zorder=3))
    ax.text(cx, cy, text, ha="center", va="center",
            fontsize=10.5, color=TEXT_DARK, zorder=5, linespacing=1.2)


def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch(
        (x1, y1), (x2, y2), arrowstyle="-|>",
        mutation_scale=12, linewidth=1.1, color="#333333", zorder=4))


ax.text(0.3, 8.55, "Fig. 1. Workflow conditions", ha="left", va="center",
        fontsize=14, fontweight="bold", color=TEXT_DARK)
ax.text(0.3, 7.35, "Text-Only", ha="left", va="center",
        fontsize=11.5, fontweight="bold", color=BLUE)
ax.text(0.3, 3.35, "Sketch-Loop", ha="left", va="center",
        fontsize=11.5, fontweight="bold", color=PINK)

centers = [2.35, 5.65, 8.95, 12.25]
labels = ["Text prompt", "Text-to-image\n(SDXL)",
          "Generated image", "Text-based\nrefinement"]
fcs = [LIGHT_BLUE, PALE_BLUE, TRANS_BLUE, LIGHT_BLUE]
w, h, y = 2.7, 1.0, 6.5
for cx, lab, fc in zip(centers, labels, fcs):
    box(cx, y, w, h, lab, fc, BLUE)
for i in range(3):
    arrow(centers[i] + w/2 + 0.05, y, centers[i+1] - w/2 - 0.05, y)
ax.plot([centers[-1], centers[-1], centers[0]],
        [y - h/2, 5.55, 5.55], color="#333333",
        linewidth=1.0, linestyle="--", zorder=2)
arrow(centers[0], 5.55, centers[0], y - h/2 - 0.05)
ax.text(7.3, 5.25, "iterate by editing text",
        ha="center", va="center", fontsize=9.5, color=GREY)

centers = [1.9, 4.85, 7.8, 10.75, 13.7]
labels = ["Hand sketch", "Photograph\n(crop)", "CLIP\nInterrogator",
          "ControlNet Canny\nimg2img", "Refinement"]
fcs = [LIGHT_PINK, PALE_PINK, TRANS_PINK, LIGHT_PINK, TRANS_PINK]
w, h, y = 2.4, 1.0, 2.5
for cx, lab, fc in zip(centers, labels, fcs):
    box(cx, y, w, h, lab, fc, PINK)
for i in range(4):
    arrow(centers[i] + w/2 + 0.05, y, centers[i+1] - w/2 - 0.05, y)
ax.plot([centers[-1], centers[-1], centers[0]],
        [y + h/2, 4.05, 4.05], color="#333333",
        linewidth=1.0, linestyle="--", zorder=2)
arrow(centers[0], 4.05, centers[0], y + h/2 + 0.05)
ax.text(7.8, 4.25, "sketch-text-img2img loop",
        ha="center", va="center", fontsize=9.5, color=GREY)

fig.savefig("figures/Fig1_Workflow_Conditions_16x9_600dpi.png",
            dpi=600, facecolor="white", edgecolor="none")
plt.close(fig)
