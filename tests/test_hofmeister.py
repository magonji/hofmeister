import re

import matplotlib
matplotlib.use("Agg")
import matplotlib as mpl
import matplotlib.pyplot as plt
import pytest

import hofmeister as hf

HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")


def test_palette_tables():
    assert len(hf.CAT) == 7
    assert len(hf.SEQ) == 19
    assert all(HEX.match(c) for c in hf.CAT + hf.SEQ)
    # the anchors that define the palette, straight from the Igor tables:
    # petrol -> orange -> red -> dark grey at steps 0, 6, 12, 18
    assert hf.CAT[0] == "#0085A1"
    assert [hf.SEQ[i] for i in (0, 6, 12, 18)] == \
        ["#0085A1", "#EA7C00", "#B31000", "#242424"]


def test_colours_by_name():
    assert hf.COLORS["petrol"] == "#0085A1"
    assert hf.COLORS["red"] == "#B31000"
    assert list(hf.COLORS.values()) == hf.CAT
    assert hf.DEEP == hf.COLORS["cobalt"]


def test_categorical_cycles_past_seven():
    assert hf.categorical(3) == hf.CAT[:3]
    assert hf.categorical(9)[7:] == hf.CAT[:2]
    assert hf.categorical() == hf.CAT
    assert hf.categorical(0) == []


def test_sequential_hits_both_ends():
    cols = hf.sequential(5)
    assert len(cols) == 5
    assert cols[0].lower() == hf.SEQ[0].lower()
    assert cols[-1].lower() == hf.SEQ[-1].lower()
    assert hf.sequential(1)[0].lower() == hf.SEQ[0].lower()
    assert hf.sequential(0) == []
    # trimming keeps you away from the dark-grey end
    assert hf.sequential(3, hi=0.5)[-1].lower() != hf.SEQ[-1].lower()


def test_colormaps_registered():
    hf.use()
    for name in ("hofmeister", "hofmeister_r", "hofmeister_cat"):
        assert mpl.colormaps[name] is not None
    assert mpl.rcParams["image.cmap"] == "hofmeister"


def test_qlabel():
    assert hf.qlabel("Absorbance") == "Absorbance"
    assert hf.qlabel("Age", "days") == "Age / days"
    assert hf.qlabel("Wavenumber", "cm^-1") == "Wavenumber / cm$^{-1}$"
    assert hf.qlabel("Age", "days", "10^3") == "Age / 10$^{3}$ days"
    assert hf.qlabel("E", "J^{-1}") == "E / J$^{-1}$"


def test_rcparams_house_rules():
    hf.use()
    rc = mpl.rcParams
    assert rc["axes.grid"] is False
    assert rc["axes.labelweight"] == "bold"
    assert all(rc[f"axes.spines.{s}"] for s in ("top", "right", "left", "bottom"))
    assert rc["xtick.top"] is False and rc["ytick.right"] is False
    assert rc["legend.frameon"] is False
    assert rc["font.weight"] == "bold"            # tick numbers bold too
    assert rc["axes.linewidth"] == 1.5
    assert rc["lines.markeredgecolor"] == hf.INK
    assert rc["axes.prop_cycle"].by_key()["color"] == hf.CAT


def test_finish_enforces_box_on_a_stray_axes():
    hf.use()
    fig, ax = plt.subplots()
    ax.grid(True)
    ax.spines["top"].set_visible(False)
    ax.tick_params(right=True)
    hf.finish(ax)
    assert all(ax.spines[s].get_visible() for s in ("top", "right", "left", "bottom"))
    assert not ax.xaxis._major_tick_kw.get("tick2On", False)
    plt.close(fig)


def test_finish_fig_covers_twins():
    hf.use()
    fig, ax = plt.subplots()
    tw = ax.twinx()
    tw.spines["top"].set_visible(False)
    hf.finish_fig(fig)
    assert tw.spines["top"].get_visible()
    plt.close(fig)


def test_context_restores_previous_params():
    mpl.rcdefaults()
    before = mpl.rcParams["axes.labelweight"]
    with hf.context():
        assert mpl.rcParams["axes.labelweight"] == "bold"
    assert mpl.rcParams["axes.labelweight"] == before


def test_igor_twins_recolour_lines():
    hf.use()
    fig, ax = plt.subplots()
    for _ in range(4):
        ax.plot([0, 1], [0, 1], color="black")
    hf.color_traces(ax)
    assert [l.get_color() for l in ax.get_lines()] == hf.CAT[:4]
    hf.ramp_traces(ax)
    assert [l.get_color().lower() for l in ax.get_lines()] == \
        [c.lower() for c in hf.sequential(4)]
    plt.close(fig)


def test_font_fallback_always_resolves():
    hf.use()
    assert hf.resolved_font() in hf.FONT_STACK
    assert isinstance(hf.has_myriad(), bool)
    # whatever is installed, a figure must still render
    fig, ax = plt.subplots()
    ax.set_xlabel(hf.qlabel("Wavenumber", "cm^-1"))
    fig.canvas.draw()
    plt.close(fig)


def test_mplstyle_file_loads():
    plt.style.use(hf.STYLE_PATH)
    assert mpl.rcParams["axes.labelweight"] == "bold"
    assert mpl.rcParams["axes.grid"] is False
    mpl.rcdefaults()


@pytest.mark.parametrize("cmap_fn", [hf.seq_cmap, hf.cat_cmap])
def test_cmaps_callable(cmap_fn):
    assert len(cmap_fn(0.5)) == 4
