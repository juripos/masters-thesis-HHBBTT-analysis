
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz' : [1000.0, 1000.0, 993.3529, 993.3529, 904.7141, 488.8436],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz' : [
        [35.1965, 35.1965, 35.09173, 35.09173, 33.51717, 24.45563],
        [35.1965, 35.1965, 35.09173, 35.09173, 33.51717, 24.45563],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTF_test.yoda.gz' : [
        [0.0351965, 0.0351965, 0.03532654910455287, 0.03532654910455287, 0.03704725061762605, 0.05002751391242516],
        [0.0351965, 0.0351965, 0.03532654910455287, 0.03532654910455287, 0.03704725061762605, 0.05002751391242516],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}