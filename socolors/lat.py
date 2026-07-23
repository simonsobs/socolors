"""
Per-OT LAT styles.
"""

from socolors.core import FrozenDictWithAttrs
from matplotlib.markers import MarkerStyle, Path, Affine2D

import numpy as np

def make_tri_thicker(thickness=0.25, rotation=0.0):
    h = thickness / 2

    # Unit direction of the two angled spokes.
    a, b = np.array([0.8, 0.5]) / np.hypot(0.8, 0.5)
    p, q = b * h, a * h

    # Where the vertical spoke joins each angled spoke.
    t = (h - p) / a
    join_y = -q + b * t

    # Top of the central three-way join.
    top_y = h / a

    return MarkerStyle(Path(
        [
            [-h, -1.0],                 # bottom-left
            [ h, -1.0],                 # bottom-right
            [ h, join_y],               # vertical/right join
            [0.8 + p, 0.5 - q],         # right spoke, lower cap corner
            [0.8 - p, 0.5 + q],         # right spoke, upper cap corner
            [0.0, top_y],               # top center join
            [-0.8 + p, 0.5 + q],        # left spoke, upper cap corner
            [-0.8 - p, 0.5 - q],        # left spoke, lower cap corner
            [-h, join_y],               # vertical/left join
            [-h, -1.0],                 # close
        ],
        [
            Path.MOVETO,
            Path.LINETO,
            Path.LINETO,
            Path.LINETO,
            Path.LINETO,
            Path.LINETO,
            Path.LINETO,
            Path.LINETO,
            Path.LINETO,
            Path.CLOSEPOLY,
        ],
    ), transform=Affine2D().rotate_deg(rotation))

def make_x_thicker(thickness=0.4, rotation=0.0):
    half = thickness / 2
    extent = np.sqrt(2)  # diagonal-coordinate distance to the ±1 endpoints

    # Build the union of the two diagonal bars in rotated (u, v) coordinates.
    uv = np.array([
        [-half, -extent],
        [ half, -extent],
        [ half, -half],
        [ extent, -half],
        [ extent,  half],
        [ half,  half],
        [ half,  extent],
        [-half,  extent],
        [-half,  half],
        [-extent,  half],
        [-extent, -half],
        [-half, -half],
    ])

    # Rotate back to normal x/y coordinates.
    vertices = np.column_stack((
        (uv[:, 0] - uv[:, 1]) / np.sqrt(2),
        (uv[:, 0] + uv[:, 1]) / np.sqrt(2),
    ))
    vertices = np.vstack([vertices, vertices[0]])

    return MarkerStyle(Path(
        vertices,
        [Path.MOVETO] + [Path.LINETO] * (len(uv) - 1) + [Path.CLOSEPOLY],
    ), transform=Affine2D().scale(0.8).rotate_deg(rotation))


# LF: o6 
# MF: o5, o4, o3, o2, i1, i3, i4, i6
# HF: o1, i2, i5, c1

ot_colors = FrozenDictWithAttrs(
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

ot_symbols = FrozenDictWithAttrs(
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

ot_symbols_plotly_names = FrozenDictWithAttrs(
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
    import matplotlib.pyplot as plt
    import numpy as np

    fig, ax = plt.subplots(2, figsize=(8, 6), height_ratios=[1, 2])

    for i, (band, color) in enumerate(ot_colors.items()):
        ax[0].scatter(
            i,
            0,
            color=color,
            marker=ot_symbols[band],
            s=200,
            label=f"{band} ({color})",
        )

        ax[1].plot(
            np.linspace(-2, len(ot_colors) + 1, 128),
            np.cumsum(np.random.randn(128)),
            color=f"{color}",
        )

    for a in ax:
        a.set_xlim(-1, len(ot_colors))
        a.set_yticks([])
        a.set_xticks([])

    ax[0].set_title("LAT Per-OT Colors and Symbols")
    ax[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.05), ncol=4)
    plt.tight_layout()
    plt.show()

