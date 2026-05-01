"""
C.H. Robinson Canada — Project 2
CUSMA Rules of Origin Audit: HS Classification & Duty Rate Analysis
Chart Pair C (HS Classification & Duty) | Seed 1019
Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 1019
NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

rng = np.random.default_rng(SEED)

chapters = [
    'Ch.84 Machinery', 'Ch.85 Electronics', 'Ch.72 Steel',
    'Ch.39 Plastics', 'Ch.87 Vehicles', 'Ch.76 Aluminium',
    'Ch.94 Furniture', 'Ch.63 Textiles', 'Ch.30 Pharma', 'Ch.21 Food'
]
volumes = [2240, 1870, 1430, 1100, 980, 760, 640, 580, 420, 310]

chap_short = ['Ch.84','Ch.85','Ch.72','Ch.39','Ch.87','Ch.76','Ch.94','Ch.63']
mfn_rates   = [3.5, 6.5, 2.0, 5.5, 6.1, 4.0, 7.0, 14.0]
cusma_rates  = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 3.5]
x = np.arange(len(chap_short))
width = 0.35

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

# --- Ax1: Horizontal Bar Volume ---
ax1.set_facecolor(LGREY)
bar_colors = [RED if i < 2 else TEAL for i in range(len(chapters))]
ax1.barh(chapters, volumes, color=bar_colors, alpha=0.85)
for i, v in enumerate(volumes):
    ax1.text(v + 20, i, str(v), va='center', fontsize=7, color=NAVY)
ax1.set_title('Top 10 HS Chapters by Annual Import Volume', fontsize=10, fontweight='bold', color=NAVY, pad=8)
ax1.set_xlabel('Annual Shipment Count', fontsize=8, color=SLATE)
ax1.tick_params(axis='y', labelsize=7)
ax1.tick_params(axis='x', labelsize=7)
ax1.set_xlim(0, 2800)
ax1.grid(axis='x', alpha=0.35, color='white')
ax1.invert_yaxis()

# --- Ax2: MFN vs CUSMA Grouped Bar ---
ax2.set_facecolor(LGREY)
ax2.bar(x - width/2, mfn_rates, width, color=NAVY, alpha=0.85, label='MFN Rate (%)')
ax2.bar(x + width/2, cusma_rates, width, color=TEAL, alpha=0.85, label='CUSMA Rate (%)')
ax2.annotate('Textiles:\nYarn-Forward\nRoO Gap', xy=(7 + width/2, cusma_rates[7] + 0.2),
             xytext=(5.8, 12.5), fontsize=6.5, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=0.9))
ax2.set_title('MFN vs. CUSMA Preferential Duty Rates by HS Chapter', fontsize=10, fontweight='bold', color=NAVY, pad=8)
ax2.set_xlabel('HS Chapter', fontsize=8, color=SLATE)
ax2.set_ylabel('Duty Rate (%)', fontsize=8, color=SLATE)
ax2.set_xticks(x)
ax2.set_xticklabels(chap_short, fontsize=7)
ax2.tick_params(axis='y', labelsize=7)
ax2.legend(fontsize=7)
ax2.grid(axis='y', alpha=0.35, color='white')

plt.tight_layout(pad=1.5)
out_path = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out_path, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("chart_p2.png saved ->", out_path)
