
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz',
    'MyOutput_HHBBTT_602744_cgghh0p5_withmuons.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_withmuons.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602744_cgghh0p5_withmuons.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz' : [20000.0, 20000.0, 20000.0, 19887.0, 12126.56, 8420.86],
    'MyOutput_HHBBTT_602744_cgghh0p5_withmuons.yoda.gz' : [20000.0, 20000.0, 20000.0, 19937.77, 12515.96, 9562.849],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_withmuons.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 159.8101, 125.0715, 104.5105],
        [160.2251, 160.2251, 160.2251, 159.8101, 125.0715, 104.5105],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_withmuons.yoda.gz' : [
        [143.5433, 143.5433, 143.5433, 143.2885, 113.444, 98.91775],
        [143.5433, 143.5433, 143.5433, 143.2885, 113.444, 98.91775],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_withmuons.yoda.gz' : [1.0, 1.0, 1.0, 1.0025529240207172, 1.0321113324801097, 1.1356142959270192],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_withmuons.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.008035907879519284, 0.010313848280138803, 0.012410905774469589],
        [0.008011255, 0.008011255, 0.008011255, 0.008035907879519284, 0.010313848280138803, 0.012410905774469589],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_withmuons.yoda.gz' : [
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007205134007140343, 0.009355002572864852, 0.011746751519441006],
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007205134007140343, 0.009355002572864852, 0.011746751519441006],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}