# hofmeister

My colour palette and figure style for matplotlib. The
same one used in Igor Pro, so figures look identical whichever
tool made them.

![gallery](examples/gallery.png)

## Install

```bash
pip install git+https://github.com/magonji/hofmeister.git
```

or, working on it locally:

```bash
git clone https://github.com/magonji/hofmeister.git
cd hofmeister
pip install -e ".[dev]"
```

## Use

```python
import matplotlib.pyplot as plt
import hofmeister as hf

hf.use()                                   # fonts + colormaps + rcParams

fig, ax = plt.subplots()
ax.plot(wavenumber, absorbance, color=hf.PRIMARY)
ax.set_xlabel(hf.qlabel("Wavenumber", "cm^-1"))   # -> Wavenumber / cm⁻¹
ax.set_ylabel(hf.qlabel("Absorbance"))
hf.finish(ax)                              # enforce the box, per axes
fig.savefig("figure.png")
```

For one block only, without touching the global state:

```python
with hf.context():
    fig, ax = plt.subplots()
```

## The house rules

`hf.use()` sets all of this; the point of each rule is worth knowing.

| Rule | Why |
|---|---|
| Full **box** — four spines, top and right as mirror axes with no ticks and no labels | The data area is bounded, so values can be read off against the far edge |
| **No grid** | Grid lines compete with data |
| Font **Myriad**, falling back gracefully | House font; see below |
| **All text bold** — labels, tick numbers, legend | Same look as the Igor figures; reads well when shrunk to a column |
| Axes and ticks **1.5 pt** | The box holds its own at print size |
| Markers with a **dark edge** (`INK`) | Light colours (orange, green) stay visible on white |
| Units **after a slash**: `Age / days` | The plotted numbers *are* the quantity divided by its unit |
| Ticks pointing **out** | They never overlap a data point |
| Legend **without a frame** | One less box |

`hf.finish(ax)` re-applies the box and kills the grid on a single axes. Use it
whenever the plot was drawn by code that ignores your rcParams — seaborn,
`df.plot()`, twin axes, insets. `hf.finish_fig(fig)` does the whole figure.

### Axis labels

```python
hf.qlabel("Absorbance")               # 'Absorbance'          (dimensionless)
hf.qlabel("Age", "days")              # 'Age / days'
hf.qlabel("Wavenumber", "cm^-1")      # 'Wavenumber / cm⁻¹'
hf.qlabel("Age", "days", "10^3")      # 'Age / 10³ days'
```

Caret exponents become real superscripts via mathtext, which renders in any
font — Myriad itself has no unicode superscript-minus glyph.

## The palette

The colours of the figures in my papers, taken exactly from an original SVG.

**`CAT` — 7 categorical colours.** For series that are different *kinds* of
thing: species, treatments, models. Applied as the default property cycle, and
available by name in `hf.COLORS`.

| petrol | red | green | orange | cobalt | magenta | sage |
|---|---|---|---|---|---|---|
| `#0085A1` | `#B31000` | `#41A100` | `#EA7C00` | `#0044B3` | `#B3007A` | `#5F8160` |

```python
ax.plot(x, y, color=hf.COLORS["red"])
```

Orange (2.8:1 on white) and green (3.3:1) are fine for markers with their dark
edge and for 1.5 pt lines, but not for text. Petrol and cobalt are both blue:
when they appear together, give them different markers.

**`SEQ` — a 19-step ramp**, petrol → orange → red → very dark grey
(`#242424`), sampled in OKLab with the four anchors at steps 0, 6, 12 and 18.
For quantities that are *ordered*: age, dose, time, concentration. Registered as
the colormap `'hofmeister'` (and `'hofmeister_r'`), and set as `image.cmap`.

Its lightness is not monotonic: it rises from the blue to the orange, then falls
to the grey. In colour that reads well; printed in greyscale, the first third
gets confused with the middle. If a figure may end up in grey, use only the
orange → grey part: `hf.sequential(n, lo=1/3)`.

```python
hf.categorical(4)              # first 4 categorical colours (cycles past 7)
hf.sequential(6)               # 6 colours spread along the ramp
hf.sequential(6, lo=1/3)       # ... orange -> grey only, safe in greyscale
hf.mono_cmap(hf.PRIMARY)      # white -> one colour, for single-hue heatmaps
plt.imshow(z, cmap="hofmeister")
```

Named roles, so a figure's meaning survives a palette change. Use them for
meaning (good, bad, reference) and `hf.COLORS` for plain categories, not both
in one figure: `NEG` and `COLORS["red"]` are the same red.

```python
hf.PRIMARY   # #0085A1  default accent — one series, one colour
hf.DEEP      # #0044B3  emphasis: the highlighted / winning case
hf.POS       # #41A100  good, improvement
hf.NEG       # #B31000  bad, loss
hf.GOLD      # #EA7C00  attention, annotation
hf.MUTED     # #A6A6A6  context, reference lines (neutral grey)
hf.INK       # #1A1A1A  text, axes and marker edges (very dark grey, not pure black)
```

Coming from Igor? `hf.color_traces(ax)` and `hf.ramp_traces(ax)` are the
twins of `Hofmeister_ColorTraces` and `Hofmeister_RampTraces` — they recolour lines that are
already drawn. The original procedure file is kept in
[`igor/Hofmeister.ipf`](igor/Hofmeister.ipf).

## Fonts

The house font is **Myriad Pro**. It ships with Adobe applications, so many
machines will not have it, and matplotlib does not index Adobe's OTFs even
where it is installed. `hf.use()` therefore searches the usual font
directories for it, and otherwise walks down a fallback stack of humanist sans
faces — Source Sans 3, Avenir, Open Sans, Lato, PT Sans, Helvetica Neue, Arial
— ending at DejaVu Sans, which ships with matplotlib. **Figures always render;
they just look their best where Myriad exists.**

```python
hf.resolved_font()     # which face you actually got
hf.has_myriad()        # False on most machines
hf.use(warn_font=True) # say so, once, at the start of a script
hf.add_font_dir("~/fonts/myriad")   # fonts kept somewhere unusual
```

Closest free substitute: [Source Sans 3](https://github.com/adobe-fonts/source-sans/releases)
— download, install as usual, then delete matplotlib's font cache
(`rm -rf ~/.matplotlib/fontlist-*.json`) so it gets noticed.

## Without importing the package

```python
import hofmeister, matplotlib.pyplot as plt
hofmeister.install_mplstyle()     # once, copies into matplotlib's config dir
plt.style.use("hofmeister")       # then anywhere, e.g. in a notebook
```

`hf.use()` remains the complete option — a `.mplstyle` file cannot register
colormaps or hunt for Myriad on disk.

## Tweaks

```python
hf.use(font_size=13, linewidth=2.0, dpi=300)   # posters, print
hf.rc_params()                                  # the settings as a plain dict
```

## Tests

```bash
pytest
```

## Licence

MIT — see [LICENSE](LICENSE). Use it, fork it, change the colours.
