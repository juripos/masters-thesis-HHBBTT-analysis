import yoda
# import numpy as np
from efttools.utils.Parametrization import Parametrization

"""
    data = {'wilson_data': ..., 'xsec_relative'}
    where: 'wilson_data'   : [the numerical values of the subset of Wilson coefficients that is being fitted]
           'xsec_relative' : [the relative, SM-subtracted cross section (sigma - sigma_SM) / (sigma_SM) that corresponds to these parameters].

    def from_orders(data, orders = [1], tolerance = 1e-10, operator_names = ParamConfig.top_config["operators_SMEFTsim"]):
"""


# operator_names = ["cgghh", "ctthh"]
# for "loop over bins in 3D Histos":
#     "make 1 polyfit for each bin"
# orders = [1, 2]
# data = { "wilson_data" : [[0.5,0.0,-0.5,1.0], [0.5,0.0,-0.5,1.0]], "xsec_relative" : } 

# -------------------------------
# Utils
# -------------------------------
import re

def assemble_design_matrix_legend(expr_string):
    """
    Parse an expression string like "[cgghh**2, ctthh**2, ctthh, cgghh, 1]"
    into a legend list of lists:
    [['cgghh','cgghh'], ['ctthh','ctthh'], ['ctthh'], ['cgghh'], ['1']]
    """
    expr_string = expr_string.strip()[1:-1]
    terms = [t.strip() for t in expr_string.split(",")]

    legend = []
    for term in terms:
        # match patterns like name**power, name, or 1
        match = re.match(r"([a-zA-Z_][a-zA-Z0-9_]*|1)\s*(?:\*\*(\d+))?", term)
        if not match:
            raise ValueError(f"Could not parse term: {term}")
        name, power = match.groups()
        power = int(power) if power else 1
        legend.append([name] * power)

    return legend


# -------------------------------
# Settings
# -------------------------------
# Map each YODA file to its Wilson coefficient values
yoda_inputs = {
    "MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz": {"cgghh":  0.5, "ctthh":  0.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz": {"cgghh":  1.0, "ctthh":  0.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000046_TTTF.yoda.gz": {"cgghh": -0.5, "ctthh":  0.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000047_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh":  0.5},
    "MyOutput_HHBBTT_MCGen_14TeV_000048_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh":  1.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000049_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh": -0.5},
    "MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh":  0.0},  # SM reference
}

operator_names = [key for key in yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"].keys()]
print("operator_names: ", operator_names, "")
polynomial = lambda cgghh, ctthh: [cgghh**2, ctthh**2, ctthh, cgghh]
legend = assemble_design_matrix_legend("[cgghh**2, ctthh**2, ctthh, cgghh]")
print("legend: ", legend)
tolerances = [0.2, 1.0, 10, 100, 1000]

# if "'1'" in legend and not (legend[-6:] == "['1']]"):
#     IndexError("The linear term of the polynomial MUST be last!")
# raise IndexError("break.")

# from my code, fitting the polynomial [cgghh**2, ctthh**2, ctthh, cgghh] and adding the 1 term manually like the original code.
# Poly: (1.0) * one^1 + (120.07671275864288) * cgghh^2 + (89.67596729980411) * ctthh^2 + (-19.226056092805337) * ctthh^1 + (-24.180935390972458) * cgghh^1
# from the original code, fitting order 2
# Poly: (1.0) * one^1 + (0.05085865059186992) *  + (-24.153194308831488) * cgghh^1 + (-19.198315010664295) * ctthh^1 + (119.98424248483953) * cgghh^2 + (0.0) * ctthh^1cgghh^1 + (89.58349702600071) * ctthh^

# -------------------------------
# Load histograms
# -------------------------------
# Histogram path constructor
IDS = ["000044", "000045", "000046", "000047", "000048", "000049", "000459"]  # must be ordered like the filenames in yoda_inputs above
histoNames = [f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={ID}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:REWEIGHTINGVARS=3D_EFT_14TeV:TRUEBH=TRUE/_3D__m_HH__pT_HH__cos_theta_star" for ID in IDS]

all_hists = {}
for fname, histoName in zip(yoda_inputs.keys(), histoNames):
    ao = yoda.read(fname, patterns=".*_3D__m_HH__pT_HH__cos_theta_star.*")
    all_hists[fname] = ao[histoName]  # ao[histoName] returns the histogram, for nominal weights
    
# -------------------------------
# Counters
# -------------------------------
attempted =    {t: 0 for t in tolerances} # how many bins reached each tolerance stage
failed_at =    {t: 0 for t in tolerances} # how many times an attempt at a tolerance raised RuntimeError
succeeded_at = {t: 0 for t in tolerances} # how many bins succeeded at that tolerance (first success)
failed_all = 0                            # how many bins failed for all tolerances
failed_unexpected = 0                     # how many faild with other error thean RuntimeError
total_bins = 0

# -------------------------------
# Loop over bins and fit
# -------------------------------
SM_histogram = all_hists["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"]

# ----------- cannot loop over bins of only one hist, since the h.index() cannot be used to address bins in the other hisograms, for no reason.. ----------
# # loop over bins of one histogram, address the others via index
# for SM_bin in SM_histogram.bins():
# # helper function
# _bins = lambda h: h.bins()
# # get number of bins in x,y,z-direction, which must be the same for all histograms
# nx = len(SM_histogram.xMids())
# ny = len(SM_histogram.yMids())
# nz = len(SM_histogram.zMids())
# ---------------------------------------------------------------------------------------------------------------------------------------------------------

# Get the parametrization for each bin
for SM_bin in SM_histogram.bins():
    total_bins+=1
    # Get the SM bin separately, as a reference bin for extracting midpoints, calculating xsec_rel, etc.
    sigma_SM = SM_bin.val()
    xsec_rel = lambda sigma: (sigma - sigma_SM) / (sigma_SM)
    
    # Build dataset for each bin
    data = [{"wilson_data": {"cgghh":  0.0, "ctthh":  0.0}, "xsec_relative": xsec_rel(sigma_SM)}]

    for fname, coeffs in yoda_inputs.items():
        if fname == "MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz": continue
        sigma_c = all_hists[fname]._bin(SM_bin.index()).val()
        entry = {"wilson_data": coeffs, "xsec_relative": xsec_rel(sigma_c)}
        data.append(entry)

    # try tolerances in sequence
    succeeded = False
    for tol in tolerances:
        attempted[tol] += 1
        try:
            param = Parametrization.from_orders(data, orders=None, operator_names=operator_names, tolerance=tol, polynomial=polynomial, legend=legend)
        except RuntimeError as e:
            failed_at[tol] += 1
            # concise message; keeps the loop going to next tolerance
            # you can enable more verbose prints if you want more detail per failure
            # print(f"Bin ({SM_bin.xMid()},{SM_bin.yMid()},{SM_bin.zMid()}: fit failed -> {e}")
            continue
        # except Exception as e:
        #     failed_at[tol] += 1
        #     failed_unexpected += 1
        #     print(f"Bin ({SM_bin.xMid()},{SM_bin.yMid()},{SM_bin.zMid()}) tol={tol}: unexpected error -> {e}")
        #     continue

        # success
        succeeded_at[tol] += 1
        succeeded = True
        poly_str = Parametrization.to_polynomial(param)
        # tex_str = Parametrization.to_tex_string(param)
        print(f"Bin ({SM_bin.xMid()},{SM_bin.yMid()},{SM_bin.zMid()}) succeeded at tol={tol}")
        print(f"  Poly:  {poly_str}\n")
        # print(f"  LaTeX: {tex_str}")
        break

    if not succeeded:
        failed_all += 1
        # print(f"Bin ({SM_bin.xMid()},{SM_bin.yMid()},{SM_bin.zMid()}) FAILED for all tolerances.")

    # print("take a breake, you made it through the first try :)")
    # break
    # raise IndexError("take a breake :)")



# -------------------------------
# Summary
# -------------------------------
print("\n=== FIT SUMMARY ===")
print(f"Total interior bins visited: {total_bins}")
print(f"Bins that failed for all tolerances {tolerances}: {failed_all}")
print(f"Bins that failed unexpected, without RuntimeError: {failed_unexpected}\n")
print("Per-tolerance attempts / successes / failures:")
for t in tolerances:
    print(f" tol={t:8g} : attempted ={attempted[t]:5d}, succeeded ={succeeded_at[t]:5d}, failed ={failed_at[t]:5d}")
