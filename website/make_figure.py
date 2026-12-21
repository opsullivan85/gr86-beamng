# /// script
# dependencies = ["matplotlib", "numpy"]
# ///
"""Figure for the GR86 page on owen-sullivan.com.

    uv run website/make_figure.py    # from the repo root; writes website/out/gr86.png

Left: road speed in each gear up to the limiter, from the gearing in the README
(the ratios are the ones in mod/vehicles/bx/gr86_2025/bx_gr86_powertrain.jbeam).
Right: the brake test results in the README (tools/brake_test.py), base vs winter tyres.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent / "out"
GEARS = [3.626, 2.188, 1.541, 1.213, 1.000, 0.767]
FINAL, LIMITER = 4.10, 7400
TYRE_D = (17 * 25.4 + 2 * 215 * 0.45) / 1000  # 215/45R17, metres
ACCENT, MUTED, GRID, WINTER = "#4b45d6", "#6b6b78", "#e4e4ea", "#3d9bb5"

# Full ABS stop, 45 to 11 km/h, average deceleration in g (README). Wet asphalt base is a range.
BRAKES = {"Ice": (0.21, 0.30), "Snow": (0.27, 0.36), "Wet asphalt": ((0.74, 0.82), 0.76), "Dry asphalt": (1.09, 0.92)}


def kmh(rpm: np.ndarray, gear: float) -> np.ndarray:
    return rpm / (gear * FINAL) * np.pi * TYRE_D * 60 / 1000


def main() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.35, 1]})

    # Sawtooth: shift at the limiter, drop to the next gear's rpm at the same speed.
    rpm = np.linspace(1000, LIMITER, 50)
    for i, g in enumerate(GEARS):
        v = kmh(rpm, g)
        ax1.plot(v, rpm, color=ACCENT, lw=2)
        ax1.text(v[-1], LIMITER + 150, f"{i + 1}", ha="center", color=ACCENT, fontsize=10, fontweight="bold")
        if i + 1 < len(GEARS):
            ax1.plot([v[-1], v[-1]], [LIMITER, LIMITER * GEARS[i + 1] / g], color=ACCENT, lw=1, ls=":")
    ax1.axhline(LIMITER, color="#d9534f", lw=1, ls="--")
    ax1.text(4, LIMITER - 380, "7,400 rpm limiter", color="#d9534f", fontsize=9)
    ax1.set_xlabel("road speed (km/h)", color=MUTED)
    ax1.set_ylabel("engine speed (rpm)", color=MUTED)
    ax1.set_title("Speed in each gear (gearing only, not drag-limited)", fontsize=11)
    ax1.set_ylim(800, 8000)
    ax1.set_xlim(0, kmh(np.array(LIMITER), GEARS[-1]) * 1.04)

    names = list(BRAKES)
    x = np.arange(len(names))
    base = [np.mean(b) if isinstance(b, tuple) else b for b, _ in BRAKES.values()]
    half = [(b[1] - b[0]) / 2 if isinstance(b, tuple) else 0 for b, _ in BRAKES.values()]
    winter = [w for _, w in BRAKES.values()]
    ax2.bar(x - 0.2, base, 0.38, color=ACCENT, label="stock tyres")
    for xi, b, h in zip(x, base, half):
        if h:  # a range over repeated runs
            ax2.errorbar(xi - 0.2, b, yerr=h, color=MUTED, capsize=3, lw=1)
    ax2.bar(x + 0.2, winter, 0.38, color=WINTER, label="studded winter tyres")
    for xi, b, w, h in zip(x, base, winter, half):
        ax2.text(xi - 0.2, b + 0.03 + h, f"{b:.2f}", ha="center", fontsize=8, color=MUTED)
        ax2.text(xi + 0.2, w + 0.03, f"{w:.2f}", ha="center", fontsize=8, color=MUTED)
    ax2.set_xticks(x, names)
    ax2.set_ylabel("average deceleration (g)", color=MUTED)
    ax2.set_title("ABS stop from 45 km/h", fontsize=11)
    ax2.legend(frameon=False, fontsize=9, loc="upper left")
    ax2.set_ylim(0, 1.25)

    for ax in (ax1, ax2):
        ax.grid(color=GRID, lw=0.8, axis="y" if ax is ax2 else "both")
        ax.set_axisbelow(True)
        ax.tick_params(colors=MUTED, length=0)
        for s in ax.spines.values():
            s.set_visible(False)
    fig.tight_layout()
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / "gr86.png", dpi=170, facecolor="white")


if __name__ == "__main__":
    plt.rcParams["font.family"] = "DejaVu Sans"
    main()
