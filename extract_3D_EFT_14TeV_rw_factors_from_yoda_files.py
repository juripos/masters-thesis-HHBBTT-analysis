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
    "_r3D__m_HH__pT_HH__cos_theta_star"  # later change to _3D__m_HH__pT_HH__cos_theta_star
)

# Read YODA files into AnalysisObjects per key
aos = {
    key: yoda.read(fnames[key], patterns=".*_r3D__m_HH__pT_HH__cos_theta_star.*")  # later change to _3D__m_HH__pT_HH__cos_theta_star
    for key in HEFTKeys + ["000459"]
}

# Methods on signle bin: ['__add__', '__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__gt__',
#   '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__pyx_vtable__', '__radd__', '__reduce__',
#     '__reduce_ex__', '__repr__', '__rsub__', '__setattr__', '__setstate__', '__sizeof__', '__str__', '__sub__', '__subclasshook__', '__weakref__', 
#     '_binning', '_index', '_indices', '_masked', 'add', 'attach', 'clone', 'dVol', 'deserializeSources', 'edge', 'err', 'errAvg', 'errDown', 
#     'errDownUp', 'errEnv', 'errNeg', 'errNegPos', 'errPos', 'errUp', 'hasSource', 'index', 'isMasked', 'max', 'mid', 'min', 'numErrs', 
#     'quadSum', 'quadSumAvg', 'quadSumEnv', 'quadSumMax', 'quadSumMin', 'quadSumNeg', 'quadSumPos', 'raw', 'relErr', 'relErrAvg', 'relErrDown', 
#     'relErrDownUp', 'relErrEnv', 'relErrUp', 'relTotalErr', 'relTotalErrAvg', 'relTotalErrEnv', 'relTotalErrNeg', 'relTotalErrPos', 'renameSource', 
#     'reset', 'rmErrs', 'rmSource', 'scale', 'serializeSources', 'set', 'setBinning', 'setErr', 'setIndices', 'setVal', 'setValue', 'sources', 
#     'subtract', 'totalErr', 'totalErrAvg', 'totalErrEnv', 'totalErrMax', 'totalErrMin', 'totalErrNeg', 'totalErrPos', 'val', 'valMax', 'valMin', 
#     'valueErr', 'width', 'xEdge', 'xMax', 'xMid', 'xMin', 'xWidth', 'yEdge', 'yMax', 'yMid', 'yMin', 'yWidth', 'zEdge', 'zMax', 'zMid', 'zMin', 'zWidth']
# Function to extract numeric values from bins
def extract_bin_values(bins):
    print(help(bins[0]))
    x_mid = np.array([float(b.xMid()) for b in bins])  # Call xMid() method
    y_mid = np.array([float(b.yMid()) for b in bins])  # Call yMid() method
    z_mid = np.array([float(b.zMid()) for b in bins])  # Call zMid() method
    val = np.array([float(b.val()) for b in bins])  # Call val() method
    err  = np.array([float(b.valueErr()) for b in bins])  # Call errW() method
    relErr = np.array([e/v for v,e in zip(val,err)])  # Call relErrW() method
    return x_mid, y_mid, z_mid, val, err, relErr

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
print(x_mid_000459, y_mid_000459, z_mid_000459)

identifiers = np.array(["{0:.3f}__{1:.3f}__{2:.3f}".format(m_hh_mid, pT_hh_mid, cos_mid) for m_hh_mid, pT_hh_mid, cos_mid in zip(x_mid_000459, y_mid_000459, z_mid_000459)])

# Save ratios to files
output_dir = "/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_inputs/"
for key, ratio in ratios.items():
    full_entries = np.array([ i + " " + r for i,r in zip(identifiers, [f"{r:.16f}" for r in ratio]) ])
    filename = f"{output_dir}{key}_3D_EFT_14TeV.txt"
    np.savetxt(filename, full_entries, fmt="%s")
    print(f"Saved ratios for {key} to {filename}")
