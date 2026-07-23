"""
Per-OT LAT styles.
"""

import numpy as np

from socolors.core import FrozenDictWithAttrs, make_tri_thicker, make_x_thicker

# LF: o6
# MF: o5, o4, o3, o2, i1, i3, i4, i6
# HF: o1, i2, i5, c1

colors = FrozenDictWithAttrs(
    {
        "o6": "#DC050C",
        "o5": "#4EB265",
        "o4": "#90C987",
        "o3": "#CAE0AB",
        "o2": "#F7F056",
        "i1": "#F7CB45",
        "i3": "#F4A736",
        "i4": "#EE8026",
        "i6": "#E65518",
        "o1": "#AE76A3",
        "i2": "#882E72",
        "i5": "#5289C7",
        "c1": "#7BAFDE",
    }
)

symbols = FrozenDictWithAttrs(
    {
        "o6": make_x_thicker(thickness=0.25, rotation=0.0),
        "o5": ">",
        "o4": "<",
        "o3": "p",
        "o2": "^",
        "i1": "v",
        "i3": "s",
        "i4": "o",
        "i6": "d",
        "o1": make_tri_thicker(thickness=0.25, rotation=0.0),
        "i2": make_tri_thicker(thickness=0.25, rotation=90.0),
        "i5": make_tri_thicker(thickness=0.25, rotation=180.0),
        "c1": make_tri_thicker(thickness=0.25, rotation=270.0),
    }
)

symbols_plotly_names = FrozenDictWithAttrs(
    {
        "o6": "x",
        "o5": "triangle-right",
        "o4": "triangle-left",
        "o3": "pentagon",
        "o2": "triangle-up",
        "i1": "triangle-down",
        "i3": "square",
        "i4": "circle",
        "i6": "diamond",
        "o1": "y-up",
        "i2": "y-right",
        "i5": "y-down",
        "c1": "y-left",
    }
)

if __name__ == "__main__":
    import sys

    import matplotlib.pyplot as plt
    import numpy as np

    fig, ax = plt.subplots(2, figsize=(8, 6), height_ratios=[1, 2])

    for i, (band, color) in enumerate(colors.items()):
        ax[0].scatter(
            i,
            0,
            color=color,
            marker=symbols[band],
            s=200,
            label=f"{band} ({color})",
        )

        ax[1].plot(
            np.linspace(-2, len(colors) + 1, 128),
            np.cumsum(np.random.randn(128)),
            color=f"{color}",
        )

    for a in ax:
        a.set_xlim(-1, len(colors))
        a.set_yticks([])
        a.set_xticks([])

    ax[0].set_title("LAT Per-OT Colors and Symbols")
    ax[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.05), ncol=4)
    plt.tight_layout()

    if sys.argv[1:]:
        plt.savefig(f"{sys.argv[1]}")
    else:
        plt.show()
