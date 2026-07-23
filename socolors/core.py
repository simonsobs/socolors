"""
Includes a FrozenDictWithAttrs type that is used to create immutable
dictionaries with attribute access.
"""

import numpy as np
from matplotlib.markers import Affine2D, MarkerStyle, Path


class FrozenDictWithAttrs(dict):
    def __init__(self, mapping):
        super().__init__(dict(mapping))

    def __getattr__(self, name):
        if name in self:
            return self[name]
        raise AttributeError(
            f"'{type(self).__name__}' object has no attribute '{name}'"
        )

    def __setattr__(self, name, value):
        raise AttributeError(
            f"'{type(self).__name__}' object does not support attribute assignment"
        )

    def __repr__(self):
        return f"{type(self).__name__}({self!r})"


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

    return MarkerStyle(
        Path(
            [
                [-h, -1.0],  # bottom-left
                [h, -1.0],  # bottom-right
                [h, join_y],  # vertical/right join
                [0.8 + p, 0.5 - q],  # right spoke, lower cap corner
                [0.8 - p, 0.5 + q],  # right spoke, upper cap corner
                [0.0, top_y],  # top center join
                [-0.8 + p, 0.5 + q],  # left spoke, upper cap corner
                [-0.8 - p, 0.5 - q],  # left spoke, lower cap corner
                [-h, join_y],  # vertical/left join
                [-h, -1.0],  # close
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
        ),
        transform=Affine2D().rotate_deg(rotation),
    )


def make_x_thicker(thickness=0.4, rotation=0.0):
    half = thickness / 2
    extent = np.sqrt(2)  # diagonal-coordinate distance to the ±1 endpoints

    # Build the union of the two diagonal bars in rotated (u, v) coordinates.
    uv = np.array(
        [
            [-half, -extent],
            [half, -extent],
            [half, -half],
            [extent, -half],
            [extent, half],
            [half, half],
            [half, extent],
            [-half, extent],
            [-half, half],
            [-extent, half],
            [-extent, -half],
            [-half, -half],
        ]
    )

    # Rotate back to normal x/y coordinates.
    vertices = np.column_stack(
        (
            (uv[:, 0] - uv[:, 1]) / np.sqrt(2),
            (uv[:, 0] + uv[:, 1]) / np.sqrt(2),
        )
    )
    vertices = np.vstack([vertices, vertices[0]])

    return MarkerStyle(
        Path(
            vertices,
            [Path.MOVETO] + [Path.LINETO] * (len(uv) - 1) + [Path.CLOSEPOLY],
        ),
        transform=Affine2D().scale(0.8).rotate_deg(rotation),
    )
