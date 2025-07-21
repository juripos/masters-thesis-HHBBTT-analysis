### ChatGPT: #########################################################################
# # Example data (replace with your real data)
# bin_centers = np.array([...])
# red_yvals = np.array([...])
# red_errors = np.array([...])
# blue_yvals = np.array([...])
# blue_errors = np.array([...])

# # Optional: mask to ignore empty bins or bins with zero error
# valid_bins = (red_errors > 0) & (blue_errors > 0)

# # Apply mask
# red = red_yvals[valid_bins]
# blue = blue_yvals[valid_bins]
# err_red = red_errors[valid_bins]
# err_blue = blue_errors[valid_bins]

# # Combined uncertainty
# combined_errors = np.sqrt(err_red**2 + err_blue**2)

# # Chi2 calculation
# chi2 = np.sum((red - blue)**2 / combined_errors**2)

# # Degrees of freedom (number of bins used)
# ndof = len(red)
# chi2_ndof = chi2 / ndof if ndof > 0 else float("nan")

# # Output
# print(f"Chi² = {chi2:.2f}")
# print(f"ndof = {ndof}")
# print(f"Chi²/ndof = {chi2_ndof:.2f}")
######################################################################################

import numpy as np  ## double marked linse have been changed, w.r.t. correct_plot_files.py

histo_names = ["e_m_HH_normal",]

for histo_name in histo_names:
    dateiname = "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + ".py"
    dateiname__data = "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + "__data.py"  ##

    # Histogram plot datei einlesen
    with open(dateiname, "r") as f:
        text = f.read()

    # Histogram data datei einlesen  ##
    with open(dateiname__data, "r") as f__data:  ##
        text__data = f__data.read()  ##