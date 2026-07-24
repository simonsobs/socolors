"""
Per-platform SAT styles.
"""

from socolors.core import FrozenDictWithAttrs

colors = FrozenDictWithAttrs(
    {
        "satp1": "#33BBEE",
        "satp2": "#009988",
        "satp3": "#EE3377",
    }
)

symbols = FrozenDictWithAttrs(
    {
        "satp1": "o",
        "satp2": "d",
        "satp3": "^",
        # "satp4": "s",
        # "satp5": "p",
        # "satp6": "h",
    }
)

linestyles = FrozenDictWithAttrs(
    {
        "satp1": "solid",
        "satp2": "dotted",
        "satp3": "dashed",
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
    ax[0].set_title("SAT colors")

    ax[1].legend(loc="upper right")
    ax[1].set_title("Example sine waves with SAT colors")

    plt.tight_layout()

    if sys.argv[1:]:
        plt.savefig(f"{sys.argv[1]}")
    else:
        plt.show()