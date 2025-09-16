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
    f"IDNR={key}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:REWEIGHTINGVARS=3D_EFT_14TeV:TRUEBH=TRUE/"
    "_3D__m_HH__pT_HH__cos_theta_star"  # later change to _3D__m_HH__pT_HH__cos_theta_star
)

# Read YODA files into AnalysisObjects per key
aos = {
    key: yoda.read(fnames[key], patterns=".*_3D__m_HH__pT_HH__cos_theta_star.*")  # later change to _3D__m_HH__pT_HH__cos_theta_star
    for key in HEFTKeys + ["000459"]
}

# Print this for debugging key errors
# print(aos["000044"])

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
    x_mid = np.array([float(b.xMid()) for b in bins])
    y_mid = np.array([float(b.yMid()) for b in bins])
    z_mid = np.array([float(b.zMid()) for b in bins])
    val   = np.array([float(b.val()) for b in bins])
    err   = np.array([float(b.valueErr()) for b in bins])
    relErr = np.divide(err, val, out=np.zeros_like(err), where=val!=0)
    return x_mid, y_mid, z_mid, val, err, relErr

# Calculate ratio of two histograms including error propagation
def calculate_histogram_ratio(hist1, hist2):
    bins1 = hist1.bins()
    bins2 = hist2.bins()

    # Extract bin values
    x1, y1, z1, v1, e1, rel1 = extract_bin_values(bins1)
    x2, y2, z2, v2, e2, rel2 = extract_bin_values(bins2)

    # Ensure binning is consistent
    if not (np.array_equal(x1, x2) and np.array_equal(y1, y2) and np.array_equal(z1, z2)):
        raise ValueError("Binning of histograms do not match.")

    # Calculate ratio
    ratio = np.divide(v1, v2, out=np.zeros_like(v1), where=v2!=0)

    # Propagate relative error: sqrt( (σ1/v1)^2 + (σ2/v2)^2 )
    rel_ratio_err = np.sqrt(rel1**2 + rel2**2)
    abs_ratio_err = rel_ratio_err * ratio

    return ratio, abs_ratio_err, rel_ratio_err

# Calculate ratios for each HEFT key against "000459"
ratios = {}
for key in HEFTKeys:
    histo1 = aos[key][histoName(key)]
    histo2 = aos["000459"][histoName("000459")]
    ratio, abs_err, rel_err = calculate_histogram_ratio(histo1, histo2)
    ratios[key] = (ratio, abs_err, rel_err)

# Store the "000459" histogram identifiers
histo_000459 = aos["000459"][histoName("000459")]
bins_000459 = histo_000459.bins()
x_mid, y_mid, z_mid, values, errors, relErrors = extract_bin_values(bins_000459)

# all attributes of yoda histo: dir(histo) =  ['__add__', '__class__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__'
#     , '__getattribute__', '__getitem__', '__gt__', '__hash__', '__iadd__', '__init1', '__init2', '__init3', '__init4', '__init__', '__ge__'
#     , '__init_subclass__', '__isub__', '__iter__', '__le__', '__len__', '__lt__', '__ne__', '__new__', '__pyx_vtable__', '__radd__'
#     , '__reduce__', '__reduce_ex__', '__repr__', '__rsub__', '__rtruediv__', '__setattr__', '__setstate__', '__sizeof__', '__str__'
#     , '__sub__', '__subclasshook__', '__truediv__', '_bin', '_binning', '_config', '_global_set', '_local_set', '_mknp', '_set_config'
#     , 'annotation', 'annotations', 'annotationsDict', 'areaUnderCurve', 'auc', 'axisConfig', 'bin', 'binAt', 'binDim', 'bins', 'clearAnnotations'
#     , 'clearBins', 'clone', 'covarianceMatrix', 'deserializeContent', 'deserializeMeta', 'dim', 'divideBy', 'hasAnnotation', 'indexAt'
#     , 'isMasked', 'isVisible', 'lengthContent', 'lengthMeta', 'localToGlobalIndex', 'maskBin', 'maskBinAt', 'maskBins', 'maskSlice'
#     , 'maskedBins', 'mkInert', 'mkScatter', 'name', 'numBins', 'numBinsAt', 'numBinsX', 'numBinsY', 'numBinsZ', 'path', 'rebinX', 'rebinXBy'
#     , 'rebinXTo', 'rebinY', 'rebinYBy', 'rebinYTo', 'rebinZ', 'rebinZBy', 'rebinZTo', 'reset', 'rmAnnotation', 'scale', 'serializeContent'
#     , 'serializeMeta', 'set', 'setAnnotation', 'setPath', 'setTitle', 'sources', 'title', 'type', 'vals', 'xEdges', 'xMax', 'xMaxs', 'xMids'
#     , 'xMin', 'xMins', 'xWidths', 'yEdges', 'yMax', 'yMaxs', 'yMids', 'yMin', 'yMins', 'yWidths', 'zEdges', 'zMax', 'zMaxs', 'zMids', 'zMin'
#     , 'zMins', 'zWidths']

identifiers = np.array([
    f"{m_hh:.3f}__{pt_hh:.3f}__{cos:.3f}"
    for m_hh, pt_hh, cos in zip(x_mid, y_mid, z_mid)
])

# Save ratios to files with relative errors
output_dir = "/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_inputs/"
for key, (ratio, abs_err, rel_err) in ratios.items():
    full_entries = np.array([
        f"{i} {r:.16f} {ae:.16f} {re:.16f}"
        for i, r, ae, re in zip(identifiers, ratio, abs_err, rel_err)
    ])
    filename = f"{output_dir}{key[-2:]}_3D_EFT_14TeV_perHist.txt"
    np.savetxt(filename, full_entries, fmt="%s")
    print(f"Saved ratios for {key} to {filename}")
