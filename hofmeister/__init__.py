"""hofmeister — Mario González-Jiménez's matplotlib palette and figure style.

    import matplotlib.pyplot as plt
    import hofmeister as hf

    hf.use()

    fig, ax = plt.subplots()
    ax.plot(x, y, color=hf.PRIMARY)
    ax.set_xlabel(hf.qlabel("Wavenumber", "cm^-1"))
    ax.set_ylabel(hf.qlabel("Absorbance"))
    hf.finish(ax)
"""

from .colors import (CAT, SEQ, PRIMARY, DEEP, POS, NEG, GOLD, MUTED,
                     INK, COLORS, cat_cmap, seq_cmap, seq_cmap_r, categorical,
                     sequential, mono_cmap, register_colormaps)
from .fonts import (FONT_STACK, add_font_dir, available_fonts, has_myriad,
                    register_local_fonts, resolved_font)
from .style import (STYLE_PATH, apply, color_traces, context, finish,
                    finish_fig, install_mplstyle, qlabel, ramp_traces,
                    rc_params, use)

__version__ = "0.1.0"

__all__ = [
    # palette
    "CAT", "SEQ", "PRIMARY", "DEEP", "POS", "NEG", "GOLD", "MUTED",
    "INK", "COLORS", "cat_cmap", "seq_cmap", "seq_cmap_r", "categorical", "sequential",
    "mono_cmap", "register_colormaps",
    # fonts
    "FONT_STACK", "add_font_dir", "available_fonts", "has_myriad",
    "register_local_fonts", "resolved_font",
    # style
    "use", "apply", "context", "rc_params", "finish", "finish_fig", "qlabel",
    "color_traces", "ramp_traces", "install_mplstyle", "STYLE_PATH",
    "__version__",
]
