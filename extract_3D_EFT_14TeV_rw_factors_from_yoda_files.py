import numpy as np
import yoda

# File & keys setup
fnames = {"000459": "MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"}
HEFTKeys = ["000044", "000045", "000046", "000047", "000048", "000049"]
for key in HEFTKeys:
    fnames[key] = f"MyOutput_HHBBTT_MCGen_14TeV_{key}_TTTF.yoda.gz"

# Histogram path constructor
histoName = lambda key: (
    "/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:"
    f"IDNR={key}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:TRUEBH=TRUE/"
    "_r3D__m_HH__pT_HH__cos_theta_star"
)

# Read YODA files into AnalysisObjects per key
aos = {
    key: yoda.read(fnames[key], patterns=".*_r3D__m_HH__pT_HH__cos_theta_star.*")
    for key in HEFTKeys + ["000459"]
}

# Function to extract numeric values from bins
def extract_bin_values(bins):
    x_mid = np.array([float(b.xMid()) for b in bins])  # Call xMid() method
    y_mid = np.array([float(b.yMid()) for b in bins])  # Call yMid() method
    z_mid = np.array([float(b.zMid()) for b in bins])  # Call zMid() method
    values = np.array([b.val() for b in bins])  # Call val() method
    return x_mid, y_mid, z_mid, values

# Function to calculate ratio of two histograms
def calculate_histogram_ratio(hist1, hist2):
    bins1 = hist1.bins()
    bins2 = hist2.bins()

    # Extract bin values
    x_mid1, y_mid1, z_mid1, values1 = extract_bin_values(bins1)
    x_mid2, y_mid2, z_mid2, values2 = extract_bin_values(bins2)

    # Ensure binning is consistent
    if not np.array_equal(x_mid1, x_mid2) or not np.array_equal(y_mid1, y_mid2) or not np.array_equal(z_mid1, z_mid2):
        raise ValueError("Binning of histograms do not match.")

    # Calculate ratio
    ratio = values1 / values2
    return ratio

# Calculate ratios for each HEFT key against "000459"
ratios = {}
for key in HEFTKeys:
    histo1 = aos[key][histoName(key)]
    histo2 = aos["000459"][histoName("000459")]
    ratio = calculate_histogram_ratio(histo1, histo2)
    ratios[key] = ratio

# Store the "000459" histogram as a NumPy histogram
histo_000459 = aos["000459"][histoName("000459")]
bins_000459 = histo_000459.bins()
x_mid_000459, y_mid_000459, z_mid_000459, values_000459 = extract_bin_values(bins_000459)

identifiers = np.array(["{0:.3f}__{1:.3f}__{2:.3f}".format(m_hh_mid, pT_hh_mid, cos_mid) for m_hh_mid in np.unique(x_mid_000459) for pT_hh_mid in np.unique(y_mid_000459) for cos_mid in np.unique(z_mid_000459)])

# # Assuming the histogram is 3D, you can flatten the values for storage
# flattened_values_000459 = values_000459.flatten()

# # Save the flattened values to a NumPy file
# np.save("histo_000459.npy", flattened_values_000459)
# print("Saved '000459' histogram as NumPy array to 'histo_000459.npy'")

# Save ratios to files
output_dir = "/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_inputs/"
for key, ratio in ratios.items():
    full_entries = np.array([ i + " " + j for i,j in zip(identifiers, [f"{r:.16f}" for r in ratio]) ])
    filename = f"{output_dir}{key}_3D_EFT_14TeV.txt"
    np.savetxt(filename, full_entries, fmt="%s")
    print(f"Saved ratios for {key} to {filename}")
