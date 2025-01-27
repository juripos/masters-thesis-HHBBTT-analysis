
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT.yoda.gz' : [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0],
}
xedges = {
    'MyOutput_HHBBTT.yoda.gz' : [-0.5, 0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5, 8.5, 9.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT.yoda.gz'][i]   - xedges['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT.yoda.gz' : [0.0, 0.0, 0.0676955, 1.286215, 8.437761, 16.41132, 19.76225, 18.18591, 12.91534, 8.42809],
}
xerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [0.0, 0.0, 0.01809238, 0.07974735, 0.2036039, 0.2844264, 0.3126597, 0.2992089, 0.2522296, 0.2040628],
        [0.0, 0.0, 0.01809238, 0.07974735, 0.2036039, 0.2844264, 0.3126597, 0.2992089, 0.2522296, 0.2040628],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT.yoda.gz' : [
        [1.0, 1.0, 0.2672611916597115, 0.0620015704994888, 0.024130086168593776, 0.017331110477402184, 0.015821057824893417, 0.016452786800330587, 0.019529458767636003, 0.024212223647350706],
        [1.0, 1.0, 0.2672611916597115, 0.0620015704994888, 0.024130086168593776, 0.017331110477402184, 0.015821057824893417, 0.016452786800330587, 0.019529458767636003, 0.024212223647350706],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}