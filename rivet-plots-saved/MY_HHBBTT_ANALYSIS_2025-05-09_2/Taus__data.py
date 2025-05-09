
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz' : [20000.0, 20000.0, 20000.0, 20000.0, 18090.54, 1512.005],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 160.2251, 152.379, 43.93692],
        [160.2251, 160.2251, 160.2251, 160.2251, 152.379, 43.93692],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FFF.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.008011255, 0.008423131647811508, 0.029058713430180454],
        [0.008011255, 0.008011255, 0.008011255, 0.008011255, 0.008423131647811508, 0.029058713430180454],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}