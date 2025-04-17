
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_TRUEHH_600459.yoda.gz',
    'MyOutput_TRUEHH_602744.yoda.gz'
]

xpoints = {
    'MyOutput_TRUEHH_600459.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_TRUEHH_602744.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_TRUEHH_600459.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_TRUEHH_602744.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_TRUEHH_600459.yoda.gz'][i]   - xedges['MyOutput_TRUEHH_600459.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_TRUEHH_600459.yoda.gz']))],
  [abs(xedges['MyOutput_TRUEHH_600459.yoda.gz'][i+1] - xpoints['MyOutput_TRUEHH_600459.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_TRUEHH_600459.yoda.gz']))]
]

yvals = {
    'MyOutput_TRUEHH_600459.yoda.gz' : [20000.0, 20000.0, 20000.0, 19946.89, 12952.15, 12792.16],
    'MyOutput_TRUEHH_602744.yoda.gz' : [20000.0, 20000.0, 20000.0, 19975.15, 11237.65, 11112.38],
}
xerrs = {
    'MyOutput_TRUEHH_600459.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_TRUEHH_602744.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_TRUEHH_600459.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 160.0217, 129.0053, 128.1567],
        [160.2251, 160.2251, 160.2251, 160.0217, 129.0053, 128.1567],
    ],
    'MyOutput_TRUEHH_602744.yoda.gz' : [
        [143.5433, 143.5433, 143.5433, 143.4202, 107.3708, 106.7799],
        [143.5433, 143.5433, 143.5433, 143.4202, 107.3708, 106.7799],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_TRUEHH_600459.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_TRUEHH_602744.yoda.gz' : [1.0, 1.0, 1.0, 1.0014167622120542, 0.8676281543990766, 0.8686867581393604],
}
ratio0_yerrs = {
    'MyOutput_TRUEHH_600459.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.008022388452535709, 0.009960145612890525, 0.010018378444297132],
        [0.008011255, 0.008011255, 0.008011255, 0.008022388452535709, 0.009960145612890525, 0.010018378444297132],
    ],
    'MyOutput_TRUEHH_602744.yoda.gz' : [
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007190103319364573, 0.008289805167481847, 0.00834729240409751],
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007190103319364573, 0.008289805167481847, 0.00834729240409751],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}