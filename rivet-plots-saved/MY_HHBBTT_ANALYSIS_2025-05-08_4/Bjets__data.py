
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz' : [20000.0, 20000.0, 19907.92, 19907.92, 19907.92, 7975.207],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz' : [
        [160.2251, 160.2251, 159.7971, 159.7971, 159.7971, 102.1187],
        [160.2251, 160.2251, 159.7971, 159.7971, 159.7971, 102.1187],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_FTF.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008026810435243864, 0.008026810435243864, 0.008026810435243864, 0.012804520309002638],
        [0.008011255, 0.008011255, 0.008026810435243864, 0.008026810435243864, 0.008026810435243864, 0.012804520309002638],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}