import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 5091
OUT  = os.path.join(os.path.dirname(__file__), "chart_p2.png")
NAVY, TEAL, AMBER, RED, LGREY, SLATE = "#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
rng    = np.random.default_rng(SEED)
months = np.arange(1, 25)
labels = [f"M{i}" for i in months]
sources      = ["IoT Sensors", "SCADA Feed", "Weather API", "Grid Meter", "Customer Portal"]
completeness = rng.uniform(78, 99, (5, 24))
completeness = np.clip(completeness + np.linspace(0, 5, 24), 70, 100)
model_accuracy = np.clip(72 + np.cumsum(rng.normal(0.4, 0.8, 24)), 70, 97)
mae_vals       = np.clip(18 - np.cumsum(rng.normal(0.3, 0.5, 24)), 4, 20)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 4), dpi=150, sharex=False)
fig.patch.set_facecolor(LGREY)
for ax in [ax1, ax2]: ax.set_facecolor(LGREY)

for i, (src, col) in enumerate(zip(sources, [NAVY, TEAL, AMBER, RED, SLATE])):
    ax1.plot(months, completeness[i], "-", color=col, lw=1.3, label=src, alpha=0.85)
ax1.axhline(95, color=RED, ls="--", lw=1.2, label="95% Threshold")
ax1.set_title("Data Completeness Percentage by Source Over 24 Months", fontsize=9, color=NAVY, pad=4)
ax1.set_ylabel("Completeness (%)", fontsize=7, color=SLATE)
ax1.set_ylim(65, 105)
ax1.legend(fontsize=6, ncol=3, loc="lower right")
ax1.set_xticks(months[::3])
ax1.set_xticklabels([labels[i] for i in range(0, 24, 3)], fontsize=6)
ax1.tick_params(axis='y', labelsize=6)

ax2_r = ax2.twinx()
ax2.plot(months, model_accuracy, "-o", color=TEAL, ms=3, lw=1.4, label="Model Accuracy (%)")
ax2.axhline(90, color=RED, ls="--", lw=1, label="90% Accuracy Target")
ax2_r.plot(months, mae_vals, "--s", color=AMBER, ms=3, lw=1.2, label="MAE (MWh)")
ax2.set_title("Predictive Model Accuracy and Mean Absolute Error by Month", fontsize=9, color=NAVY, pad=4)
ax2.set_ylabel("Accuracy (%)", fontsize=7, color=TEAL)
ax2_r.set_ylabel("MAE (MWh)", fontsize=7, color=AMBER)
ax2.legend(fontsize=6, loc="upper left")
ax2_r.legend(fontsize=6, loc="upper right")
ax2.set_xticks(months[::3])
ax2.set_xticklabels([labels[i] for i in range(0, 24, 3)], fontsize=6)
ax2.tick_params(axis='y', labelsize=6)
ax2_r.tick_params(axis='y', labelsize=6)
ax2.set_xlabel("Month", fontsize=7, color=SLATE)

plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches="tight")
plt.close()
