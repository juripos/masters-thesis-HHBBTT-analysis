import numpy as np
from rivet_plots.MY_HHBBTT_ANALYSIS.m_HH__data import ratio0_yvals

nan_counter = 0
for key in list(ratio0_yvals.keys())[1:]:
    fileNr = key.removeprefix("MyOutput_HHBBTT_")[:6]
    with open("reweighting_inputs/" + fileNr + ".txt", "w") as o:
        for value in ratio0_yvals[key]:
            if value is np.nan:
                # value = 1.
                nan_counter += 1
            o.write( str(value)+"\n" )
            
print("WARNING: There where a total of {0} nans".format(nan_counter))