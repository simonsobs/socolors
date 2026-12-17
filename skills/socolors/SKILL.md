---
name: socolors
description: Provides information on how to use the `socolors` library to render plots that are consistent within the collaboration
license: MIT
---

`socolors` is a library providing matplotlib stylesheets and colors for use within the Simons Observatory collaboration to simplify data sharing and interpretability.

`socolors` is available on PyPI and can be installed using all standard tools. The repository is available at `https://github.com/simonsobs/socolors`.

## General Plotting Guidelines

- Use 300 dpi when saving figures unless instructed explicitly
- Save figures using both .png and .pdf outputs alongside each other unless instructed explicitly
- Allow matplotlib defaults to be used; no need to re-set font information in various places, etc.
- For general plotting, use the `notebook` style.
- Just because we give styles for all three (marker, linestyle, color) it does not mean you need to, for example, add a line if you were not going to add one before. The instructions here are just to set styling for your existing plot plan.
- If a legend is on the right, use `markerfirst=False`.


## Using `socolors`

Use `socolors` for all plots when available. After `import matplotlib.pyplot as plt` and `import socolors`, use `plt.style.use("notebook")` for general plotting.

`socolors` provides functionality for shared frequency band and per-platform colors.

- Frequency band colors are given through `socolors.frequencies` which provides `colors`, `linestyles`, and `symbols`. These can disambiguate between frequency bands. Example: `plt.scatter(x, y,  color=colors.f220)` for f220. You can also use these like dictionaries `colors["f220"]`. Supported frequencies are `f030`, `f040`, `f090`, `f150`, `f220`, `f280`.
- For the LAT, we provide one color and one symbol per optics tube `socolors.lat import colors, symbols`, with e.g. `colors["o1"]`.
- For the SATs, we provide `from socolors.sat import colors, symbols, linestyles` with one per platform, e.g. `colors.satp1`.

## When `socolors` cannot be installed

Use Matplotlib directly. From a local checkout, load `plt.style.use("socolors/styles/notebook.mplstyle")`. Otherwise use a 6×4 inch figure, constrained layout, and the color cycle `#F26522 #0077BB #009988 #CC3311 #FF4488 #33BBEE #BBBBBB`.

Look up each band, SAT platform, or LAT tube by key. Values are `(color, marker, linestyle)` with no line style for LAT. Built-in markers `X`, `P`, and `1`–`4` approximate the custom shapes.

```python
styles = {
    "f030": ("#FF4488", "X", (5, (10, 3))), "f040": ("#CC3311", "P", (0, (3, 1, 1, 1, 1, 1))),
    "f090": ("#F26522", "o", "solid"),      "f150": ("#009988", "s", "dashed"),
    "f220": ("#33BBEE", "1", "dashdot"),    "f280": ("#0077BB", "2", "dotted"),
    "satp1": ("#33BBEE", "o", "solid"), "satp2": ("#009988", "d", "dotted"), "satp3": ("#EE3377", "^", "dashed"),
    "o6": ("#DC050C", "X"), "o5": ("#4EB265", ">"), "o4": ("#90C987", "<"),
    "o3": ("#CAE0AB", "p"), "o2": ("#F7F056", "^"), "o1": ("#AE76A3", "1"),
    "i1": ("#F7CB45", "v"), "i2": ("#882E72", "4"), "i3": ("#F4A736", "s"),
    "i4": ("#EE8026", "o"), "i5": ("#5289C7", "2"), "i6": ("#E65518", "d"),
    "c1": ("#7BAFDE", "3"),
}
```

## Publication-quality plots

If the figure is planned to be included in a publication, you can ask which journal and use the appropriate stylesheet (see readme.md).
