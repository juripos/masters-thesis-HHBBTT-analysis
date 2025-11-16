import numpy as np
from rivet_plots.MY_HHBBTT_ANALYSIS.e_cos_theta_star__data import ratio0_yvals

# Count nan values, that originate from bins with SM yield =0 while EFT yield !=0
nan_counter = 0

# Iterate trough the keys of all samples that have last been plotted (in the rivet_plots folder)
for key in list(ratio0_yvals.keys())[1:]:

    # Extract the sample identifier (number) to build the output file name
    fileNr = key.removeprefix("MyOutput_HHBBTT_reduced_")[:6]
    with open("reweighting_inputs/" + fileNr + "_cos_theta_star.txt", "w") as o:

        # Iterate through the ratio-plot y values of all samples in the plot
        for value in ratio0_yvals[key]:
            if value is np.nan:
                value = 1.
                nan_counter += 1
            # Write the values with some delimiter (" " or "\n") to the new file which will be read by the ANALYSIS
            o.write( str(value)+" " )
            
# Print the number of encountered nans to the standard output
print("WARNING: There where a total of {0} nans".format(nan_counter))