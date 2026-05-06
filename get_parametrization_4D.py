import yoda
import numpy as np
from my_efttools.Parametrization import Parametrization
import matplotlib.pyplot as plt
from matplotlib import cm
import atlasify as atl
from atlasify import atlasify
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


class WilsonDataset:
    COEFF_MAP = {
        "MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh":  0.0},
        "MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz": {"cgghh":  0.5, "ctthh":  0.0},
        "MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz": {"cgghh":  1.0, "ctthh":  0.0},
        "MyOutput_HHBBTT_MCGen_14TeV_000046_TTTF.yoda.gz": {"cgghh": -0.5, "ctthh":  0.0},
        "MyOutput_HHBBTT_MCGen_14TeV_000047_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh":  0.5},
        "MyOutput_HHBBTT_MCGen_14TeV_000048_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh":  1.0},
        "MyOutput_HHBBTT_MCGen_14TeV_000049_TTTF.yoda.gz": {"cgghh":  0.0, "ctthh": -0.5},
        "MyOutput_HHBBTT_MCGen_14TeV_000091_TTTF.yoda.gz": {"cgghh":  0.5, "ctthh":  0.5},
        "MyOutput_HHBBTT_MCGen_14TeV_000093_TTTF.yoda.gz": {"cgghh":  0.5, "ctthh": -0.5},
    }

    def __init__(self):
        self._available = set(self.COEFF_MAP.keys())

    def unavailable(self, coeff):
        if coeff not in self._available:
            raise ValueError(f"{coeff} ist nicht (mehr) verfügbar oder unbekannt.")

        self._available.remove(coeff)
        print(f"Nicht verfügbar: {coeff}")
        self._check_fit_possible()

    def _check_fit_possible(self):
        points = [self.COEFF_MAP[k] for k in self._available]

        cgghh_vals = {p["cgghh"] for p in points}
        ctthh_vals = {p["ctthh"] for p in points}

        # Bedingung 1: mindestens 3 verschiedene Werte
        if len(cgghh_vals) < 3:
            raise RuntimeError("Fit nicht möglich: zu wenige verschiedene cgghh-Werte")

        if len(ctthh_vals) < 3:
            raise RuntimeError("Fit nicht möglich: zu wenige verschiedene ctthh-Werte")

        # Bedingung 2: mindestens einen Punkt, bei denen BEIDE Parameter variieren
        mixed_points = [
            p for p in points
            if p["cgghh"] != 0.0 and p["ctthh"] != 0.0
        ]

        if len(mixed_points) < 1:
            raise RuntimeError("Fit nicht möglich: zu wenige Kreuzterme")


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
histoNames_bin1 = [f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={ID}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:REWEIGHTINGVARS=3D_EFT_14TeV:TRUEBH=TRUE/_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__bin1" for ID in IDS]
histoNames_bin2 = [f"/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR={ID}:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:REWEIGHTINGVARS=3D_EFT_14TeV:TRUEBH=TRUE/_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__bin2" for ID in IDS]

all_hists = {}
for fname, (histoName_bin1, histoName_bin2) in zip(yoda_inputs.keys(), zip(histoNames_bin1, histoNames_bin2)):
    ao = yoda.read(fname, patterns=".*_3D__m_HH__pT_HH__cos_theta_star__HT_Jets.*")
    all_hists[fname+"_bin1"] = ao[histoName_bin1]  # ao[histoName] returns the histogram, for nominal weights
    all_hists[fname+"_bin2"] = ao[histoName_bin2]  # ao[histoName] returns the histogram, for nominal weights
    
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
# Rebin
# -------------------------------
rebinning = {"bin1": {"x" : [250., 270., 290., 310., 330., 350., 370., 390., 410., 430., 450., 490., 530., 570., 610., 650., 700., 750., 800., 850., 900., 1000., 1200., 1400., 8000.],
                      "y" : [],
                      "z" : [] },
             "bin2": {"x" : [],
                      "y" : [0., 4000.],
                      "z" : [0., 1.0] } }
for key, h in all_hists.items():
    for HT_bin in ["bin1", "bin2"]:
        if key[-4:] == HT_bin:
            if rebinning[HT_bin]["x"]:
                h.rebinX(rebinning[HT_bin]["x"])
            if rebinning[HT_bin]["y"]:
                h.rebinY(rebinning[HT_bin]["y"])
            if rebinning[HT_bin]["z"]:
                h.rebinZ(rebinning[HT_bin]["z"])
    # elif key[-4:] == "bin2":
        # h.rebinX([250., 1000., 1200., 1400., 1800., 8000.])
        # h.rebinY([0., 420., 4000.])
        # h.rebinZ([0., 0.5, 1.0])

# -------------------------------
# Loop over bins and fit
# -------------------------------
late_success = []
latest_success = []
special_bins = []
results = []
p_vals = []

for HT_bin in ["bin1", "bin2"]:
    SM_histogram = all_hists["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz_"+HT_bin]

    # Get the parametrization for each bin
    for SM_bin in SM_histogram.bins():
        total_bins+=1
        
        # Build dataset for each bin 
        # {"wilson_data": {"cgghh":  0.0, "ctthh":  0.0}, "xsec_relative": sigma}
        # the key "xsec_relative" is not exactly telling the right thing here, but is for simplicity not changed in the Parametrization.py tool
        data = []
        errs = []

        ds = WilsonDataset()
        for fname, coeffs in yoda_inputs.items():
            Bin = all_hists[fname+f"_{HT_bin}"]._bin(SM_bin.index())
            sigma = Bin.val()
            try:
                err = np.abs(Bin.err("stats")[-1])
            except yoda.RangeError as e:
                print(f"A known error occured: '{e}', type: {type(e)}, bin: (xmid: {SM_bin.xMid()}, ymid: {SM_bin.yMid()}, zmid: {SM_bin.zMid()}, HT: {HT_bin}), skip to next datapoint")
                # if the same bin is empty in more than one histogram, WilsonDataset tracks whether the fit can still be performed
                ds.unavailable(fname)
                continue
            # print("Bin error: ", err)  # , Bin.err("stats")
            entry = {"wilson_data": coeffs, "xsec_relative": sigma}
            data.append(entry)
            errs.append(err)
            if err/sigma > 0.2:
                special_bins.append(total_bins)

        # print(f"Bin: HT: {HT_bin})\nX: ({SM_bin.xMin()}, {SM_bin.xMax()}), mid: {SM_bin.xMid()}  "
        #       f"Y: ({SM_bin.yMin()}, {SM_bin.yMax()}), mid: {SM_bin.yMid()}  "
        #       f"Z: ({SM_bin.zMin()}, {SM_bin.zMax()}), mid: {SM_bin.zMid()}\n\n")
        # continue



        # try tolerances in sequence
        succeeded = False
        attempts_per_bin = 0
        for tol in tolerances:
            attempted[tol] += 1
            attempts_per_bin += 1
            try:
                param, p_val, chi2red = Parametrization.from_polynomial(data, operator_names=operator_names, tolerance=tol, data_errs=errs, polynomial=polynomial, legend=legend)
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


            print(f"Bin ({SM_bin.xMid()},{SM_bin.yMid()},{SM_bin.zMid()},{HT_bin}) succeeded at tol={tol}")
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
            #         "CosThetaStar_bin":[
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

            HT_bounds = None
            if HT_bin == "bin1":
                HT_bounds = [0.   , 2200.]
            elif HT_bin == "bin2":
                HT_bounds = [2200., 10000.]
            
            json_bin = { "PtHH_bin":        [SM_bin.yMin(), SM_bin.yMax() if not rebinning[HT_bin]["y"] else rebinning[HT_bin]["y"][rebinning[HT_bin]["y"].index(SM_bin.yMin()) + 1]] ,
                        "CosThetaStar_bin": [SM_bin.zMin(), SM_bin.zMax() if not rebinning[HT_bin]["z"] else rebinning[HT_bin]["z"][rebinning[HT_bin]["z"].index(SM_bin.zMin()) + 1]] ,
                        "mhh_bin":          [SM_bin.xMin(), SM_bin.xMax() if not rebinning[HT_bin]["x"] else rebinning[HT_bin]["x"][rebinning[HT_bin]["x"].index(SM_bin.xMin()) + 1]] , 
                        "HTJets_bin":       HT_bounds  , 
                        "A_coefficients":   params
                        }
            results.append(json_bin)

            # store p-value
            p_vals.append(p_val)

            # can currently not plot bins where data is not completely filled
            try:
                data[8]
            except IndexError:
                break

            # plot the results  # chi2red < 0.1 or chi2red > 8 or 
            if total_bins in [2, 4, 6, 23, 58, 102, 219, 409, 481, 486, 649, 675, 797, 193, 409, 625, 745, 746, 841, 842, 843, 844]:  # or total_bins in [5, 16, 28,  249, 255, 269, 303, 307, 311, 312, 331, 347, 360, 384, 409, 425, 454, 458, 461, 476, 486, 489, 528, 550, 607, 612, 654, 671, 684, 696, 706, 772, 792, 816, 827, 838, 855]
                xsteps = np.linspace(-0.7, 1.2)
                
                breite=18
                hoehe=8
                fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=[breite/2.54, hoehe/2.54], sharey=True, layout='constrained')
                # fig.subplots_adjust(wspace=20) # not compatible with layout="constraind"
                fig.get_layout_engine().set(w_pad=0, wspace=0)
                atl.ATLAS = "Simulation"

                fig.suptitle(r"Bin ($m_{HH}^\mathrm{mid}$ = "+f"{SM_bin.xMid()}"+r", $pT_{HH}^\mathrm{mid}$ = "+f"{SM_bin.yMid()}"+r", $|\cos(\theta*)|^\mathrm{mid}$ = "+f"{SM_bin.zMid()}"+r"), $\chi^2/$"+"dof = "+f"{chi2red:.2f}")

                # def get_data_point(data, idx):
                #     '''doesn'n work this way, would need to know which index got lost'''
                #     try:
                #         return data[idx]
                #     except IndexError:
                #         return float('nan')

                ax1.errorbar([ yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"]["cgghh"],
                            yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz"]["cgghh"], 
                            yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz"]["cgghh"], 
                            yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000046_TTTF.yoda.gz"]["cgghh"] ],
                            [p["xsec_relative"] for p in [data[0], data[1], data[2], data[3]]] , 
                            yerr=[errs[0], errs[1], errs[2], errs[3]], fmt=".")
                ax1.plot(xsteps, [output_polynomial(params, x, 0) for x in xsteps])
                ax1.set_xlabel(r"$c_{ggHH}$")
                ax1.set_ylabel(r"$d\sigma/d\Omega$")

                ax2.errorbar([ yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz"]["ctthh"],
                            yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000047_TTTF.yoda.gz"]["ctthh"], 
                            yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000048_TTTF.yoda.gz"]["ctthh"], 
                            yoda_inputs["MyOutput_HHBBTT_MCGen_14TeV_000049_TTTF.yoda.gz"]["ctthh"] ],
                            [p["xsec_relative"] for p in [data[0], data[4], data[5], data[6]]], 
                            yerr=[errs[0], errs[4], errs[5], errs[6]], fmt=".")
                ax2.plot(xsteps, [output_polynomial(params, 0, x) for x in xsteps])
                ax2.set_xlabel(r"$c_{ttHH}$")

                xsteps = np.linspace(-0.3, 0.3)
                ax3.errorbar([ 0, 0.25, -0.25 ],
                            [p["xsec_relative"] for p in [data[1], data[7], data[8]]], 
                            yerr=[errs[1], errs[7], errs[8]], fmt=".", label="MC samples")
                ax3.plot(xsteps, [output_polynomial_z(params, z) for z in xsteps], label="Fit")
                ax3.set_xticks([ 0, 0.25, -0.25 ])
                ax3.set_xlabel(r"$c_{ggHH}c_{cttHH}|_{c_{ggHH}=0.5}$")


                # ----------------------------------
                # annotations
                # ----------------------------------

                ax2.text( 0.30, 0.94,                  # position (x, y) in axes fraction coordinates
                        r"$m_{HH}$" + "\n" +
                        r"$p_{\mathrm{T},HH}$" + "\n" +
                        r"$|\cos\theta^*|$" + "\n" +
                        r"$H_{\mathrm{T}}$",
                        transform=ax2.transAxes,     # interpret coordinates as relative to axes
                        ha='right', va='top',        # align to top-right corner
                        in_layout=False
                        )
                ax2.text( 0.30, 0.94,                  # position (x, y) in axes fraction coordinates
                        f"$= [{int(SM_bin.xMin())},{int(SM_bin.xMax())})$ [GeV]\n"
                        f"$= [{int(SM_bin.yMin()) if SM_bin.yMin() else SM_bin.yMin()},{int(SM_bin.yMax())})$ [GeV]\n"
                        f"$= [{SM_bin.zMin()},{SM_bin.zMax()})$\n"
                        f"$= [{HT_bounds[0]},{HT_bounds[-1]})$",
                        transform=ax2.transAxes,     # interpret coordinates as relative to axes
                        ha='left', va='top',        # align to top-right corner
                        in_layout=False
                        )
                ax3.text( 0.95, 0.78,                  # position (x, y) in axes fraction coordinates
                        r'$\chi^2/\mathrm{dof} = $'+f'{chi2red:.2f}',            # text content
                        transform=ax3.transAxes,     # interpret coordinates as relative to axes
                        ha='right', va='top',        # align to top-right corner
                        #   fontsize=10                  # adjust size as you like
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

                fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_4D/bin_{total_bins}.pdf", bbox_inches="tight", pad_inches=0.05)
                plt.close()

            break

        if not succeeded:
            failed_all += 1


# -------------------------------
# Goodness of fit plots
# -------------------------------

hoehe = 8

import atlas_mpl_style

histo1d, *_ = plt.hist(np.array(p_vals), [i/40 for i in range(41)])

print('histo1d:',histo1d)

fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
atlas_mpl_style.plot.plot_1d(r"p-values", np.array([i/40 for i in range(41)]), histo1d, color='#3f90da')
ax1.set_aspect("auto")
# ax1.legend()
ax1.set_xlabel(r"p-values", loc="right")
ax1.set_ylabel("count", loc="top")
atlasify(False, axes=ax1, enlarge=1)

fig.savefig("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_4D/hist.pdf", bbox_inches="tight", pad_inches=0.1)


# -------------------------------
# Combine all plot pdfs into one
# -------------------------------
from os import walk
from os.path import join

pdffiles = []
for (dirpath, dirnames, filenames) in walk("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_4D/"):
    pdffiles.extend([join(dirpath, f) for f in filenames if f[-4:] == ".pdf" and f != "merged.pdf" and f[-6:] != "3D.pdf"])
    break


import fitz

result = fitz.open()
pdffiles.sort()

for pdf in pdffiles:
    with fitz.open(pdf) as mfile:
        result.insert_pdf(mfile)
    
result.save("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_4D/merged.pdf")


# -------------------------------
# Store results to ACoefs.json for the klambdareweighttool
# -------------------------------
with open("/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_14TeV_4D/ACoefs/HEFT/HLLHC/ACoefs.json", "w") as f:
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
