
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
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [20000.0, 20000.0, 20000.0, 19659.02, 11299.18, 882.3174],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [20000.0, 20000.0, 20000.0, 19689.44, 11987.57, 923.3218],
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
        [160.2251, 160.2251, 160.2251, 158.821, 120.9497, 33.92624],
        [160.2251, 160.2251, 160.2251, 158.821, 120.9497, 33.92624],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [
        [143.5433, 143.5433, 143.5433, 142.407, 111.0164, 30.74182],
        [143.5433, 143.5433, 143.5433, 142.407, 111.0164, 30.74182],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [1.0, 1.0, 1.0, 1.0015473813038493, 1.0609238900521984, 1.046473525286932],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_noinvisibles.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.010704290045826334, 0.038451287484526545],
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.010704290045826334, 0.038451287484526545],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_noinvisibles.yoda.gz' : [
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007243850405564469, 0.00982517315415809, 0.03484213277444149],
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007243850405564469, 0.00982517315415809, 0.03484213277444149],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}