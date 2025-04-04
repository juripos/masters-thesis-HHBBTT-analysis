
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz',
    'MyOutput_HHBBTT_602744_cgghh0p5_dresstest.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_dresstest.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602744_cgghh0p5_dresstest.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz' : [20000.0, 20000.0, 20000.0, 19659.02, 11919.36, 11919.36],
    'MyOutput_HHBBTT_602744_cgghh0p5_dresstest.yoda.gz' : [20000.0, 20000.0, 20000.0, 19689.44, 12365.85, 12365.85],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_dresstest.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 158.821, 124.0376, 124.0376],
        [160.2251, 160.2251, 160.2251, 158.821, 124.0376, 124.0376],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_dresstest.yoda.gz' : [
        [143.5433, 143.5433, 143.5433, 142.407, 112.7602, 112.7602],
        [143.5433, 143.5433, 143.5433, 142.407, 112.7602, 112.7602],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_dresstest.yoda.gz' : [1.0, 1.0, 1.0, 1.0015473813038493, 1.0374592259987112, 1.0374592259987112],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_dresstest.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.010406397658934707, 0.010406397658934707],
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.010406397658934707, 0.010406397658934707],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_dresstest.yoda.gz' : [
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007243850405564469, 0.009460256255369415, 0.009460256255369415],
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007243850405564469, 0.009460256255369415, 0.009460256255369415],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}