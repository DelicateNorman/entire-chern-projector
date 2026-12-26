"""Occupation of the second orbital in the narrow switching region."""

import json
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from direct import profile

a, b, c, d = "#16304a", "#00685e", "#bd4c28", "#dfebef"
fig, ax = plt.subplots(1, 2, figsize=(10.2, 3.55), dpi=180)
for p in ax:
    p.spines[:].set_visible(False)
    p.tick_params(length=0, labelcolor=a, labelsize=9, pad=6)
    p.set_axisbelow(True)
    p.set_xlabel("Scaled momentum  128x", color=a, fontsize=10, labelpad=5)
    p.set_xlim(-2, 2)
t = np.linspace(-2, 2, 481)
y = np.linspace(0, 1, 181)
v = profile(t)
z = (np.sin(np.pi * y) ** 2)[:, None] * v
cmap = LinearSegmentedColormap.from_list(
    "occ", ["#10243b", "#185573", "#008375", "#5bc997", "#fcec9f"]
)
im = ax[0].pcolormesh(
    t, y, z, cmap=cmap, rasterized=True, shading="auto", vmin=0, vmax=1
)
ax[0].contour(t, y, z, levels=[0.25, 0.5, 0.75], colors="white", linewidths=0.6)
ax[0].axhline(0.5, color="white", lw=0.6, ls="--")
bar = fig.colorbar(im, ax=ax[0], pad=0.025)
bar.outline.set_visible(False)
bar.ax.tick_params(length=0, labelsize=8)
ax[0].set_ylabel("Momentum  y", color=a, labelpad=5)
ax[1].grid(axis="y", color=d)
with open("occupations.json") as f:
    dots = np.array(json.load(f)) / 1.0e10
ax[1].plot(t, v, lw=2.2, color=b)
ax[1].scatter(
    np.arange(17) / 8,
    dots,
    s=24,
    facecolors="white",
    edgecolors=c,
    lw=1.4,
    label="Certified values",
    zorder=3,
)
ax[1].legend(frameon=False, fontsize=9, loc="upper left", bbox_to_anchor=(-0.035, 0.94))
ax[0].set_title(
    "A    Orbital occupation",
    loc="left",
    fontweight="bold",
    color=a,
    fontsize=12,
    pad=10,
)
ax[1].set_title(
    "B    Section at y = 1/2",
    loc="left",
    fontweight="bold",
    color=a,
    fontsize=12,
    pad=10,
)
fig.tight_layout(pad=1.3, w_pad=2.6)
fig.savefig("orbital.png")
