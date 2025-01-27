
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT.yoda.gz' : [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT.yoda.gz' : [-0.5, 0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT.yoda.gz'][i]   - xedges['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT.yoda.gz' : [0.0, 0.04351854, 83.99078, 10.37675, 0.4690331, 0.0, 0.0],
}
xerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.0, 0.01450618, 0.6434526, 0.2259738, 0.04811155, 0.0, 0.0],
        [0.0, 0.01450618, 0.6434526, 0.2259738, 0.04811155, 0.0, 0.0],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [1.0, 0.3333333333333333, 0.007660990884951896, 0.021776934011130653, 0.10257602288623129, 1.0, 1.0],
        [1.0, 0.3333333333333333, 0.007660990884951896, 0.021776934011130653, 0.10257602288623129, 1.0, 1.0],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}