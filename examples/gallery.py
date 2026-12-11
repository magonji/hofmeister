#!/usr/bin/env python3
"""Render examples/gallery.png — every part of the style in one figure.

    python examples/gallery.py
"""
import os

import matplotlib.pyplot as plt
import numpy as np

import hofmeister as hf

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    hf.use()
    rng = np.random.default_rng(0)
    axd = plt.figure(figsize=(16, 7)).subplot_mosaic(
        [["cat", "seq", "scatter", "map"],
         ["roles", "mono", "palette", "palette"]])
    fig = axd["cat"].figure

    # 1 — categorical series: different kinds of thing
    ax = axd["cat"]
    x = np.linspace(0, 2 * np.pi, 200)
    for i in range(5):
        ax.plot(x, np.sin(x + i * 0.5), label=f"series {i + 1}")
    ax.set_xlabel(hf.qlabel("Time", "s"))
    ax.set_ylabel(hf.qlabel("Signal", "V", "10^-3"))
    ax.set_title("Categorical palette")
    ax.set_ylim(-1.7, 1.15)
    ax.legend(ncol=3, loc="lower center", fontsize=8)

    # 2 — sequential ramp: ordered series (here, ageing spectra)
    ax = axd["seq"]
    wn = np.linspace(1800, 900, 400)
    n = 9
    for i, col in enumerate(hf.sequential(n, hi=0.85)):
        y = (np.exp(-((wn - 1650) / 40) ** 2) * (1 - 0.06 * i)
             + np.exp(-((wn - 1080) / 30) ** 2) * (0.4 + 0.07 * i))
        ax.plot(wn, y, color=col, label=f"{i * 3} d" if i in (0, n - 1) else None)
    ax.invert_xaxis()
    ax.set_xlabel(hf.qlabel("Wavenumber", "cm^-1"))
    ax.set_ylabel(hf.qlabel("Absorbance"))
    ax.set_title("Sequential ramp")
    ax.legend(loc="upper right")

    # 3 — scatter coloured by a quantity
    ax = axd["scatter"]
    x = rng.normal(size=250)
    y = x * 0.8 + rng.normal(scale=0.6, size=250)
    sc = ax.scatter(x, y, c=x + y, cmap="hofmeister", s=22, linewidths=0.5)
    fig.colorbar(sc, ax=ax, label=hf.qlabel("Score"))
    ax.set_xlabel(hf.qlabel("Measured age", "days"))
    ax.set_ylabel(hf.qlabel("Predicted age", "days"))
    ax.set_title("Scatter + colormap")

    # 4 — bars with the semantic roles
    ax = axd["roles"]
    names = ["baseline", "tuned", "transfer", "wild"]
    vals = [0.62, 0.78, 0.55, 0.31]
    cols = [hf.MUTED, hf.DEEP, hf.POS, hf.NEG]
    ax.bar(names, vals, color=cols, edgecolor=hf.INK, linewidth=0.6)
    ax.axhline(0.5, color=hf.MUTED, ls="--", lw=1)
    ax.set_ylabel(hf.qlabel("R²"))
    ax.set_title("Semantic roles")

    # 5 — heatmap in a single hue
    ax = axd["mono"]
    z = np.outer(np.hanning(20), np.hanning(20)) + rng.normal(scale=0.05, size=(20, 20))
    im = ax.imshow(z, cmap=hf.mono_cmap(hf.PRIMARY), aspect="auto")
    fig.colorbar(im, ax=ax, label=hf.qlabel("Intensity", "a.u."))
    ax.set_xlabel(hf.qlabel("Column"))
    ax.set_ylabel(hf.qlabel("Row"))
    ax.set_title("mono_cmap")

    # 6 — a smooth field on the sequential colormap
    ax = axd["map"]
    gx, gy = np.meshgrid(np.linspace(-3, 3, 300), np.linspace(-3, 3, 300))
    field = (np.exp(-((gx - 0.6) ** 2 + gy ** 2))
             + 0.6 * np.exp(-((gx + 1.2) ** 2 + (gy - 1) ** 2) / 0.5))
    im = ax.imshow(field, cmap="hofmeister", origin="lower", extent=(-3, 3, -3, 3))
    fig.colorbar(im, ax=ax, label=hf.qlabel("Intensity", "a.u."))
    ax.set_xlabel(hf.qlabel("x", "mm"))
    ax.set_ylabel(hf.qlabel("y", "mm"))
    ax.set_title("Colormap 'hofmeister'")

    # 7 — the palette itself
    ax = axd["palette"]
    ncat, nseq = len(hf.CAT), len(hf.SEQ)
    for i, c in enumerate(hf.CAT):
        ax.add_patch(plt.Rectangle((i, 1.15), 0.92, 0.75, color=c))
    for i, c in enumerate(hf.SEQ):
        ax.add_patch(plt.Rectangle((i * ncat / nseq, 0.1), ncat / nseq, 0.75, color=c))
    ax.set_xlim(0, ncat)
    ax.set_ylim(0, 2.1)
    ax.set_xticks([])
    ax.set_yticks([1.5, 0.5])
    ax.set_yticklabels(["CAT", "SEQ"])
    ax.set_title("The palette")

    hf.finish_fig(fig)
    fig.tight_layout()
    out = os.path.join(HERE, "gallery.png")
    fig.savefig(out, dpi=150)
    print(f"font in use: {hf.resolved_font()}")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
