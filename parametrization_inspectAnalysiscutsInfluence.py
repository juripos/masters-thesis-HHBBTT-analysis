import yoda
import numpy as np
from efttools.utils.Parametrization import Parametrization
import matplotlib.pyplot as plt
from matplotlib import cm
import atlasify as atl
from atlasify import atlasify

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
    Parse an expression string like "[1, cgghh**2, ctthh**2, ctthh*cgghh, ctthh, cgghh]"
    into a legend list of lists:
    [['1'], ['cgghh','cgghh'], ['ctthh','ctthh'], ['ctthh','cgghh'], ['ctthh'], ['cgghh']]
    """
    expr_string = expr_string.strip()[1:-1]
    terms = [t.strip() for t in expr_string.split(",") if t.strip()]

    legend = []
    for term in terms:
        # split by * that are NOT part of **
        factors = [f.strip() for f in re.split(r'(?<!\*)\*(?!\*)', term) if f.strip()]
        term_legend = []

        for factor in factors:
            # match patterns like name**power, name, or 1
            match = re.match(r"^([a-zA-Z_][a-zA-Z0-9_]*|1)\s*(?:\*\*\s*(\d+))?$", factor)
            if not match:
                raise ValueError(f"Could not parse factor: '{factor}'")
            name, power = match.groups()
            power = int(power) if power else 1
            term_legend.extend([name] * power)

        legend.append(term_legend)

    return legend


# -------------------------------
# Settings
# -------------------------------
# Map each YODA file to its Wilson coefficient values
yoda_inputs = {
    "MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh":  0.0},  # SM reference
    "MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz": {"cgghh":  0.5, "ctthh":  0.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz": {"cgghh":  1.0, "ctthh":  0.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000046_TTTF.yoda.gz": {"cgghh": -0.5, "ctthh":  0.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000047_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh":  0.5},
    "MyOutput_HHBBTT_MCGen_14TeV_000048_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh":  1.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000049_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh": -0.5},
    "MyOutput_HHBBTT_MCGen_14TeV_000091_TTTF.yoda.gz": {"cgghh":  0.5, "ctthh": 0.5},
    "MyOutput_HHBBTT_MCGen_14TeV_000093_TTTF.yoda.gz": {"cgghh":  0.5, "ctthh": -0.5},
}
yoda_inputs_wcuts = {
    "MyOutput_HHBBTT_MCGen_14TeV_000459_FTTT.yoda.gz": {"cgghh":  0.0, "ctthh":  0.0},  # SM reference
    "MyOutput_HHBBTT_MCGen_14TeV_000044_FTTT.yoda.gz": {"cgghh":  0.5, "ctthh":  0.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000045_FTTT.yoda.gz": {"cgghh":  1.0, "ctthh":  0.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000046_FTTT.yoda.gz": {"cgghh": -0.5, "ctthh":  0.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000047_FTTT.yoda.gz": {"cgghh":  0.0, "ctthh":  0.5},
    "MyOutput_HHBBTT_MCGen_14TeV_000048_FTTT.yoda.gz": {"cgghh":  0.0, "ctthh":  1.0},
    "MyOutput_HHBBTT_MCGen_14TeV_000049_FTTT.yoda.gz": {"cgghh":  0.0, "ctthh": -0.5},
    "MyOutput_HHBBTT_MCGen_14TeV_000091_FTTT.yoda.gz": {"cgghh":  0.5, "ctthh": 0.5},
    "MyOutput_HHBBTT_MCGen_14TeV_000093_FTTT.yoda.gz": {"cgghh":  0.5, "ctthh": -0.5},
}

operator_names = [key for key in yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"].keys()]
print("operator_names: ", operator_names, "")
# ------- needs to be adjusted ---------------------------------------------
polynomial = lambda cgghh, ctthh: [1, cgghh**2, ctthh**2, ctthh*cgghh, ctthh, cgghh]
output_polynomial = lambda params, cgghh, ctthh: params[0] * 1 + params[1] * cgghh**2 +  params[2] * ctthh**2 + params[3] * ctthh*cgghh + params[4] * ctthh +  params[5] * cgghh
output_polynomial_z = lambda params, z: params[0]*1 + params[1]*0.25 +  params[2]/0.25 * z**2 + params[3] * z + params[4]/0.5 * z + params[5]*0.5
legend = assemble_design_matrix_legend("[1, cgghh**2, ctthh**2, ctthh*cgghh, ctthh, cgghh]")
# --------------------------------------------------------------------------
print("legend: ", legend)
tolerances = [0.2, 1.0, 5, 10, 100, 1000, 10000]
# raise IndexError("take a breake :)")

# if ['1'] in legend and legend[-1] != ['1']:
#     raise IndexError("The linear term of the polynomial MUST be last!")

# from my code, fitting the polynomial [cgghh**2, ctthh**2, ctthh, cgghh] and adding the 1 term manually like the original code.
# Poly: (1.0) * one^1 + (120.07671275864288) * cgghh^2 + (89.67596729980411) * ctthh^2 + (-19.226056092805337) * ctthh^1 + (-24.180935390972458) * cgghh^1
# from the original code, fitting order 2
# Poly: (1.0) * one^1 + (0.05085865059186992) *  + (-24.153194308831488) * cgghh^1 + (-19.198315010664295) * ctthh^1 + (119.98424248483953) * cgghh^2 + (0.0) * ctthh^1cgghh^1 + (89.58349702600071) * ctthh^

# -------------------------------
# Load histograms
# -------------------------------
# Histogram path constructor
IDS = ["000459", "000044", "000045", "000046", "000047", "000048", "000049", "000091", "000093"]  # must be ordered like the filenames in yoda_inputs above
histoNames = [f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={ID}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:REWEIGHTINGVARS=3D_EFT_14TeV:TRUEBH=TRUE/_3D__m_HH__pT_HH__cos_theta_star" for ID in IDS]
histoNames_wcuts = [f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=TRUE:IDNR={ID}:INVISIBLES=FALSE:MUONS=TRUE:REWEIGHTING=0:REWEIGHTINGVARS=3D_EFT_14TeV:TRUEBH=TRUE/_3D__m_HH__pT_HH__cos_theta_star" for ID in IDS]

all_hists = {}
for fname, histoName in zip(yoda_inputs.keys(), histoNames):
    ao = yoda.read(fname, patterns=".*_3D__m_HH__pT_HH__cos_theta_star.*")
    all_hists[fname] = ao[histoName]  # ao[histoName] returns the histogram, for nominal weights
all_hists_wcuts = {}
for fname, histoName in zip(yoda_inputs_wcuts.keys(), histoNames_wcuts):
    ao = yoda.read(fname, patterns=".*_3D__m_HH__pT_HH__cos_theta_star.*")
    all_hists_wcuts[fname] = ao[histoName]  # ao[histoName] returns the histogram, for nominal weights
    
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
SM_histogram_wcuts = all_hists_wcuts["MyOutput_HHBBTT_MCGen_14TeV_000459_FTTT.yoda.gz"]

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

# collect_midpoints = [()]
late_success = []
latest_success = []
special_bins = []
results = []
# last_bin is used to collect all values of a bin, if some entry is empty,
# wich is then used to merge this bin with the one following after.
# A bin is empty, if the error 'Error map has no such key: stats' is raised,
# since the 'error map' is empty whenever there was not a single entry in
# a bin.
# The following three lines need to be executed to initialize (or to empty)
# the last_bin content
last_bin = {"sigma_SM" : 0, "sigma_SM_wcuts" : 0, "sigma_SM_relErr" : 0, "sigma_SM_wcuts_relErr" : 0, "sigma_c" : 0, "sigma_c_wcuts" : 0, "bin_nr_correction" : "", "xMid" : "", "yMid" : "", "zMid" : ""}
for fname_wcuts in yoda_inputs_wcuts.keys():
    last_bin[fname_wcuts] = { n : 0 for n in ["sigma_c", "sigma_c_wcuts", "sigma_c_relErr", "sigma_c_wcuts_relErr"]}

param_list = np.empty( (len(SM_histogram.zMids()), 
                        len(SM_histogram.xMids()), 
                        len(SM_histogram.yMids()),
                        len(polynomial(0,0))) )
param_wcuts_list = np.empty( (len(SM_histogram.zMids()), 
                              len(SM_histogram.xMids()), 
                              len(SM_histogram.yMids()),
                              len(polynomial(0,0))) )
p_vals = np.empty( (len(SM_histogram.zMids()), 
                    len(SM_histogram.xMids()), 
                    len(SM_histogram.yMids())) )
p_vals_wcuts = np.empty( (len(SM_histogram.zMids()), 
                    len(SM_histogram.xMids()), 
                    len(SM_histogram.yMids())) )
x = lambda i: i  %  len(SM_histogram.xMids())
y = lambda i: i // len(SM_histogram.xMids())  % len(SM_histogram.yMids())
z = lambda i: i // (len(SM_histogram.yMids()) * len(SM_histogram.xMids()))  % len(SM_histogram.zMids())

# Get the parametrization for each bin
for bin_num, SM_bin in enumerate(SM_histogram.bins()):
    total_bins+=1
    # Get the SM bin separately, as a reference bin for extracting midpoints, calculating xsec_rel, etc.
    sigma_SM = SM_bin.val() + last_bin["sigma_SM"]
    sigma_SM_wcuts = SM_histogram_wcuts._bin(SM_bin.index()).val() + last_bin["sigma_SM_wcuts"]
    # print("look at attribtes with dir(SM_bin): ", dir(SM_bin))
    # print("look at help with help(SM_bin.val): ", help(SM_bin.val))
    # print("look at type with type(SM_bin.relErr): ", (SM_bin.sources()))
    sigma_SM_relErr = np.sqrt( np.abs(SM_bin.relErr("stats")[-1])**2 + last_bin["sigma_SM_relErr"]**2 )
    sigma_SM_wcuts_relErr = np.sqrt( np.abs(SM_histogram_wcuts._bin(SM_bin.index()).relErr("stats")[-1])**2 + last_bin["sigma_SM_wcuts_relErr"]**2 )
    print("relErr_SM = ", sigma_SM_relErr)
    print("relErr_SM_wcuts = ", sigma_SM_wcuts_relErr)
    xsec_rel       = lambda sigma_BSM: (sigma_BSM - sigma_SM) / (sigma_SM)
    xsec_rel_wcuts = lambda sigma_BSM: (sigma_BSM - sigma_SM_wcuts) / (sigma_SM_wcuts)
    xsec_rel_err       = lambda sigma_BSM_relErr, sigma_BSM: sigma_BSM / sigma_SM * np.sqrt((sigma_SM_relErr)**2 + (sigma_BSM_relErr)**2)
    xsec_rel_wcuts_err = lambda sigma_BSM_relErr, sigma_BSM: sigma_BSM / sigma_SM_wcuts * np.sqrt((sigma_SM_wcuts_relErr)**2 + (sigma_BSM_relErr)**2)
    errs       = [0.]  # xsec_rel_err(sigma_SM_relErr sigma_SM)
    errs_wcuts = [0.]  # xsec_rel_wcuts_err(sigma_SM_wcuts_relErr, sigma_SM_wcuts)
    
    # Build dataset for each bin
    data       = [{"wilson_data": {"cgghh":  0.0, "ctthh":  0.0}, "xsec_relative": xsec_rel(sigma_SM)}]
    data_wcuts = [{"wilson_data": {"cgghh":  0.0, "ctthh":  0.0}, "xsec_relative": xsec_rel_wcuts(sigma_SM_wcuts)}]

    error_occured = False
    for (fname, coeffs), (fname_wcuts, coeffs_wcuts) in zip(yoda_inputs.items(),yoda_inputs_wcuts.items()):
        if fname == "MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz": continue
        if fname_wcuts == "MyOutput_HHBBTT_MCGen_14TeV_000459_FTTT.yoda.gz": continue
        sigma_c = all_hists[fname]._bin(SM_bin.index()).val() + last_bin[fname_wcuts]["sigma_c"]
        sigma_c_wcuts = all_hists_wcuts[fname_wcuts]._bin(SM_bin.index()).val() + last_bin[fname_wcuts]["sigma_c_wcuts"]
        sigma_c_relErr = np.sqrt( np.abs(all_hists[fname]._bin(SM_bin.index()).relErr("stats")[-1])**2 + last_bin[fname_wcuts]["sigma_c_relErr"]**2 )
        try:
            sigma_c_wcuts_relErr = np.sqrt( np.abs(all_hists_wcuts[fname_wcuts]._bin(SM_bin.index()).relErr("stats")[-1])**2 + last_bin[fname_wcuts]["sigma_c_wcuts_relErr"]**2 )
        except yoda.RangeError as e:
            # if e == "Error map has no such key: stats":
            print(f"the error was: '{e}' , type: {type(e)}")
            if not error_occured:
                last_bin["sigma_SM"] = sigma_SM
                last_bin["sigma_SM_wcuts"] = sigma_SM_wcuts
                last_bin["sigma_SM_relErr"] = sigma_SM_relErr
                last_bin["sigma_SM_wcuts_relErr"] = sigma_SM_wcuts_relErr
                last_bin["bin_nr_correction"] += f"+{total_bins:03.0f}"
                last_bin["xMid"] += f" & {SM_bin.xMid()}"
                last_bin["yMid"] += f" & {SM_bin.yMid()}"
                last_bin["zMid"] += f" & {SM_bin.zMid()}"
            error_occured = True
            continue
            # else:
            #     raise yoda.RangeError(e)
        last_bin[fname_wcuts]["sigma_c"] = sigma_c
        last_bin[fname_wcuts]["sigma_c_relErr"] = sigma_c_relErr
        last_bin[fname_wcuts]["sigma_c_wcuts"] = sigma_c_wcuts
        last_bin[fname_wcuts]["sigma_c_wcuts_relErr"] = sigma_c_wcuts_relErr

            
        print("sigma_c_relErr = ", sigma_c_relErr)
        print("sigma_c_wcuts_relErr = ", sigma_c_wcuts_relErr)
        entry = {"wilson_data": coeffs, "xsec_relative": xsec_rel(sigma_c)}
        entry_wcuts = {"wilson_data": coeffs_wcuts, "xsec_relative": xsec_rel_wcuts(sigma_c_wcuts)}
        data.append(entry)
        data_wcuts.append(entry_wcuts)
        errs.append(xsec_rel_err(sigma_c_relErr, sigma_c))
        errs_wcuts.append(xsec_rel_wcuts_err(sigma_c_wcuts_relErr, sigma_c_wcuts))
    
    if error_occured: 
        special_bins.append(total_bins+1)
        continue


    # try tolerances in sequence
    succeeded = False
    attempts_per_bin = 0
    for tol in tolerances:
        attempted[tol] += 1
        attempts_per_bin += 1
        try:
            param      , p_val,       chi2red       = Parametrization.from_orders(data,       orders=None, operator_names=operator_names, tolerance=tol, data_errs=errs,       polynomial=polynomial, legend=legend)
            param_wcuts, p_val_wcuts, chi2red_wcuts = Parametrization.from_orders(data_wcuts, orders=None, operator_names=operator_names, tolerance=tol, data_errs=errs_wcuts, polynomial=polynomial, legend=legend)
        except RuntimeError as e:
            failed_at[tol] += 1
            continue

        # for late success, save midpoints:
        if attempts_per_bin > 2:
            late_success.append(total_bins)
            if tol == tolerances[-1] :
                latest_success.append(total_bins) 

        # success
        succeeded_at[tol] += 1
        succeeded = True
        poly_str = Parametrization.to_polynomial(param)
        poly_str_wcuts = Parametrization.to_polynomial(param_wcuts)

        # print(f"Bin ({SM_bin.xMid()},{SM_bin.yMid()},{SM_bin.zMid()}) succeeded at tol={tol}")
        # print(f"  Poly:  {poly_str}\n")
        # print(f"  Poly:  {poly_str_wcuts}\n")

        params       = [coeff for (operator_content, coeff) in param]
        params_wcuts = [coeff for (operator_content, coeff) in param_wcuts]


        vals       = [np.abs(p["xsec_relative"]) for p in data]
        vals_wcuts = [np.abs(p["xsec_relative"]) for p in data_wcuts]
        vals_ordered = np.array([ [i,j] if i>j else [j,i] for i,j in zip(vals,vals_wcuts) ])
        # all_in_tolerance = lambda atol, rtol: np.array([ (np.abs(a-b) <= (atol) if not atol == 0 else ) or np.abs(a-b) <= rtol * np.abs(a) for a,b in vals_ordered ]).all()
        # rdiff = vals_ordered[:,1]/vals_ordered[:,0]

        # store p-value
        p_vals[z(bin_num)][x(bin_num)][y(bin_num)] = p_val
        p_vals_wcuts[z(bin_num)][x(bin_num)][y(bin_num)] = p_val_wcuts

        # store parameters
        param_list[z(bin_num)][x(bin_num)][y(bin_num)] = np.array(params)
        param_wcuts_list[z(bin_num)][x(bin_num)][y(bin_num)] = np.array(params_wcuts)

        # plot the results
        if total_bins in [1, 4, 23, 26, 58, 102, 481, 649, 797] or last_bin["bin_nr_correction"] or not np.allclose(vals_ordered[:,0],vals_ordered[:,1],atol=10,rtol=0.1):
            print("total bins:",total_bins,"not allclose??", np.isclose(vals_ordered[:,0],vals_ordered[:,1],atol=0,rtol=0.5))
            xsteps = np.linspace(-0.7, 1.2)
            
            breite=18
            hoehe=8
            fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=[breite/2.54, hoehe/2.54], sharey=True, layout='constrained')
            # fig.subplots_adjust(wspace=20) # not compatible with layout="constraind"
            fig.get_layout_engine().set(w_pad=0, wspace=0)
            atl.ATLAS = "Simulation"

            # The following if clause must be omitted if multiple bins in a row are merged
            # Edit: may omit the if statement anyhow..
            correction_xMid = last_bin['xMid'] # if (last_bin['xMid']!=' & '+str(SM_bin.xMid())) else ""
            correction_yMid = last_bin['yMid'] # if (last_bin['yMid']!=' & '+str(SM_bin.yMid())) else ""
            correction_zMid = last_bin['zMid'] # if (last_bin['zMid']!=' & '+str(SM_bin.zMid())) else ""
            fig.suptitle(r"Bin ($m_{HH}^\mathrm{mid}$ = "+f"{SM_bin.xMid()}{correction_xMid}"+r", $pT_{HH}^\mathrm{mid}$ = "+f"{SM_bin.yMid()}{correction_yMid}"+r", $|\cos(\theta*)|^\mathrm{mid}$ = "+f"{SM_bin.zMid()}{correction_zMid}"+r"), $\chi^2/$"+"dof = "+f"{chi2red:.2f}")

            ax1.errorbar([ yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"]["cgghh"],
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz"]["cgghh"], 
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz"]["cgghh"], 
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000046_TTTF.yoda.gz"]["cgghh"] ],
                         [p["xsec_relative"] for p in [data[0], data[1], data[2], data[3]]] , 
                         yerr=[errs[0], errs[1], errs[2], errs[3]],
                         fmt='s', markerfacecolor='none', markeredgecolor="black",ecolor="black")  # , label="w/o cuts" , markeredgewidth=1.5, markersize=6
            ax1.plot(xsteps, [output_polynomial(params, x, 0) for x in xsteps], c="tab:blue", zorder=-11)
            ax1.errorbar([ yoda_inputs_wcuts["MyOutput_HHBBTT_MCGen_14TeV_000459_FTTT.yoda.gz"]["cgghh"],
                           yoda_inputs_wcuts["MyOutput_HHBBTT_MCGen_14TeV_000044_FTTT.yoda.gz"]["cgghh"], 
                           yoda_inputs_wcuts["MyOutput_HHBBTT_MCGen_14TeV_000045_FTTT.yoda.gz"]["cgghh"], 
                           yoda_inputs_wcuts["MyOutput_HHBBTT_MCGen_14TeV_000046_FTTT.yoda.gz"]["cgghh"] ],
                         [p["xsec_relative"] for p in [data_wcuts[0], data_wcuts[1], data_wcuts[2], data_wcuts[3]]] , 
                         yerr=[errs_wcuts[0], errs_wcuts[1], errs_wcuts[2], errs_wcuts[3]],
                         fmt='^', markerfacecolor='none', markeredgecolor="black",ecolor="black")  # , label="w/ cuts" , markeredgewidth=1.5, markersize=6
            ax1.plot(xsteps, [output_polynomial(params_wcuts, x, 0) for x in xsteps], c="tab:orange", zorder=-10)
            ax1.set_xlabel(r"$c_{ggHH}$")
            ax1.set_ylabel(r"$(\frac{d\sigma_{\mathrm{BSM}}}{d\Omega}-\frac{d\sigma_\mathrm{SM}}{d\Omega})/\frac{d\sigma_\mathrm{SM}}{d\Omega}$")
            # ax1.legend()

            ax2.errorbar([ yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"]["ctthh"],
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000047_TTTF.yoda.gz"]["ctthh"], 
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000048_TTTF.yoda.gz"]["ctthh"], 
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000049_TTTF.yoda.gz"]["ctthh"] ],
                         [p["xsec_relative"] for p in [data[0], data[4], data[5], data[6]]], 
                         yerr=[errs[0], errs[4], errs[5], errs[6]],
                         fmt='s', markerfacecolor='none', markeredgecolor="black",ecolor="black")  # , label="w/o cuts" , markeredgewidth=1.5, markersize=6
            ax2.plot(xsteps, [output_polynomial(params, 0, x) for x in xsteps], c="tab:blue", zorder=-11)
            ax2.errorbar([ yoda_inputs_wcuts["MyOutput_HHBBTT_MCGen_14TeV_000459_FTTT.yoda.gz"]["ctthh"],
                           yoda_inputs_wcuts["MyOutput_HHBBTT_MCGen_14TeV_000047_FTTT.yoda.gz"]["ctthh"], 
                           yoda_inputs_wcuts["MyOutput_HHBBTT_MCGen_14TeV_000048_FTTT.yoda.gz"]["ctthh"], 
                           yoda_inputs_wcuts["MyOutput_HHBBTT_MCGen_14TeV_000049_FTTT.yoda.gz"]["ctthh"] ],
                         [p["xsec_relative"] for p in [data_wcuts[0], data_wcuts[4], data_wcuts[5], data_wcuts[6]]], 
                         yerr=[errs_wcuts[0], errs_wcuts[4], errs_wcuts[5], errs_wcuts[6]],
                         fmt='^', markerfacecolor='none', markeredgecolor="black",ecolor="black")  # , label="w/ cuts" , markeredgewidth=1.5, markersize=6
            ax2.plot(xsteps, [output_polynomial(params_wcuts, 0, x) for x in xsteps], c="tab:orange", zorder=-10)
            ax2.set_xlabel(r"$c_{ttHH}$")
            # ax2.legend()

            xsteps = np.linspace(-0.3, 0.3)

            ax3.errorbar([ 0, 0.25, -0.25 ],
                         [p["xsec_relative"] for p in [data[1], data[7], data[8]]], 
                         yerr=[errs[1], errs[7], errs[8]],
                         fmt='s', markerfacecolor='none', markeredgecolor="black",ecolor="black", label="MC samples,\nw/o cuts")  # , markeredgewidth=1.5, markersize=6
            ax3.plot(xsteps, [output_polynomial_z(params, z) for z in xsteps], c="tab:blue", label="Fit, w/o cuts", zorder=-11)

            ax3.errorbar([ 0, 0.25, -0.25 ],
                         [p["xsec_relative"] for p in [data_wcuts[1], data_wcuts[7], data_wcuts[8]]], 
                         yerr=[errs_wcuts[1], errs_wcuts[7], errs_wcuts[8]],
                         fmt='^', markerfacecolor='none', markeredgecolor="black",ecolor="black", label="MC samples,\nw/ cuts")  # , markeredgewidth=1.5, markersize=6
            ax3.plot(xsteps, [output_polynomial_z(params_wcuts, z) for z in xsteps], c="tab:orange", label="Fit, w/ cuts", zorder=-10)
            ax3.set_xlabel(r"$c_{ggHH}c_{cttHH}|_{c_{ggHH}=0.5}$")


            # ----------------------------------
            # annotations
            # ----------------------------------

            ax2.text( 0.30, 0.94,                  # position (x, y) in axes fraction coordinates
                    r"$m_{HH}$" + "\n" +
                    r"$p_{\mathrm{T},HH}$" + "\n" +
                    r"$|\cos\theta^*|$",
                    transform=ax2.transAxes,     # interpret coordinates as relative to axes
                    ha='right', va='top',        # align to top-right corner
                    in_layout=False
                    )
            ax2.text( 0.30, 0.94,                  # position (x, y) in axes fraction coordinates
                    f"$= [{int(SM_bin.xMin())},{int(SM_bin.xMax())})$ [GeV]\n"
                    f"$= [{int(SM_bin.yMin()) if SM_bin.yMin() else SM_bin.yMin()},{int(SM_bin.yMax())})$ [GeV]\n"
                    f"$= [{SM_bin.zMin()},{SM_bin.zMax()})$",
                    transform=ax2.transAxes,     # interpret coordinates as relative to axes
                    ha='left', va='top',        # align to top-right corner
                    in_layout=False
                    )

            # ----------------------------------
            # atlasify the plot layout
            # ----------------------------------

            atlasify(False, axes=ax1, subtext="Simulation", sub_font_size=16, offset=6)  # , indent=8, offset=5
            atlasify(False, axes=ax2)
            atlasify(False, axes=ax3)
            ax1.tick_params(which='major', right=False)
            ax2.tick_params(which='major', left=False, right=False, labelleft=False)
            ax3.tick_params(which='major', left=False)
            ax1.tick_params(which='minor', left=True, right=False)
            ax2.tick_params(which='minor', left=False, right=False)
            ax3.tick_params(which='minor', left=False, right=True)

            ax1.spines.right.set_linewidth(1.5)
            ax1.spines.right.set_color("lightgray")
            ax1.spines.right.set_zorder(1)
            
            ax2.spines.right.set_linewidth(1.5)
            ax2.spines.right.set_color("lightgray")
            ax2.spines.right.set_zorder(1)
            ax2.spines.left.set_linewidth(1.5)
            ax2.spines.left.set_color("lightgray")
            ax2.spines.left.set_zorder(1)
            # print(dir(ax2.spines.left))
            # print("set_zorder",ax1.spines.top.get_zorder(),ax2.spines.left.get_zorder(),ax3.spines.left.get_zorder())
            # raise ValueError("take a brake")
            ax3.spines.left.set_linewidth(1.5)
            ax3.spines.left.set_color("lightgray")
            ax3.spines.left.set_zorder(1)

            def clip_axis(ax, fraction, left=False, right=False):
                l, r = ax.get_xlim()
                l = l + (r-l)*fraction/2 if  left else l
                r = r - (r-l)*fraction/2 if right else r
                ax.spines.bottom.set_bounds(l, r)
                ax.spines.top.set_bounds(l, r)

            clip_axis(ax1, 0.035, right=True)
            clip_axis(ax2, 0.035, True, True)
            clip_axis(ax3, 0.035, True)

            def adjust_scale(ax, fraction):
                l, u = ax.get_ylim()
                u = l + (u-l)*fraction
                ax.set_ylim((l,u))

            adjust_scale(ax1, 0.58)

            # ---------------------------------
            # save the figure
            # ---------------------------------

            # fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_SM_ref/bin_{total_bins:03.0f}{last_bin['bin_nr_correction']}.pdf", bbox_inches="tight", pad_inches=0.05)
            plt.close()

        break # out of the loop trying to perform the fit with incerasing tolerance

    last_bin = {"sigma_SM" : 0, "sigma_SM_wcuts" : 0, "sigma_SM_relErr" : 0, "sigma_SM_wcuts_relErr" : 0, "sigma_c" : 0, "sigma_c_wcuts" : 0, "bin_nr_correction" : "", "xMid" : "", "yMid" : "", "zMid" : ""}
    for fname_wcuts in yoda_inputs_wcuts.keys():
        last_bin[fname_wcuts] = { n : 0 for n in ["sigma_c", "sigma_c_wcuts", "sigma_c_relErr", "sigma_c_wcuts_relErr"]}

    # check if no entries remained in last_bin
    check = []
    for v in last_bin.values():
        if not isinstance(v,dict):
            check.append(v)
        else:
            for v1 in v.values():
                check.append(v1)
    if np.array(check, dtype=bool).any(): 
        raise ValueError("The 'last_bin' dictionary should be empty at this point")

    if not succeeded:
        failed_all += 1

    # raise IndexError("take a breake :)")

# -------------------------------
# Goodness of fit plots
# -------------------------------

hoehe = 8

vmin = p_vals.min()
vmax = p_vals.max()
import atlas_mpl_style
# iterate through cosThetaStar bins
for h_num, h2 in enumerate(p_vals, 1):
    fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])

    # XMin=250.
    # XMax=2000.
    # YMin=1.
    # YMax=4000.
    # ax1.set_xscale("log")
    # ax1.set_yscale("log")
    
    mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1, vmin = vmin, vmax = vmax)

    ax1.set_xlim((250,2000))
    ax1.set_ylim((1,500))
    ax1.set_aspect("auto")
    ax1.set_xlabel(r"$m_{HH}$ [GeV]")
    ax1.set_ylabel(r"$p^T_{HH}$ [GeV]")
    cbar.set_label(r"p-value per bin")
    ax1.set_title("this histo does not really tell anything,\nas the uncertainties are correlated")
    plt.tight_layout()
    
    # fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_SM_ref/hist_{h_num}.pdf", pad_inches=0)
    plt.close()


histo1d, *_ = plt.hist(p_vals.flatten(), [i/40 for i in range(41)])

print('histo1d:',histo1d)

fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
atlas_mpl_style.plot.plot_1d(r"p-values", np.array([i/40 for i in range(41)]), histo1d)
ax1.set_aspect("auto")
ax1.set_title("this histo does not really tell anything,\nas the uncertainties are correlated")
ax1.legend()

# fig.savefig("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_SM_ref/hist.pdf", pad_inches=0)
plt.close()


# -------------------------------
# Discrapance w/ vs w/o cuts, overview plots
# -------------------------------

# param_list
# param_wcuts_list

histo_entries = (param_wcuts_list - param_list)/param_list

# vmin_quadratic = min(quadratic_entries_tthh.min(), quadratic_entries_gghh.min())
# vmax_quadratic = max(quadratic_entries_tthh.max(), quadratic_entries_gghh.max())
# vmin_lin = np.array([linear_entries_tthh, linear_entries_gghh]).min()
# vmax_lin = np.array([linear_entries_tthh, linear_entries_gghh]).max()
# print("vmin, vmax (lin): ", vmin_lin, vmax_lin)
vmin_quadratic_ggHH = -0.25
vmax_quadratic_ggHH = 0.25
vmin_quadratic_ttHH = -0.2
vmax_quadratic_ttHH = 0.2
vmin_lin_ggHH = -0.8
vmax_lin_ggHH = 0.8
vmin_lin_ttHH = -0.6
vmax_lin_ttHH = 0.6


# iterate through cosThetaStar bins
for h_num, cos_slice in enumerate(histo_entries, 1):
    # "[1, cgghh**2, ctthh**2, ctthh*cgghh, ctthh, cgghh]"
    #  [0,        1,        2,           3,     4,     5]
    #  ... = cos_slice[allInX,allInY,indexInParams]
    quadratic_entries_gghh = cos_slice[:,:,1]
    linear_entries_gghh = cos_slice[:,:,5]
    quadratic_entries_tthh = cos_slice[:,:,2]
    linear_entries_tthh = cos_slice[:,:,4]



    for h2, h2_name in zip([quadratic_entries_gghh, quadratic_entries_tthh ],
                           ["quadratic_ggHH", "quadratic_ttHH"]):
        i = 2 if h2_name[-4:] == "ggHH" else 3
        
        fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
        mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1, cmap="coolwarm",
                                                  vmin = vmin_quadratic_ggHH if h2_name[-4:] == "ggHH" else vmin_quadratic_ttHH,
                                                  vmax = vmax_quadratic_ggHH if h2_name[-4:] == "ggHH" else vmax_quadratic_ttHH)

        ax1.set_xlim((250,2000))
        ax1.set_ylim((1,500))
        ax1.set_xscale('log')
        ax1.set_aspect("auto")
        ax1.set_xlabel(r"$m_{HH}$ [GeV]")
        ax1.set_ylabel(r"$p_{\mathrm{T},HH}$ [GeV]")
        # cbar.set_label(r"$A^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"$(A_\mathrm{w/ ~cuts} - A_\mathrm{w/o ~cuts}) / A_\mathrm{w/o ~cuts}~|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"relative difference of fit results $|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        cbar.set_label(r"$(A^\mathrm{w/}_{"f"{i}"r"} - A^\mathrm{w/o}_{"f"{i}"r"}) / A^\mathrm{w/o}_{"f"{i}"r"}$")
        plt.tight_layout()
        
        fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_SM_ref/hist_parab_diffs_{h2_name}_cosBin{h_num}.pdf", pad_inches=-1)
        plt.close()

    for h2, h2_name in zip([linear_entries_gghh, linear_entries_tthh ],
                           ["linear_ggHH", "linear_ttHH"]):
    
        fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
        mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1, cmap="coolwarm",
                                                  vmin = vmin_lin_ggHH if h2_name[-4:] == "ggHH" else vmin_lin_ttHH,
                                                  vmax = vmax_lin_ggHH if h2_name[-4:] == "ggHH" else vmax_lin_ttHH)
        i = 6 if h2_name[-4:] == "ggHH" else 5

        ax1.set_xlim((250,2000))
        ax1.set_ylim((1,500))
        ax1.set_xscale('log')
        ax1.set_aspect("auto")
        ax1.set_xlabel(r"$m_{HH}$ [GeV]")
        ax1.set_ylabel(r"$p_{\mathrm{T},HH}$ [GeV]")
        # cbar.set_label(r"$A^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"$(A_\mathrm{w/ ~cuts} - A_\mathrm{w/o ~cuts}) / A_\mathrm{w/o ~cuts}~|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"relative difference of fit results $|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        cbar.set_label(r"$(A^\mathrm{w/}_{"f"{i}"r"} - A^\mathrm{w/o}_{"f"{i}"r"}) / A^\mathrm{w/o}_{"f"{i}"r"}$")
        plt.tight_layout()
        
        fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_SM_ref/hist_parab_diffs_{h2_name}_cosBin{h_num}.pdf", pad_inches=-1)
        plt.close()


# -------------------------------
# Combine all plot pdfs into one
# -------------------------------
from os import walk
from os.path import join

pdffiles = []
for (dirpath, dirnames, filenames) in walk("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_SM_ref/"):
    pdffiles.extend([join(dirpath, f) for f in filenames if f[-4:] == ".pdf" and f != "merged.pdf"])
    break


import fitz

result = fitz.open()
pdffiles.sort()

for pdf in pdffiles:
    with fitz.open(pdf) as mfile:
        result.insert_pdf(mfile)
    
result.save("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_SM_ref/merged.pdf")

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
print(f"Bad attempts that took more than one try: {late_success}, total: {len(late_success)}")
print(f"Bad attempts that succeeded in last try: {latest_success}")
print(f"Other special bins: {special_bins}")
