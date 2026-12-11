"""Hofmeister colour palette.

Two tables, the same as the Igor Pro procedure ``Hofmeister_MakeColorTables``: the
colours of the figures in my papers, taken exactly from an original SVG.

* ``CAT`` — 7 categorical colours, for series that are *different kinds*
  of thing (species, treatments, models). Also by name in ``COLORS``.
* ``SEQ`` — a 19-step sequential ramp, petrol -> orange -> red ->
  very dark grey, sampled in OKLab with the four anchors at steps 0, 6, 12
  and 18. For quantities that are *ordered* (age, dose, time, concentration).

Everything else here is convenience: named roles, colormaps, and helpers that
sample either table for an arbitrary number of series.
"""

from __future__ import annotations

import matplotlib as mpl
from matplotlib.colors import LinearSegmentedColormap, ListedColormap

__all__ = [
    "CAT", "SEQ", "PRIMARY", "DEEP", "POS", "NEG", "GOLD", "MUTED",
    "INK", "COLORS", "cat_cmap", "seq_cmap", "seq_cmap_r", "categorical", "sequential",
    "mono_cmap", "register_colormaps",
]

# --- the tables -------------------------------------------------------------

#: The categorical colours by name, in cycle order.
COLORS = {
    "petrol":  "#0085A1",
    "red":     "#B31000",
    "green":   "#41A100",
    "orange":  "#EA7C00",
    "cobalt":  "#0044B3",
    "magenta": "#B3007A",
    "sage":    "#5F8160",
}

#: Categorical palette (7 colours), in cycle order.
CAT = list(COLORS.values())

#: Sequential ramp (19 steps): petrol -> orange -> red -> dark grey.
#: Lightness is not monotonic: it rises to the orange (step 6) and then
#: falls, so in greyscale the first third is ambiguous.
SEQ = [
    "#0085A1", "#518792", "#778882", "#978870", "#B4865B", "#CF8240",
    "#EA7C00", "#E16D00", "#D85E00", "#CF4F00", "#C63E00", "#BD2B00",
    "#B31000", "#9A1F12", "#82261A", "#6A291F", "#532922", "#3C2724",
    "#242424",
]

# --- semantic roles ---------------------------------------------------------

PRIMARY = COLORS["petrol"]  #: default accent — one series, one colour
DEEP = COLORS["cobalt"]     #: emphasis — the highlighted / winning case
POS = COLORS["green"]       #: "good", improvement
NEG = COLORS["red"]         #: "bad", loss
GOLD = COLORS["orange"]     #: attention, annotation
MUTED = "#A6A6A6"           #: context, reference lines, ignored series — a
                            #: true neutral, outside the palette, so it recedes
INK = "#1A1A1A"             #: text, axes, ticks and marker edges — a very
                            #: dark grey rather than pure black

# --- colormaps --------------------------------------------------------------

seq_cmap = LinearSegmentedColormap.from_list("hofmeister", SEQ)
seq_cmap_r = seq_cmap.reversed()  # name: hofmeister_r
cat_cmap = ListedColormap(CAT, name="hofmeister_cat")


def register_colormaps() -> None:
    """Make ``'hofmeister'``, ``'hofmeister_r'`` and ``'hofmeister_cat'`` usable by name.

    Called for you by :func:`hofmeister.use`; safe to call repeatedly.
    """
    for cm in (seq_cmap, seq_cmap_r, cat_cmap):
        try:
            if cm.name in mpl.colormaps:
                continue          # already there; re-registering only warns
            mpl.colormaps.register(cm)
        except (ValueError, AttributeError):  # older matplotlib
            pass


def mono_cmap(color: str | None = None, name: str = "hofmeister_mono",
              light: str = "white") -> LinearSegmentedColormap:
    """Single-hue ramp ``light`` -> ``color``.

    For a magnitude that should stay in one colour (e.g. a heatmap that must
    match the series it belongs to). Defaults to the primary blue.
    """
    return LinearSegmentedColormap.from_list(name, [light, color or PRIMARY])


# --- sampling helpers -------------------------------------------------------

def categorical(n: int | None = None) -> list[str]:
    """First *n* categorical colours (cycling past 7, as Igor's ``mod`` does)."""
    if n is None:
        return list(CAT)
    if n < 0:
        raise ValueError("n must be >= 0")
    return [CAT[i % len(CAT)] for i in range(n)]


def sequential(n: int, lo: float = 0.0, hi: float = 1.0) -> list[str]:
    """*n* colours evenly spaced along the sequential ramp.

    The Python twin of Igor's ``Hofmeister_RampTraces``: use it when the series are
    ordered (ages, concentrations, days). ``lo``/``hi`` trim the ends of the
    ramp — ``sequential(n, hi=0.85)`` drops the darkest end (the grey), and
    ``sequential(n, lo=1/3)`` keeps only the monotonic orange -> grey part,
    which survives greyscale printing.
    """
    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0:
        return []
    if n == 1:
        return [mpl.colors.to_hex(seq_cmap(lo))]
    step = (hi - lo) / (n - 1)
    return [mpl.colors.to_hex(seq_cmap(lo + i * step)) for i in range(n)]
