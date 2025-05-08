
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
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [20000.0, 20000.0, 19989.83, 19989.83, 19989.83, 5126.552],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF.yoda.gz' : [
        [160.2251, 160.2251, 160.1653, 160.1653, 160.1653, 82.14499],
        [160.2251, 160.2251, 160.1653, 160.1653, 160.1653, 82.14499],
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
        [0.008011255, 0.008011255, 0.008012339274521094, 0.008012339274521094, 0.008012339274521094, 0.016023438365591534],
        [0.008011255, 0.008011255, 0.008012339274521094, 0.008012339274521094, 0.008012339274521094, 0.016023438365591534],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}