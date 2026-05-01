"""
C.H. Robinson Canada — Project 1
Trans-Pacific Ocean Freight Rate Analysis: FAK vs. NAC vs. Transit Time
Chart Pair B (Freight Cost & Transit Time) | Seed 1018
Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 1018
NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

rng = np.random.default_rng(SEED)
months = np.arange(1, 25)
month_labels = [
    "Jan","Feb","Mar","Apr","May","Jun",
    "Jul","Aug","Sep","Oct","Nov","Dec",
    "Jan","Feb","Mar","Apr","May","Jun",
    "Jul","Aug","Sep","Oct","Nov","Dec"
]

# FAK and NAC rates USD/TEU
fak_base = 2800 + np.arange(24) * -12
fak_noise = rng.normal(0, 180, 24)
fak_rate = np.clip(fak_base + fak_noise, 1800, 4500)
fak_rate[15] = 4100
fak_rate[16] = 4250

nac_base = fak_base * 0.82
nac_noise = rng.normal(0, 80, 24)
nac_rate = np.clip(nac_base + nac_noise, 1600, 3900)
nac_rate[15] = 3650
nac_rate[16] = 3800

# Transit days
transit_noise = rng.normal(0, 1.8, 24)
transit_days = np.clip(18 + transit_noise, 13, 26).round(1)
transit_days[8]  = 24.5
transit_days[20] = 25.2

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

# --- Ax1: FAK vs NAC Rates ---
ax1.set_facecolor(LGREY)
ax1.plot(months, fak_rate, color=NAVY, linewidth=2.2, marker='o', markersize=3, label='FAK Rate (USD/TEU)')
ax1.plot(months, nac_rate, color=TEAL, linewidth=2.2, marker='s', markersize=3, label='NAC Rate (USD/TEU)')
ax1.fill_between(months, nac_rate, fak_rate, alpha=0.12, color=AMBER, label='FAK-NAC Spread')
ax1.annotate('Peak Season\nSurge (Oct-Nov Y2)', xy=(16, fak_rate[15]),
             xytext=(18.5, 4300), fontsize=7, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=1.0))
ax1.set_title('Trans-Pacific Freight Rate: FAK vs. NAC (USD/TEU)', fontsize=10, fontweight='bold', color=NAVY, pad=8)
ax1.set_xlabel('Month (24-Month Period)', fontsize=8, color=SLATE)
ax1.set_ylabel('Ocean Freight Rate (USD/TEU)', fontsize=8, color=SLATE)
ax1.set_xticks(months[::3])
ax1.set_xticklabels(month_labels[::3], fontsize=7)
ax1.tick_params(axis='y', labelsize=7)
ax1.legend(fontsize=7, loc='upper right')
ax1.grid(axis='y', alpha=0.35, color='white')

# --- Ax2: Transit Time Bar ---
ax2.set_facecolor(LGREY)
ax2.bar(months, transit_days, color=TEAL, alpha=0.8, width=0.7, label='Avg Transit Days')
ax2.axhline(18, color=NAVY, linestyle='--', linewidth=1.5, label='18-day Baseline')
ax2.axhline(23, color=RED, linestyle=':', linewidth=1.0, label='Alert Threshold')
ax2.annotate('Typhoon\nDisruption', xy=(9, transit_days[8]),
             xytext=(11, 25.5), fontsize=7, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=1.0))
ax2.annotate('Port\nCongestion', xy=(21, transit_days[20]),
             xytext=(19, 26.0), fontsize=7, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=1.0))
ax2.set_title('Average Ocean Transit Time (Days) — TPEB Lane', fontsize=10, fontweight='bold', color=NAVY, pad=8)
ax2.set_xlabel('Month (24-Month Period)', fontsize=8, color=SLATE)
ax2.set_ylabel('Transit Time (Days)', fontsize=8, color=SLATE)
ax2.set_xticks(months[::3])
ax2.set_xticklabels(month_labels[::3], fontsize=7)
ax2.set_ylim(10, 28)
ax2.tick_params(axis='y', labelsize=7)
ax2.legend(fontsize=7, loc='upper right')
ax2.grid(axis='y', alpha=0.35, color='white')

plt.tight_layout(pad=1.5)
out_path = os.path.join(os.path.dirname(__file__), "chart_p1.png")
plt.savefig(out_path, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("chart_p1.png saved ->", out_path)
