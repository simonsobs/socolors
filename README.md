SOColors
========

Installing
----------

This is a python package, and can be installed using `pip install socolors`. We provide an agent skill that can be installed using various agentic tools (e.g. `gh skill install simonsobs/socolors`) called `socolors`.

About
-----

This tool contains style sheets, heavily inspired by
[scienceplots](https://github.com/garrettj403/SciencePlots),
for styling figures produced with matplotlib. It allows you to prepare figures
already designed for journal styles. Notably it:

a) Uses the main SO color as a line color (branding can be fun too!)

b) Use a colorblind-friendly default set of line colors from
   [Paul Tol's notes](https://sronpersonalpages.nl/~pault/). The default matplotlib
   line colors are not colorblind friendly.

c) Uses the correct fonts and plot sizes for various journals, providing
   consistency. It also allows one-line swapping between journal styles, reducing
   any duplicated effort in the case where we need to swap journals at the last
   minute.

d) It turns on 'constrained layout' by default, providing journal-ready figure
   margins.

Best Practices
--------------

a) Always save your figures in a _vector_ format like `.pdf` or `.svg` whenever
   possible, especially when you are going to be including them in a publication.

b) Make sure that your figures look good in your paper _without_ using tools like
   `trim` or scaling them with things like `\columnwidth`. PDFs have dimensions,
   and if they're correct everything will fit without needing to do this.

c) If you must save as a `.png` or `.jpg` (known as 'raster' formats), make sure
   to set `dpi=300` for high quality outputs.

d) If you need to modify the size of your figure, try to only do so vertically.
   The units of `figsize=()` are in inches; for the journals below we state
   their column width or 'full width' for figures than span both columns. Use
   that as your x-size, so `figsize=(fixed, variable)` to ensure that your figure
   always fits neatly into the page layout.

Here's a simple figure, using the basic maptlotlib settings (see example.py):

![default matplotlib style](examples/default.png)

We're going to style this image below using `socolors`. To use any of our styles,
you just need to:
```python3
import matplotlib.pyplot as plt
import socolors

plt.style.use("$STYLE_NAME")
```
where `$STYLE_NAME` is the style name we list below.

Simple and Interactive Styles
-----------------------------

### sobase

`sobase` is a basic style that provides sans-serif fonts and the SO color scheme.

![sobase matplotlib style](examples/sobase.png)

### notebook

`notebook` is a useful style when working in notebooks. It provides an expanded
plot area, similar to the default matplotlib style, but provides better margins,
fonts, and the SO color scheme.

![notebook matplotlib style](examples/notebook.png)

### talk

`talk` is a useful style for slides; it should roughly fit half of a 16:9 window.

![talk matplotlib style](examples/talk.png)


Frequency Styling
-----------------

We provide specific styling for each frequency band covered by the Simons Observatory,
and line-stypes corresponding to each of these. They can be accessed as dictionaries
(supporting attribute access) from `socolors.frequencies`:
```python
from socolors.frequencies import colors, linestyles, symbols

print(colors.f220, linestyles["f220"], symbols.f220)
>>> #33BBEE dashdot <matplotlib.markers.MarkerStyle object at 0x107ed6fc0> 

for frequency, color in colors.items():
   ...
```
This leads to the following set of markers and lines:
![Frequency markers and linestyles](examples/frequencies.png)

LAT Styling
-----------

Similarly to the frequency styling, we provide markers and line colors for each
optics tube in the lat in the `socolors.lat` module:
```python
from socolors.lat import colors, symbols

print(colors.o1, symbols.o1)
>>> #AE76A3 <matplotlib.markers.MarkerStyle object at 0x10867b440>
```
Producing the following:
![LAT markers and colors](examples/lat.png)


SAT Styling
-----------

In the same way as we have colors and markers for the separate LAT OTs, we have
the same for the SAT Optics Tubes. We also provide line styles.
```python
from socolors.sat import colors, symbols, linestyles

print(colors.satp1, symbols.satp1)
>>> #33BBEE s
```
Producing the following:
![SAT markers and colors](examples/sat.png)

Journal-Specific Styles
-----------------------

The styles in this section are designed to match, as closely as possible, the styles
of the journals that they represent. If you want to publish in a journal and it's
not available, please let us know and we can add it easily!

Next to each journal, we specify the approximate column width. If you need to change
the size/shape of your figure, keep this fixed as the x-width, otherwise it'll spill
out of the column.

### MNRAS

MNRAS uses 'Times' as its font, in 10pt. It has a column wdith of 3.3 in, and full wdith
of approximately 6.9 in. We provide `mnras` and `mnras-fullwidth` to handle this.

![mnras matplotlib style](examples/mnras.png)

### JCAP

JCAP uses 'Computer Modern', also known as 'the LaTeX font', in 11pt. This is usually
too large for figures, so we choose a 10pt font consistent with their caption sizing.
JCAP has a single column, so we provide a default `jcap` with width 4.0 in and a
`jcap-fullwdith` spanning the entire column with width 6.1 in.

![jcap matplotlib style](examples/jcap.png)

### ApJ

ApJ uses 'Times' as their font in 10pt. The only difference with respect to MNRAS here
is the widths, which are slightly wider at 3.5 in for `apj` and 7.3 in for `apj-fullwidth`

![apj matplotlib style](examples/apj.png)


Color Maps
----------

We also bundle some useful color maps with `socolors`. These are usable as standard
in matplotlib once `socolors` has been imported, e.g.:

```python
import matplotlib.pyplot as plt
import socolors

plt.imshow(..., cmap="petroff")
```

The bundled color maps are the following:
![Color map visualization](examples/maps.png)

Note that we strongly prefer the `petroff` color map (this was previously used for
CLASS) over `planck` because of its increased uniformity:
![Color map uniformity](examples/uniformity.png)
