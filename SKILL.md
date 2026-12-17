---
name: so-colors
description: Provides information on how to use the `socolors` library to render plots that are consistent within the collaboration
---

`socolors` is a library providing matplotlib stylesheets and colors for use within the Simons Observatory collaboration to simplify data sharing and interpretability.

## General Plotting Guidelines

- Use 300 dpi when saving figures unless instructed explicitly
- Save figures using both .png and .pdf outputs alongside each other unless instructed explicitly
- Allow matplotlib defaults to be used; no need to re-set font information in various places, etc.
- For general plotting, use the `notebook` style.


## Using `socolors`

`socolors` should be used for all plots when this skill is enabled. You can use the various stylesheets in the library for various rendering schemes. The best default stylesheet is called `notebook` and can be used with `plt.style.use("notebook")` after `from matplolib import pyplot as plt` and `import socolors`.

`socolors` provides functionality for shared frequency band and per-platform colors.

- Frequency band colors are given through `socolors.frequencies` which provides `colors`, `linestyles`, and `symbols`. These can disambiguate between frequency bands. Example: `plt.scatter(x, y,  color=colors.f220)` for f220. You can also use these like dictionaries `colors["f220"]`. Supported frequencies are `f030`, `f040`, `f090`, `f150`, `f220`, `f280`.
- For the LAT, we provide one color and one symbol per optics tube `socolors.lat import colors, symbols`, with e.g. `colors["o1"]`.
- For the SATs, we provide `from socolors.sat import colors, symbols, linestyles` with one per platform, e.g. `colors.satp1`.

## Publication-quality plots

If the figure is planned to be included in a publication, you can ask which journal and use the appropriate stylesheet (see readme.md).
