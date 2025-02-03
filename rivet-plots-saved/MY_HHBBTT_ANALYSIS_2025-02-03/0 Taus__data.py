
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0],
}
xedges = {
    'MyOutput_HHBBTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT.yoda.gz'][i]   - xedges['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT.yoda.gz' : [10000.0, 158.276, 142.595, 0.0],
}
xerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [101.4804, 13.09119, 12.43984, 0.0],
        [101.4804, 13.09119, 12.43984, 0.0],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.01014804, 0.08271115014278854, 0.08723896349801886, 1.0],
        [0.01014804, 0.08271115014278854, 0.08723896349801886, 1.0],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}