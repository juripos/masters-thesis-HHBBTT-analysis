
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
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [20000.0, 20000.0, 20000.0, 19887.0, 12137.14, 12128.1],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [20000.0, 20000.0, 20000.0, 19898.04, 12645.73, 12636.06],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [20000.0, 20000.0, 20000.0, 19905.79, 12380.97, 12373.14],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [20000.0, 20000.0, 20000.0, 19904.78, 12354.2, 12343.85],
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
        [160.2251, 160.2251, 160.2251, 159.8101, 125.171, 125.1302],
        [160.2251, 160.2251, 160.2251, 159.8101, 125.171, 125.1302],
    ],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [
        [152.2755, 152.2755, 152.2755, 151.9052, 121.3769, 121.334],
        [152.2755, 152.2755, 152.2755, 151.9052, 121.3769, 121.334],
    ],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [
        [145.1807, 145.1807, 145.1807, 144.8481, 114.261, 114.221],
        [145.1807, 145.1807, 145.1807, 144.8481, 114.261, 114.221],
    ],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [
        [146.7393, 146.7393, 146.7393, 146.3958, 115.1967, 115.1502],
        [146.7393, 146.7393, 146.7393, 146.3958, 115.1967, 115.1502],
    ],
}
variation_yvals = {
}


# lists for ratio plot
ratio0_yvals = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0005551365213456, 1.0419036115592306, 1.041882900042051],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0009448383366017, 1.020089576292273, 1.0202043188957874],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [1.0, 1.0, 1.0, 1.0008940513903555, 1.0178839495960335, 1.0177892662494537],
}
ratio0_yerrs = {
    'MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz' : [
        [0.008011255, 0.008011255, 0.008011255, 0.008035907879519284, 0.010313055629250384, 0.010317378649582374],
        [0.008011255, 0.008011255, 0.008011255, 0.008035907879519284, 0.010313055629250384, 0.010317378649582374],
    ],
    'MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz' : [
        [0.007613775, 0.007613775, 0.007613775, 0.007638417056368483, 0.010000453154532287, 0.010004370016737988],
        [0.007613775, 0.007613775, 0.007613775, 0.007638417056368483, 0.010000453154532287, 0.010004370016737988],
    ],
    'MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz' : [
        [0.0072590350000000005, 0.0072590350000000005, 0.0072590350000000005, 0.007283557097601447, 0.009414161820659562, 0.009417880789241514],
        [0.0072590350000000005, 0.0072590350000000005, 0.0072590350000000005, 0.007283557097601447, 0.009414161820659562, 0.009417880789241514],
    ],
    'MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz' : [
        [0.007336964999999999, 0.007336964999999999, 0.007336964999999999, 0.007361381807210741, 0.009491255765361528, 0.009494496252504514],
        [0.007336964999999999, 0.007336964999999999, 0.007336964999999999, 0.007361381807210741, 0.009491255765361528, 0.009494496252504514],
    ],
}
ratio0_variation_vals = {
}
ratio_band_edges = {
}