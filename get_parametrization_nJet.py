import yoda
import numpy as np
from efttools.utils.Parametrization import Parametrization
import matplotlib.pyplot as plt
from matplotlib import cm
import json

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
histoNames = [f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={ID}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:REWEIGHTINGVARS=3D_EFT_14TeV:TRUEBH=TRUE/_3D__m_HH__pT_HH__n_Jet" for ID in IDS]

all_hists = {}
for fname, histoName in zip(yoda_inputs.keys(), histoNames):
    ao = yoda.read(fname, patterns=".*_3D__m_HH__pT_HH__n_Jet.*")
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

# collect_midpoints = [()]
late_success = []
latest_success = []
special_bins = []
results = []

last_bin = {"bin_nr_correction" : "", "xMid" : "", "yMid" : "", "zMid" : "", "xMin" : [], "yMin" : [], "zMin" : [], "xMax" : [], "yMax" : [], "zMax" : []}
for fname in yoda_inputs.keys():
    last_bin[fname] = { n : 0 for n in ["sigma", "err"]}

p_vals = np.empty( (len(SM_histogram.zMids()), 
                    len(SM_histogram.xMids()), 
                    len(SM_histogram.yMids())) )
x = lambda i: i  %  len(SM_histogram.xMids())
y = lambda i: i // len(SM_histogram.xMids())  % len(SM_histogram.yMids())
z = lambda i: i // (len(SM_histogram.yMids()) * len(SM_histogram.xMids()))  % len(SM_histogram.zMids())

# Get the parametrization for each bin
for bin_num, SM_bin in enumerate(SM_histogram.bins()):
    total_bins+=1
    
    # Build dataset for each bin 
    # {"wilson_data": {"cgghh":  0.0, "ctthh":  0.0}, "xsec_relative": sigma}
    # the key "xsec_relative" is not exactly telling the right thing here, but is for simplicity not changed in the Parametrization.py tool
    data = []
    errs = []

    error_occured = False
    for fname, coeffs in yoda_inputs.items():
        Bin = all_hists[fname]._bin(SM_bin.index())
        sigma = Bin.val() + last_bin[fname]["sigma"]
        try:
            err = np.sqrt( np.abs(Bin.err("stats")[-1])**2 + last_bin[fname]["err"]**2 )
        except yoda.RangeError as e:
            # if e == "Error map has no such key: stats":
            print(f"the error was: '{e}' , type: {type(e)}")
            if not error_occured:
                last_bin["bin_nr_correction"] += f"+{total_bins:03.0f}"
                last_bin["xMid"] += f" & {SM_bin.xMid()}"
                last_bin["yMid"] += f" & {SM_bin.yMid()}"
                last_bin["zMid"] += f" & {SM_bin.zMid()}"
                last_bin["xMin"].append(SM_bin.xMin())
                last_bin["yMin"].append(SM_bin.yMin())
                last_bin["zMin"].append(SM_bin.zMin())
                last_bin["xMax"].append(SM_bin.xMax())
                last_bin["yMax"].append(SM_bin.yMax())
                last_bin["zMax"].append(SM_bin.zMax())
            error_occured = True
            continue

        last_bin[fname]["sigma"] = sigma
        last_bin[fname]["err"] = err

        print("Bin error: ", err)  # , Bin.err("stats")
        entry = {"wilson_data": coeffs, "xsec_relative": sigma}
        data.append(entry)
        errs.append(err)
        # if err > 0.6:
        #     special_bins.append(total_bins)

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
            param, p_val = Parametrization.from_orders(data, orders=None, operator_names=operator_names, tolerance=tol, data_errs=errs, polynomial=polynomial, legend=legend)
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
        # tex_str = Parametrization.to_tex_string(param)
        # if "Bin (400.0,170.0,0.875)" == f"Bin ({SM_bin.xMid()},{SM_bin.yMid()},{SM_bin.zMid()})":
        #     print("total bins:: ", total_bins)
        print(f"Bin ({SM_bin.xMid()},{SM_bin.yMid()},{SM_bin.zMid()}) succeeded at tol={tol}")
        print(f"  Poly:  {poly_str}\n")
        # print(f"  LaTeX: {tex_str}")

        params = [coeff for (operator_content, coeff) in param]

        # write results to Json file
        # [
        #     {
        #         "PtHH_bin":[
        #             0.0,
        #             20.0
        #         ],
        #         "NJet_bin":[
        #             0.0,
        #             0.25
        #         ],
        #         "mhh_bin":[
        #             250.0,
        #             270.0
        #         ],
        #         "A_coefficients":[
        #             0.000109922,
        #             0.0003763053,
        #             0.0000085579
        #         ]
        #     },
        # ]
        last_bin["xMin"].append(SM_bin.xMin())
        last_bin["yMin"].append(SM_bin.yMin())
        last_bin["zMin"].append(SM_bin.zMin())
        last_bin["xMax"].append(SM_bin.xMax())
        last_bin["yMax"].append(SM_bin.yMax())
        last_bin["zMax"].append(SM_bin.zMax())
        v_xMin = np.array(last_bin["xMin"])
        v_yMin = np.array(last_bin["yMin"])
        v_zMin = np.array(last_bin["zMin"])
        v_xMax = np.array(last_bin["xMax"])
        v_yMax = np.array(last_bin["yMax"])
        v_zMax = np.array(last_bin["zMax"])
        for l in [v_xMin, v_yMin, v_zMin, v_xMax, v_yMax, v_zMax]:
            for i in range(len(l)-1):
                if l[i] > l[i+1]:
                    raise ValueError("The bins are not ordered correctly")
                
        if len(v_xMin) == 1 and last_bin["bin_nr_correction"]: raise ValueError("something went terribly wrong")

        json_bin = { "PtHH_bin":         [v_yMin.min(), v_yMax.max()] ,
                     "NJet_bin":         [v_zMin.min(), v_zMax.max()] ,
                     "mhh_bin":          [v_xMin.min(), v_xMax.max()] , 
                     "A_coefficients":   params
                   }
        results.append(json_bin)

        # store chi2 value
        p_vals[z(bin_num)][x(bin_num)][y(bin_num)] = p_val


        # plot the results
        if total_bins in [2, 4, 6, 23, 58, 102, 219, 481, 649, 675, 797] or last_bin["bin_nr_correction"] or total_bins in [5, 16, 28,  249, 255, 269, 303, 307, 311, 312, 331, 347, 360, 384, 409, 425, 454, 458, 461, 476, 486, 489, 528, 550, 607, 612, 654, 671, 684, 696, 706, 772, 792, 816, 827, 838, 855]:
            xsteps = np.linspace(-0.7, 1.2)
            
            breite=22
            hoehe=12
            fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=[breite/2.54, hoehe/2.54], sharey=True, layout='constrained')
            # fig.subplots_adjust(hspace=0)
            correction_xMid = last_bin['xMid'] # if (last_bin['xMid']!=' & '+str(SM_bin.xMid())) else ""
            correction_yMid = last_bin['yMid'] # if (last_bin['yMid']!=' & '+str(SM_bin.yMid())) else ""
            correction_zMid = last_bin['zMid'] # if (last_bin['zMid']!=' & '+str(SM_bin.zMid())) else ""
            fig.suptitle(r"Bin ($m_{HH}^\mathrm{mid}$ = "+f"{SM_bin.xMid()}{correction_xMid}"+r", $pT_{HH}^\mathrm{mid}$ = "+f"{SM_bin.yMid()}{correction_yMid}"+r", $N_\mathrm{Jet}^\mathrm{mid}$ = "+f"{SM_bin.zMid()}{correction_zMid}"+r")")

            ax1.errorbar([ yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"]["cgghh"],
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz"]["cgghh"], 
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz"]["cgghh"], 
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000046_TTTF.yoda.gz"]["cgghh"] ],
                         [p["xsec_relative"] for p in [data[0], data[1], data[2], data[3]]] , 
                         yerr=[errs[0], errs[1], errs[2], errs[3]], fmt=".")
            ax1.plot(xsteps, [output_polynomial(params, x, 0) for x in xsteps])
            ax1.set_xlabel(r"$c_\mathrm{ggHH}$")
            ax1.set_ylabel(r"x-sec")

            ax2.errorbar([ yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"]["ctthh"],
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000047_TTTF.yoda.gz"]["ctthh"], 
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000048_TTTF.yoda.gz"]["ctthh"], 
                           yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000049_TTTF.yoda.gz"]["ctthh"] ],
                         [p["xsec_relative"] for p in [data[0], data[4], data[5], data[6]]], 
                         yerr=[errs[0], errs[4], errs[5], errs[6]], fmt=".")
            ax2.plot(xsteps, [output_polynomial(params, 0, x) for x in xsteps])
            ax2.set_xlabel(r"$c_\mathrm{ttHH}$")

            xsteps = np.linspace(-0.3, 0.3)
            ax3.errorbar([ 0, 0.25, -0.25 ],
                         [p["xsec_relative"] for p in [data[1], data[7], data[8]]], 
                         yerr=[errs[1], errs[7], errs[8]], fmt=".")
            ax3.plot(xsteps, [output_polynomial_z(params, z) for z in xsteps])
            ax3.set_xlabel(r"$c_\mathrm{ggHH}*c_\mathrm{cttHH}|_{c_\mathrm{ggHH}=0.5}$")
            fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_nJet/bin_{total_bins:03.0f}{last_bin['bin_nr_correction']}.pdf")

            # 3D plot
            X = np.linspace(-0.7, 1.2)
            Y = np.linspace(-0.7, 1.2)
            X, Y = np.meshgrid(X, Y)
            Z = output_polynomial(params, X, Y)

            # Plot the surface
            fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
            fig.suptitle(r"Bin ($m_{HH}^\mathrm{mid}$ = "+f"{SM_bin.xMid()}"+r", $pT_{HH}^\mathrm{mid}$ = "+f"{SM_bin.yMid()}"+r", $N_\mathrm{Jet}^\mathrm{mid}$ = "+f"{SM_bin.zMid()}"+r")")
            ax.set_xlabel(r"$c_\mathrm{ggHH}$")
            ax.set_ylabel(r"$c_\mathrm{ttHH}$")
            ax.set_zlabel(r"x-sec")
            ax.view_init(elev=70, azim=-50, roll=0)

            z_data = [p["xsec_relative"] for p in [data[0], data[1], data[2], data[3] , data[4], data[5], data[6], data[7], data[8]]]
            ax.set_zlim3d(-3, round(np.max(z_data))+round(np.max(z_data)*.2))

            ax.plot_surface(X, Y, Z, vmin=Z.min() * 2)  # , cmap=cm.Blues
            ax.errorbar(
                    [ yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"]["cgghh"],
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz"]["cgghh"], 
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz"]["cgghh"], 
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000046_TTTF.yoda.gz"]["cgghh"],
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000047_TTTF.yoda.gz"]["cgghh"], 
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000048_TTTF.yoda.gz"]["cgghh"], 
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000049_TTTF.yoda.gz"]["cgghh"],
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000091_TTTF.yoda.gz"]["cgghh"],
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000093_TTTF.yoda.gz"]["cgghh"]
                    ],
                    [ yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"]["ctthh"],
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz"]["ctthh"], 
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz"]["ctthh"], 
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000046_TTTF.yoda.gz"]["ctthh"],
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000047_TTTF.yoda.gz"]["ctthh"], 
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000048_TTTF.yoda.gz"]["ctthh"], 
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000049_TTTF.yoda.gz"]["ctthh"],
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000091_TTTF.yoda.gz"]["ctthh"],
                      yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000093_TTTF.yoda.gz"]["ctthh"]
                    ],
                    z_data,
                    zerr=[errs[0], errs[1], errs[2], errs[3], errs[4], errs[5], errs[6], errs[7], errs[8]], fmt=".", color="black")
            # ax.set(xticklabels=[],
            #        yticklabels=[],
            #        zticklabels=[])

            fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_nJet/bin_{total_bins:03.0f}{last_bin['bin_nr_correction']}_3D.pdf")

        break

    last_bin = {"bin_nr_correction" : "", "xMid" : "", "yMid" : "", "zMid" : "", "xMin" : [], "yMin" : [], "zMin" : [], "xMax" : [], "yMax" : [], "zMax" : []}
    for fname in yoda_inputs.keys():
        last_bin[fname] = { n : 0 for n in ["sigma", "err"]}

    # check if no entries remained in last_bin
    check = []
    for v in last_bin.values():
        if not isinstance(v,dict) and not isinstance(v,list):
            check.append(v)
        elif isinstance(v,list):
            check.append(len(v))
        else:
            for v1 in v.values():
                check.append(v1)
    if np.array(check, dtype=bool).any(): 
        raise ValueError("The 'last_bin' dictionary should be empty at this point")

    if not succeeded:
        failed_all += 1

    # raise IndexError("take a breake :)")

vmin = p_vals.min()
vmax = p_vals.max()
import atlas_mpl_style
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
    # ax1.set_title(r"$\chi^2/\mathrm{ndf}$ per bin")
    plt.tight_layout()
    
    fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_nJet/hist_{h_num}.pdf")
    plt.close()


histo1d, *_ = plt.hist(p_vals.flatten(), [i/40 for i in range(41)])

print('histo1d:',histo1d)

fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
atlas_mpl_style.plot.plot_1d(r"p-values", np.array([i/40 for i in range(41)]), histo1d)
ax1.set_aspect("auto")
ax1.legend()

fig.savefig("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_nJet/hist.pdf")


# -------------------------------
# Combine all plot pdfs into one
# -------------------------------
from os import walk
from os.path import join

pdffiles = []
for (dirpath, dirnames, filenames) in walk("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_nJet/"):
    pdffiles.extend([join(dirpath, f) for f in filenames if f[-4:] == ".pdf" and f != "merged.pdf" and f[-6:] != "3D.pdf"])
    break


import fitz

result = fitz.open()
pdffiles.sort()

for pdf in pdffiles:
    with fitz.open(pdf) as mfile:
        result.insert_pdf(mfile)
    
result.save("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_nJet/merged.pdf")




# -------------------------------
# Store results to ACoefs.json for the klambdareweighttool
# -------------------------------
with open("/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_14TeV_nJet/ACoefs/HEFT/HLLHC/ACoefs.json", "w") as f:
    json.dump(results, f, indent = 4)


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
print(f"Bad attempts that took more than one try: {late_success}")
print(f"Bad attempts that succeeded in last try: {latest_success}")
print(f"Other special bins: {special_bins}")
