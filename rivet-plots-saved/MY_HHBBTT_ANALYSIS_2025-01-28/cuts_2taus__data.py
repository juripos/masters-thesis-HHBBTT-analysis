
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0],
}
xedges = {
    'MyOutput_HHBBTT.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT.yoda.gz'][i]   - xedges['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT.yoda.gz' : [1.0, 0.9910814, 0.8852309, 0.8103659, 0.0],
}
xerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.007207286, 0.007175322, 0.006781745, 0.006485956, 0.0],
        [0.007207286, 0.007175322, 0.006781745, 0.006485956, 0.0],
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
        [0.007207286, 0.007239891698098662, 0.007660989917997665, 0.00800373757089236, 1.0],
        [0.007207286, 0.007239891698098662, 0.007660989917997665, 0.00800373757089236, 1.0],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}