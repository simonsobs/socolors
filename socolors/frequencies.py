"""
Per-frequency band styles.
"""

from socolors.core import FrozenDictWithAttrs, make_tri_thicker, make_x_thicker

colors = FrozenDictWithAttrs(
    {
        "f030": "#FF4488",
        "f040": "#CC3311",
        "f090": "#F26522",
        "f150": "#009988",
        "f220": "#33BBEE",
        "f280": "#0077BB",
    }
)

linestyles = FrozenDictWithAttrs(
    {
        "f030": (0, (3, 5, 1, 5, 1, 5)),  # "dashdotdotted",
        "f040": (0, (3, 1, 1, 1, 1, 1)),  # "densley dashdotted",
        "f090": "solid",
        "f150": "dashed",
        "f220": "dashdot",
        "f280": "dotted",
    }
)

symbols = FrozenDictWithAttrs(
    {
        "f030": make_x_thicker(thickness=0.25, rotation=0.0),
        "f040": make_x_thicker(thickness=0.25, rotation=45.0),
        "f090": "o",
        "f150": "s",
        "f220": make_tri_thicker(thickness=0.25, rotation=0.0),
        "f280": make_tri_thicker(thickness=0.25, rotation=180.0),
    }
)

symbols_plotly_names = FrozenDictWithAttrs(
    {
        "f030": "x",
        "f040": "plus",
        "f090": "circle",
        "f150": "square",
        "f220": "triangle-up",
        "f280": "triangle-down",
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
            np.sin(np.linspace(-2, len(colors) + 1, 128) * (i + 1)),
            color=color,
            lw=2,
            label=f"{band} ({color})",
            linestyle=linestyles[band],
        )

    for a in ax:
        a.set_xlim(-1, len(colors))
        a.set_yticks([])
        a.set_xticks([])

    ax[0].set_ylim(-1, 1)
    ax[0].set_yticks([])
    ax[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.05), ncol=3)
    ax[0].set_title("Frequency band colors")

    ax[1].legend(loc="upper right")
    ax[1].set_title("Example sine waves with frequency band colors")

    plt.tight_layout()

    if sys.argv[1:]:
        plt.savefig(f"{sys.argv[1]}")
    else:
        plt.show()
