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
    "_w3D__m_HH__pT_HH__cos_theta_star"
)

# Read YODA files into AnalysisObjects per key
aos = {
    key: yoda.read(fnames[key], patterns=".*_w3D__m_HH__pT_HH__cos_theta_star.*")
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


# Store the "000459" histogram as a NumPy histogram
histo_000459 = aos["000459"][histoName("000459")]
bins_000459 = histo_000459.bins()
x_mid_000459, y_mid_000459, z_mid_000459, values_000459 = extract_bin_values(bins_000459)

values_000459 = np.array([f"{value:.3f}" for value in values_000459])
print(f"Coverage check for the SM 3D histogram: {values_000459}")

