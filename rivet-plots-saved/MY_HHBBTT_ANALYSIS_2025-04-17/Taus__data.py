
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
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 19659.02, 12952.15, 12792.16],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 19689.44, 11237.65, 11112.38],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 19723.32, 11390.55, 11242.61],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 19680.44, 12445.64, 12277.64],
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
        [160.2251, 160.2251, 160.2251, 158.821, 129.0053, 128.1567],
        [160.2251, 160.2251, 160.2251, 158.821, 129.0053, 128.1567],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [
        [143.5433, 143.5433, 143.5433, 142.407, 107.3708, 106.7799],
        [143.5433, 143.5433, 143.5433, 142.407, 107.3708, 106.7799],
    ],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [
        [143.6404, 143.6404, 143.6404, 142.6251, 108.4305, 107.7371],
        [143.6404, 143.6404, 143.6404, 142.6251, 108.4305, 107.7371],
    ],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [
        [146.9116, 146.9116, 146.9116, 145.6827, 115.8758, 115.0935],
        [146.9116, 146.9116, 146.9116, 145.6827, 115.8758, 115.0935],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0015473813038493, 0.8676281543990766, 0.8686867581393604],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0032707632425217, 0.8794331443042275, 0.8788672124176058],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0010895761843672, 0.9608937512304907, 0.9597784893247113],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.009960145612890525, 0.010018378444297132],
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.009960145612890525, 0.010018378444297132],
    ],
    'MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz' : [
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007243850405564469, 0.008289805167481847, 0.00834729240409751],
        [0.007177164999999999, 0.007177164999999999, 0.007177164999999999, 0.007243850405564469, 0.008289805167481847, 0.00834729240409751],
    ],
    'MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz' : [
        [0.00718202, 0.00718202, 0.00718202, 0.007254944549626584, 0.008371621699872222, 0.008422119485684982],
        [0.00718202, 0.00718202, 0.00718202, 0.007254944549626584, 0.008371621699872222, 0.008422119485684982],
    ],
    'MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz' : [
        [0.00734558, 0.00734558, 0.00734558, 0.007410476208885286, 0.008946452905502176, 0.00899719046666083],
        [0.00734558, 0.00734558, 0.00734558, 0.007410476208885286, 0.008946452905502176, 0.00899719046666083],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}