import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 5090
OUT  = os.path.join(os.path.dirname(__file__), "chart_p1.png")
NAVY, TEAL, AMBER, RED, LGREY, SLATE = "#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
rng    = np.random.default_rng(SEED)
months = np.arange(1, 25)
labels = [f"M{i}" for i in months]

solar_output = 280 + rng.normal(0, 18, 24).cumsum() * 0.4 + np.sin(np.linspace(0, 4*np.pi, 24)) * 30
wind_output  = 320 + rng.normal(0, 22, 24).cumsum() * 0.3 + np.cos(np.linspace(0, 3*np.pi, 24)) * 40
target       = 550 * np.ones(24)
total        = solar_output + wind_output
coeffs       = np.polyfit(np.arange(1, 25), total, 1)
trend_line   = np.polyval(coeffs, np.arange(1, 25))
forecast_x   = np.arange(24, 30)
forecast     = np.polyval(coeffs, forecast_x)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 4), dpi=150, sharex=False)
fig.patch.set_facecolor(LGREY)
for ax in [ax1, ax2]: ax.set_facecolor(LGREY)

ax1.bar(months - 0.2, solar_output, 0.4, color=AMBER, alpha=0.85, label="Solar (MWh)")
ax1.bar(months + 0.2, wind_output,  0.4, color=TEAL,  alpha=0.85, label="Wind (MWh)")
ax1.plot(months, target, "--", color=RED, lw=1.4, label="Target 550 MWh/source")
ax1.set_title("Vogtech Renewables: Monthly Energy Output KPI by Source (24-Month)", fontsize=9, color=NAVY, pad=4)
ax1.set_ylabel("Output (MWh)", fontsize=7, color=SLATE)
ax1.legend(fontsize=6, ncol=3, loc="upper left")
ax1.set_xticks(months[::3])
ax1.set_xticklabels([labels[i] for i in range(0, 24, 3)], fontsize=6)
ax1.tick_params(axis='y', labelsize=6)

ax2.plot(months, total, "-o", color=NAVY, ms=3, lw=1.4, label="Actual Total")
ax2.plot(months, trend_line, "--", color=TEAL, lw=1.2, label="Trend")
ax2.plot(forecast_x, forecast, "--s", color=AMBER, ms=3, lw=1.2, label="6-Mo Forecast")
ax2.axhline(1050, color=RED, lw=1, ls=":", label="Capacity Target 1050 MWh")
ax2.set_title("Combined Production Trend and 6-Month ML Forecast", fontsize=9, color=NAVY, pad=4)
ax2.set_ylabel("Total Output (MWh)", fontsize=7, color=SLATE)
ax2.set_xlabel("Month", fontsize=7, color=SLATE)
ax2.legend(fontsize=6, ncol=4, loc="upper left")
ax2.set_xticks(list(months[::3]) + list(forecast_x))
ax2.set_xticklabels([labels[i] for i in range(0, 24, 3)] + [f"F{i}" for i in range(1, 7)], fontsize=6)
ax2.tick_params(axis='y', labelsize=6)

plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches="tight")
plt.close()
