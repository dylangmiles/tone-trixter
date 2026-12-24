"""Usable dynamic range, board by board — Episode 6's chart with Rev A added as bar 7.

Run: python -I snr_journey.py out.svg
Bars 1–6 are the published Episode 6 values. Bar 7 (Rev A board #3 in the 1590XX, 2026-11-22, guitar
plugged in, phantom off): overall RMS −97.9 dBFS read straight off the ADC over USB (board2_chA_noise_baseline captures/enclosure-02),
against the Rev A clip point measured at 0 dBFS → ~98 dB. Different path from bar 6 (output via the GC-8), so it's drawn
hatched with a method break, not as a smooth continuation. Bars are told apart by label + pattern, not hue.
"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BG, INK, MUTE, GRID = "#fbfaf8", "#2b2b2b", "#6b6560", "#ddd8d0"
RED, BLUE, GREY, GREEN = "#b2382b", "#2c5aa0", "#9b9b9b", "#2f6b3a"

bars = [  # label, note, value, shown text, colour, style
    ("Breadboard", "noise beats signal", -46, "-46 dB", GREY, "solid"),
    ("First proto", "shorter traces", 10, "+10 dB", RED, "solid"),
    ("In the box", "V1, copper-lined", 30, "+30 dB", RED, "solid"),
    ("Re-staged", "headroom reclaimed", 51, "+51 dB", RED, "solid"),
    ("Daisy, bare box", "floor = mains hum", 65, "+65 dB", RED, "solid"),
    ("Daisy, closed box", "floor = the instrument", 96, "≥96 dB", BLUE, "open-top"),
    ("Rev A, in the box", "hum gone", 98, "≈98 dB", GREEN, "hatched"),
]

plt.rcParams.update({"font.family": "Helvetica", "svg.fonttype": "none"})
fig, ax = plt.subplots(figsize=(11.2, 5.6), dpi=100)
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
xs = list(range(len(bars)))

for y in range(-40, 101, 20):
    ax.axhline(y, color=GRID, lw=1, zorder=0)
    ax.text(-0.62, y, f"{y:+d}" if y else "+0", ha="right", va="center", color=MUTE, fontsize=10)
ax.axhline(0, color=MUTE, lw=1.4, zorder=1)

ax.plot(xs[:6], [b[2] for b in bars[:6]], color=MUTE, alpha=0.6, marker="o", ms=4, lw=1, zorder=2)
ax.plot(xs[5:], [b[2] for b in bars[5:]], color=MUTE, alpha=0.6, marker="o", ms=4, lw=1, ls=(0, (3, 3)), zorder=2)

for x, (lab, note, v, txt, col, style) in zip(xs, bars):
    kw = dict(width=0.5, color=col, alpha=0.9, zorder=3, edgecolor=col)
    if style == "hatched":
        kw.update(color="none", edgecolor=col, hatch="////", linewidth=2)
    ax.bar(x, v, **kw)
    if style == "open-top":
        ax.plot([x - 0.25, x + 0.25], [v, v], color=BG, lw=3, zorder=4)
        ax.plot([x - 0.25, x + 0.25], [v, v], color=col, lw=2, ls=(0, (3.7, 1.6)), zorder=5)
    if v >= 0:
        ax.text(x, v + 3.5, txt, ha="center", fontsize=15, fontweight="bold", color=INK)
        ax.text(x, -8.5, lab, ha="center", fontsize=11, fontweight="bold", color=INK)
        ax.text(x, -17, note, ha="center", fontsize=9.5, color=MUTE)
    else:
        ax.text(x, v - 9, txt, ha="center", fontsize=15, fontweight="bold", color=INK)
        ax.text(x, 5.5, lab, ha="center", fontsize=11, fontweight="bold", color=INK)
        ax.text(x, 14.5, note, ha="center", fontsize=9.5, color=MUTE)

# method break before bar 7
ax.axvline(5.5, color=MUTE, lw=1, ls=(0, (2, 3)), zorder=1)
ax.text(5.53, -36, "new method:\nno instrument\nin the way", fontsize=9, color=MUTE, va="center")

ax.set_xlim(-0.75, len(bars) - 0.4); ax.set_ylim(-52, 110)
ax.axis("off")
fig.text(0.06, 0.93, "Usable dynamic range, board by board", fontsize=15, fontweight="bold", color=INK)
fig.text(0.06, 0.855, "0 dB line = signal equals noise · bars 1–3: earlier instruments and metrics · bars 4–6: one rig, ADC clip level minus noise floor, full band\n"
         "bar 7: floor read straight off the converter over USB, guitar plugged in, box closed; clip point measured at 0 dBFS", fontsize=9.5, color=MUTE)
plt.subplots_adjust(left=0.06, right=0.99, top=0.82, bottom=0.03)
fig.savefig(sys.argv[1], facecolor=BG)
print("wrote", sys.argv[1])
