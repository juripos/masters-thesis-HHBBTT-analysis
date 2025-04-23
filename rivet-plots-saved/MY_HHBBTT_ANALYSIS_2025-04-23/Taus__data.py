
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz',
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT.yoda.gz',
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT.yoda.gz',
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 19659.02, 12952.15, 12792.16],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 19691.29, 12615.25, 12457.18],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 19704.5, 12707.98, 12534.25],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT.yoda.gz' : [20000.0, 20000.0, 20000.0, 19693.35, 13102.16, 12909.66],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 158.821, 129.0053, 128.1567],
        [160.2251, 160.2251, 160.2251, 158.821, 129.0053, 128.1567],
    ],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT.yoda.gz' : [
        [152.2755, 152.2755, 152.2755, 151.143, 121.0224, 120.2604],
        [152.2755, 152.2755, 152.2755, 151.143, 121.0224, 120.2604],
    ],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT.yoda.gz' : [
        [145.1807, 145.1807, 145.1807, 144.117, 115.6791, 114.8571],
        [145.1807, 145.1807, 145.1807, 144.117, 115.6791, 114.8571],
    ],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT.yoda.gz' : [
        [146.7393, 146.7393, 146.7393, 145.601, 118.4692, 117.6162],
        [146.7393, 146.7393, 146.7393, 145.601, 118.4692, 117.6162],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0016414856895206, 0.9739888744339743, 0.9738136483596203],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0023134418704494, 0.981148303563501, 0.9798384322897775],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0017462721946464, 1.0115818609265643, 1.0091853135045215],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.009960145612890525, 0.010018378444297132],
        [0.008011255, 0.008011255, 0.008011255, 0.00807878520902873, 0.009960145612890525, 0.010018378444297132],
    ],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT.yoda.gz' : [
        [0.007613775, 0.007613775, 0.007613775, 0.0076882265748750445, 0.009343807784807928, 0.009401101924929019],
        [0.007613775, 0.007613775, 0.007613775, 0.0076882265748750445, 0.009343807784807928, 0.009401101924929019],
    ],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT.yoda.gz' : [
        [0.0072590350000000005, 0.0072590350000000005, 0.0072590350000000005, 0.0073308333782660575, 0.008931266237651664, 0.008978710397618541],
        [0.0072590350000000005, 0.0072590350000000005, 0.0072590350000000005, 0.0073308333782660575, 0.008931266237651664, 0.008978710397618541],
    ],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT.yoda.gz' : [
        [0.007336964999999999, 0.007336964999999999, 0.007336964999999999, 0.007406320355745098, 0.009146682211061484, 0.009194397193280884],
        [0.007336964999999999, 0.007336964999999999, 0.007336964999999999, 0.007406320355745098, 0.009146682211061484, 0.009194397193280884],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}