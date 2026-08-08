"""
Core module for setting up color maps and their reversed variants.
"""

try:
    from matplotlib import colormaps

    register_cmap = colormaps.register
except ImportError:
    # Backwards compatibility
    from matplotlib.cm import register_cmap

from matplotlib.colors import LinearSegmentedColormap
from typing import List, Tuple


def make_custom_cmap(name: str, colors: List) -> Tuple[LinearSegmentedColormap]:
    """
    Makes a custom color map from your set of colors, and returns
    it along with a 'reversed' version.

    Parameters
    ----------

    name: str
        Base name for your color map.

    colors: List[List[int]]
        List of colors (from bottom to top) as 8-bit integers. Max is
        255, so:

        .. code-block:: python

            colors = [
                [0, 0, 0],
                [255, 255, 255]
            ]

        would produce a color map from black to white.


    Returns
    -------

    cmap: LinearSegmentedColormap
        Base colour map, made from your colors.

    cmap_r: LinearSegmentedColormap
        Reversed version of your color map.
    """

    float_colors = [[x / 255 for x in color] for color in colors]

    cmap = LinearSegmentedColormap.from_list(f"{name}", float_colors)

    cmap_r = LinearSegmentedColormap.from_list(
        f"{name}_r", list(reversed(float_colors))
    )

    register_cmap(cmap=cmap)
    register_cmap(cmap=cmap_r)

    return cmap, cmap_r
