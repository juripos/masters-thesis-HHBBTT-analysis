from scipy.stats import pearsonr
import numpy as np
import os

# Tried to get the correlation out of the 2D Histogram data. Successfully :)
dataf = dict()
exec(open(os.path.split(__file__)[0] + '/rivet_plots/MY_HHBBTT_ANALYSIS/corr_mHH_NJet__data.py').read(), dataf)

X = np.unique(dataf['xpoints'])
Y = np.unique(dataf['ypoints'])
Z = np.array(dataf['zpoints']).reshape((len(Y), len(X)))
Z[-2][-11] = 0.
Z = (Z*1e5).round()

x_list = []
y_list = []

print("length  check:")
print(len(Y) == len(Z))
print(len(X) == len(Z[0]))

for y,z_line in zip(Y,Z):
    for x,z in zip(X,z_line):
        for i in range(int(z)):
            x_list.append(x)
            y_list.append(y)

print(pearsonr(x_list,y_list))

print(os.path.split(__file__)[1].split(".")[0])