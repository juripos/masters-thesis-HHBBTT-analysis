
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz',
    'MyOutput_HHBBTT_602744_cgghh0p5_InclAll_Conesize0p6.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_InclAll_Conesize0p6.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602744_cgghh0p5_InclAll_Conesize0p6.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz' : [20000.0, 20000.0, 20000.0, 19659.02, 12952.15, 12952.15],
    'MyOutput_HHBBTT_602744_cgghh0p5_InclAll_Conesize0p6.yoda.gz' : [20000.0, 20000.0, 20000.0, 19689.44, 11237.65, 11237.65],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_InclAll_Conesize0p6.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 158.821, 129.0053, 129.0053],
        [160.2251, 160.2251, 160.2251, 158.821, 129.0053, 129.0053],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_InclAll_Conesize0p6.yoda.gz' : [
        [143.5433, 143.5433, 143.5433, 142.407, 107.3708, 107.3708],
        [143.5433, 143.5433, 143.5433, 142.407, 107.3708, 107.3708],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_InclAll_Conesize0p6.yoda.gz' : [1.0, 1.0, 1.0, 1.0015473813038493, 0.8676281543990766, 0.8676281543990766],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_InclAll_Conesize0p6.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.009960145612890525, 0.009960145612890525],
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.009960145612890525, 0.009960145612890525],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_InclAll_Conesize0p6.yoda.gz' : [
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007243850405564469, 0.008289805167481847, 0.008289805167481847],
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007243850405564469, 0.008289805167481847, 0.008289805167481847],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}