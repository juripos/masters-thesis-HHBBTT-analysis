#! /usr/bin/env python3

import matplotlib.pyplot as plt
from atlasify import atlasify

# Points from the table
points = [
    (0.0, 0.0),
    (0.5, 0.0),
    (1.0, 0.0),
    (-0.5, 0.0),
    (0.0, 0.5),
    (0.0, 1.0),
    (0.0, -0.5),
    (0.5, 0.5),
    (0.5, -0.5)
]

# Separate into x and y arrays
x_vals, y_vals = zip(*points)

hoehe = 10
plt.figure(figsize=(hoehe/2.54,hoehe/2.54))
plt.scatter(x_vals, y_vals, marker='x', color='black', label="MC Samples")
plt.xlabel(r"$c_{ggHH}$")
plt.ylabel(r"$c_{ttHH}$")

plt.yticks([-0.5, -0.25, 0., 0.25, 0.5 , 0.75, 1.])

# dashed lines representing the representation planes
plt.axhline(0, color='orange', linestyle='--', linewidth=1, label="Representation axes")
plt.axvline(0, color='orange', linestyle='--', linewidth=1)
plt.axvline(0.5, ymax=0.8, color='orange', linestyle='--', linewidth=1)

atlasify(False, enlarge=1)
plt.legend(facecolor='white', framealpha=1.0, edgecolor='white')

plt.savefig("./rivet_plots_latex/event_gen_configurations.pdf", bbox_inches="tight", pad_inches=0.05)