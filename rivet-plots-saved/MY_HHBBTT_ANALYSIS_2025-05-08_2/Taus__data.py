
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz',
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz',
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz',
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 20000.0, 19879.67, 19879.67],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 20000.0, 18672.74, 18672.74],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 20000.0, 18815.49, 18815.49],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 20000.0, 19377.16, 19377.16],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 160.2251, 159.7051, 159.7051],
        [160.2251, 160.2251, 160.2251, 160.2251, 159.7051, 159.7051],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [
        [143.5433, 143.5433, 143.5433, 143.5433, 138.3952, 138.3952],
        [143.5433, 143.5433, 143.5433, 143.5433, 138.3952, 138.3952],
    ],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [
        [143.6404, 143.6404, 143.6404, 143.6404, 139.2999, 139.2999],
        [143.6404, 143.6404, 143.6404, 143.6404, 139.2999, 139.2999],
    ],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [
        [146.9116, 146.9116, 146.9116, 146.9116, 144.6549, 144.6549],
        [146.9116, 146.9116, 146.9116, 146.9116, 144.6549, 144.6549],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 0.9392882276214848, 0.9392882276214848],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 0.946468930319266, 0.946468930319266],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 0.9747224174244342, 0.9747224174244342],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.008011255, 0.00803358908875248, 0.00803358908875248],
        [0.008011255, 0.008011255, 0.008011255, 0.008011255, 0.00803358908875248, 0.00803358908875248],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.006961644735551446, 0.006961644735551446],
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.006961644735551446, 0.006961644735551446],
    ],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [
        [0.00718202, 0.00718202, 0.00718202, 0.00718202, 0.0070071535392690135, 0.0070071535392690135],
        [0.00718202, 0.00718202, 0.00718202, 0.00718202, 0.0070071535392690135, 0.0070071535392690135],
    ],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [
        [0.00734558, 0.00734558, 0.00734558, 0.00734558, 0.007276524207896812, 0.007276524207896812],
        [0.00734558, 0.00734558, 0.00734558, 0.00734558, 0.007276524207896812, 0.007276524207896812],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}