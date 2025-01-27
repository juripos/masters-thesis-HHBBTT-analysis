
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT.yoda.gz' : [0.0, 1.0, 2.0, 3.0, 4.0],
}
xedges = {
    'MyOutput_HHBBTT.yoda.gz' : [-0.5, 0.5, 1.5, 2.5, 3.5, 4.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT.yoda.gz'][i]   - xedges['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT.yoda.gz' : [0.3481483, 11.8999, 77.86434, 3.307409, 1.397429],
}
xerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.04215398, 0.241818, 0.6196288, 0.127383, 0.08305061],
        [0.04215398, 0.241818, 0.6196288, 0.127383, 0.08305061],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.12108052803934415, 0.02032101110093362, 0.007957799423972515, 0.03851443834131189, 0.05943100508147462],
        [0.12108052803934415, 0.02032101110093362, 0.007957799423972515, 0.03851443834131189, 0.05943100508147462],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}