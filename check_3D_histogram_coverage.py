import numpy as np
import yoda

# File & keys setup
fnames = {"000459": "MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"}
HEFTKeys = ["000044", "000045", "000046", "000047", "000048", "000049"]
for key in HEFTKeys:
    fnames[key] = f"MyOutput_HHBBTT_MCGen_14TeV_{key}_TTTF.yoda.gz"

# Histogram path constructor
histoName = lambda key: f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={key}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:TRUEBH=TRUE/_w3D__m_HH__pT_HH__cos_theta_star"
histoName2D_1 = lambda key: f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={key}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:TRUEBH=TRUE/m_HH__pT_HH__1"
histoName2D_2 = lambda key: f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={key}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:TRUEBH=TRUE/m_HH__pT_HH__2"
histoName2D_3 = lambda key: f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={key}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:TRUEBH=TRUE/m_HH__pT_HH__3"
histoName2D_4 = lambda key: f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={key}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:TRUEBH=TRUE/m_HH__pT_HH__4"

# Read YODA files into AnalysisObjects per key
aos = { key: yoda.read(fnames[key], patterns=".*_w3D__m_HH__pT_HH__cos_theta_star.*") for key in HEFTKeys + ["000459"] }
aos2D = { key: yoda.read(fnames[key], patterns=".*m_HH__pT_HH__.*") for key in ["000459"] }

# Function to extract numeric values from bins
def extract_bin_values(bins):
    x_mid = np.array([float(b.xMid()) for b in bins])  # Call xMid() method
    y_mid = np.array([float(b.yMid()) for b in bins])  # Call yMid() method
    try: 
        z_mid = np.array([float(b.zMid()) for b in bins])  # Call zMid() method
    except:
        pass
    values = np.array([b.val() for b in bins])  # Call val() method
    try:
        return x_mid, y_mid, z_mid, values
    except UnboundLocalError:
        return x_mid, y_mid, values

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

histo_000459_2D_1 = aos2D["000459"][histoName2D_1("000459")]
x_mid_000459_2D_1, y_mid_000459_2D_1, values_000459_2D_1 = extract_bin_values(histo_000459_2D_1.bins())
histo_000459_2D_2 = aos2D["000459"][histoName2D_2("000459")]
x_mid_000459_2D_2, y_mid_000459_2D_2, values_000459_2D_2 = extract_bin_values(histo_000459_2D_2.bins())
histo_000459_2D_3 = aos2D["000459"][histoName2D_3("000459")]
x_mid_000459_2D_3, y_mid_000459_2D_3, values_000459_2D_3 = extract_bin_values(histo_000459_2D_3.bins())
histo_000459_2D_4 = aos2D["000459"][histoName2D_4("000459")]
x_mid_000459_2D_4, y_mid_000459_2D_4, values_000459_2D_4 = extract_bin_values(histo_000459_2D_4.bins())


val = [f"{value:.3f}" for value in values_000459]
print(f"Coverage check for the SM 3D histogram: {val}")
print(f"Coverage check for the SM 3D histogram, sum: {np.sum(values_000459)}")
print(f"Coverage check for the SM 3D histogram, sum of all 2Ds: {np.sum(values_000459_2D_1) + np.sum(values_000459_2D_2) + np.sum(values_000459_2D_3) + np.sum(values_000459_2D_4)}")


