
import numpy as np
from numpy import nan

add_legend_handle = [
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz',
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz',
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz',
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz'
]

xpoints = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
}
xedges = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5],
}
ref_xerrs = [
  [abs(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz'][i]   - xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz']))],
  [abs(xedges['MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz'][i+1] - xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz'][i]) for i in range(len(xpoints['MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz']))]
]

yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [20000.0, 20000.0, 20000.0, 20000.0, 19904.53, 19386.33],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [20000.0, 20000.0, 20000.0, 20000.0, 19640.26, 19066.2],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [20000.0, 20000.0, 20000.0, 20000.0, 19699.26, 19127.5],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [20000.0, 20000.0, 20000.0, 20000.0, 19848.89, 19337.61],
}
xerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
        [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
    ],
}
yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [
        [160.2251, 160.2251, 160.2251, 160.2251, 159.7931, 157.7316],
        [160.2251, 160.2251, 160.2251, 160.2251, 159.7931, 157.7316],
    ],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [
        [152.2755, 152.2755, 152.2755, 152.2755, 150.8393, 148.6211],
        [152.2755, 152.2755, 152.2755, 152.2755, 150.8393, 148.6211],
    ],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [
        [145.1807, 145.1807, 145.1807, 145.1807, 144.0904, 141.9899],
        [145.1807, 145.1807, 145.1807, 145.1807, 144.0904, 141.9899],
    ],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [
        [146.7393, 146.7393, 146.7393, 146.7393, 146.1761, 144.2657],
        [146.7393, 146.7393, 146.7393, 146.7393, 146.1761, 144.2657],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 0.9867231228268137, 0.9834868177731422],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 0.9896872721938171, 0.9866488396720782],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 0.9972046564274565, 0.997486888957322],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.008011255, 0.008027976546042535, 0.008136227950313442],
        [0.008011255, 0.008011255, 0.008011255, 0.008011255, 0.008027976546042535, 0.008136227950313442],
    ],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [
        [0.007613775, 0.007613775, 0.007613775, 0.007613775, 0.007578139247698891, 0.0076662834069161105],
        [0.007613775, 0.007613775, 0.007613775, 0.007613775, 0.007578139247698891, 0.0076662834069161105],
    ],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [
        [0.0072590350000000005, 0.0072590350000000005, 0.0072590350000000005, 0.0072590350000000005, 0.007239075727987548, 0.007324227948250133],
        [0.0072590350000000005, 0.0072590350000000005, 0.0072590350000000005, 0.0072590350000000005, 0.007239075727987548, 0.007324227948250133],
    ],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [
        [0.007336964999999999, 0.007336964999999999, 0.007336964999999999, 0.007336964999999999, 0.007343860920102107, 0.007441619945600843],
        [0.007336964999999999, 0.007336964999999999, 0.007336964999999999, 0.007336964999999999, 0.007343860920102107, 0.007441619945600843],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}