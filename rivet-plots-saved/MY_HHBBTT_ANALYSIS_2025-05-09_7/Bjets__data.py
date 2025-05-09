
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [20000.0, 20000.0, 19658.06, 19658.06, 17877.97, 11576.86],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [
        [160.2251, 160.2251, 158.6405, 158.6405, 151.3134, 122.5293],
        [160.2251, 160.2251, 158.6405, 158.6405, 151.3134, 122.5293],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008069997751558394, 0.008069997751558394, 0.008463679041859897, 0.010583983912736268],
        [0.008011255, 0.008011255, 0.008069997751558394, 0.008069997751558394, 0.008463679041859897, 0.010583983912736268],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}