
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0],
}
xedges = {
    'MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz' : [1000.0, 1000.0, 1000.0, 932.0945, 929.0256, 929.0256, 929.0256],
}
xerrs = {
    'MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz' : [
        [32.38114, 32.38114, 32.38114, 31.2192, 31.16888, 31.16888, 31.16888],
        [32.38114, 32.38114, 32.38114, 31.2192, 31.16888, 31.16888, 31.16888],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_test_602745_TTT_test.yoda.gz' : [
        [0.03238114, 0.03238114, 0.03238114, 0.03349359962965128, 0.03355007655332641, 0.03355007655332641, 0.03355007655332641],
        [0.03238114, 0.03238114, 0.03238114, 0.03349359962965128, 0.03355007655332641, 0.03355007655332641, 0.03355007655332641],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}