
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz',
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz' : [20000.0, 20000.0, 20000.0, 19904.53, 19879.67, 19879.67, 19879.67],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [20000.0, 20000.0, 19998.99, 18704.2, 18672.74, 18672.74, 18672.74],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 159.7931, 159.7051, 159.7051, 159.7051],
        [160.2251, 160.2251, 160.2251, 159.7931, 159.7051, 159.7051, 159.7051],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [
        [143.5433, 143.5433, 143.5398, 138.6715, 138.3952, 138.3952, 138.3952],
        [143.5433, 143.5433, 143.5398, 138.6715, 138.3952, 138.3952, 138.3952],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [1.0, 1.0, 0.9999495, 0.9396956371238107, 0.9392882276214848, 0.9392882276214848, 0.9392882276214848],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_602744.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.008027976546042535, 0.00803358908875248, 0.00803358908875248, 0.00803358908875248],
        [0.008011255, 0.008011255, 0.008011255, 0.008027976546042535, 0.00803358908875248, 0.00803358908875248, 0.00803358908875248],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [
        [0.007177164999999999, 0.007177164999999999, 0.00717699, 0.006966831168583233, 0.006961644735551446, 0.006961644735551446, 0.006961644735551446],
        [0.007177164999999999, 0.007177164999999999, 0.00717699, 0.006966831168583233, 0.006961644735551446, 0.006961644735551446, 0.006961644735551446],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}