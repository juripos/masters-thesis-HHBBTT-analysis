
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz',
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [20000.0, 20000.0, 20000.0, 19829.37, 11299.18, 5028.696],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [20000.0, 20000.0, 20000.0, 19906.45, 11987.57, 6159.539],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 159.5743, 120.9497, 81.12709],
        [160.2251, 160.2251, 160.2251, 159.5743, 120.9497, 81.12709],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [
        [143.5433, 143.5433, 143.5433, 143.1781, 111.0164, 79.34985],
        [143.5433, 143.5433, 143.5433, 143.1781, 111.0164, 79.34985],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [1.0, 1.0, 1.0, 1.0038871633339839, 1.0609238900521984, 1.2248779802954881],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.00804737114694012, 0.010704290045826334, 0.016132828470840153],
        [0.008011255, 0.008011255, 0.008011255, 0.00804737114694012, 0.010704290045826334, 0.016132828470840153],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007220506753366346, 0.00982517315415809, 0.015779408816917945],
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007220506753366346, 0.00982517315415809, 0.015779408816917945],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}