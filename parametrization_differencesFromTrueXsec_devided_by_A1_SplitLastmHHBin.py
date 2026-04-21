import yoda
import numpy as np
import matplotlib.pyplot as plt
import atlasify as atl
from atlasify import atlasify
import atlas_mpl_style

from get_parametrization import param_list as param_list
from get_parametrization import SM_histogram
from get_parametrization_wcuts import param_list as param_wcuts_list

# -------------------------------
# Discrapance w/ vs w/o cuts, overview plots
# -------------------------------

# param_list
# param_wcuts_list

# histo_entries = (param_wcuts_list - param_list)/param_list
histo_entries = []

vmax_quadratic_ggHH = 0
vmax_quadratic_ttHH = 0
vmax_lin_ggHH = 0
vmax_lin_ttHH = 0
for h_num, (params_slice, params_slice_wcuts) in enumerate(zip(param_list, param_wcuts_list), 1):
    # "[1, cgghh**2, ctthh**2, ctthh*cgghh, ctthh, cgghh]"
    #  [0,        1,        2,           3,     4,     5]
    #  ... = params_slice[allInX,allInY,indexInParams]
    # w/o cuts
    constant_entries = params_slice[:,:,0]
    quadratic_entries_gghh_over_A1 = params_slice[:,:,1] / constant_entries
    linear_entries_gghh_over_A1 = params_slice[:,:,5] / constant_entries
    quadratic_entries_tthh_over_A1 = params_slice[:,:,2] / constant_entries
    linear_entries_tthh_over_A1 = params_slice[:,:,4] / constant_entries
    
    # w/ cuts
    constant_entries_wcuts = params_slice_wcuts[:,:,0]
    quadratic_entries_gghh_over_A1_wcuts = params_slice_wcuts[:,:,1] / constant_entries_wcuts
    linear_entries_gghh_over_A1_wcuts = params_slice_wcuts[:,:,5] / constant_entries_wcuts
    quadratic_entries_tthh_over_A1_wcuts = params_slice_wcuts[:,:,2] / constant_entries_wcuts
    linear_entries_tthh_over_A1_wcuts = params_slice_wcuts[:,:,4] / constant_entries_wcuts

    # (w/ - w/o) / (w/o) for quadratic_gghh, linear_gghh, quadratic_tthh, linear_tthh 
    entry = {
        "quadratic_gghh" : (quadratic_entries_gghh_over_A1_wcuts - quadratic_entries_gghh_over_A1) / quadratic_entries_gghh_over_A1,
        "linear_gghh" : (linear_entries_gghh_over_A1_wcuts - linear_entries_gghh_over_A1) / linear_entries_gghh_over_A1,
        "quadratic_tthh" : (quadratic_entries_tthh_over_A1_wcuts - quadratic_entries_tthh_over_A1) / quadratic_entries_tthh_over_A1,
        "linear_tthh" : (linear_entries_tthh_over_A1_wcuts - linear_entries_tthh_over_A1) / linear_entries_tthh_over_A1,
    }
    histo_entries.append(entry)

    vmax_quadratic_ggHH = max(vmax_quadratic_ggHH, np.percentile(entry["quadratic_gghh"], 99))
    vmax_lin_ggHH =       max(vmax_lin_ggHH,       np.percentile(entry["linear_gghh"], 99))
    vmax_quadratic_ttHH = max(vmax_quadratic_ttHH, np.percentile(entry["quadratic_tthh"], 99))
    vmax_lin_ttHH =       max(vmax_lin_ttHH,       np.percentile(entry["linear_tthh"], 99))

vmax_quadratic_ggHH = 0.25
vmin_quadratic_ggHH = -vmax_quadratic_ggHH
vmax_quadratic_ttHH = 0.25
vmin_quadratic_ttHH = -vmax_quadratic_ttHH
vmax_lin_ggHH = 0.8
vmin_lin_ggHH = -vmax_lin_ggHH
vmax_lin_ttHH = 0.6
vmin_lin_ttHH = -vmax_lin_ttHH

hoehe = 8

# iterate through cosThetaStar bins
for h_num, cos_slice in enumerate(histo_entries, 1):

    quadratic_gghh = cos_slice["quadratic_gghh"]
    linear_gghh = cos_slice["linear_gghh"]
    quadratic_tthh = cos_slice["quadratic_tthh"]
    linear_tthh = cos_slice["linear_tthh"]



    for h2, h2_name in zip([quadratic_gghh, quadratic_tthh ],
                           ["quadratic_ggHH", "quadratic_ttHH"]):
        i = 2 if h2_name[-4:] == "ggHH" else 3
        
        fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
        mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1, cmap="coolwarm",
                                                  vmin = vmin_quadratic_ggHH if h2_name[-4:] == "ggHH" else vmin_quadratic_ttHH,
                                                  vmax = vmax_quadratic_ggHH if h2_name[-4:] == "ggHH" else vmax_quadratic_ttHH
                                                  )

        ax1.set_xlim((250,2000))
        ax1.set_ylim((1,500))
        ax1.set_xscale('log')
        # ax1.set_yscale('log')
        ax1.set_aspect("auto")
        ax1.set_xlabel(r"$m_{HH}$ [GeV]")
        ax1.set_ylabel(r"$p_{\mathrm{T},HH}$ [GeV]")
        # cbar.set_label(r"$A^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"$(A_\mathrm{w/ ~cuts} - A_\mathrm{w/o ~cuts}) / A_\mathrm{w/o ~cuts}~|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"relative difference of fit results $|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        cbar.set_label(r"$((A^\mathrm{w/}_{"f"{i}"r"}/A_1^\mathrm{w/}) - (A^\mathrm{w/o}_{"f"{i}"r"}/A_1^\mathrm{w/o})) / (A^\mathrm{w/o}_{"f"{i}"r"}/A_1^\mathrm{w/o})$")
        plt.tight_layout()
        
        fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_direct_differences_div_by_A1_SplitLastmHHBin/hist_parab_diffs_{h2_name}_cosBin{h_num}.pdf", pad_inches=-1)
        plt.close()

    for h2, h2_name in zip([linear_gghh, linear_tthh ],
                           ["linear_ggHH", "linear_ttHH"]):
        i = 6 if h2_name[-4:] == "ggHH" else 5
    
        fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
        mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1, cmap="coolwarm",
                                                  vmin = vmin_lin_ggHH if h2_name[-4:] == "ggHH" else vmin_lin_ttHH,
                                                  vmax = vmax_lin_ggHH if h2_name[-4:] == "ggHH" else vmax_lin_ttHH
                                                  )

        ax1.set_xlim((250,2000))
        ax1.set_ylim((1,500))
        ax1.set_xscale('log')
        # ax1.set_yscale('log')
        ax1.set_aspect("auto")
        ax1.set_xlabel(r"$m_{HH}$ [GeV]")
        ax1.set_ylabel(r"$p_{\mathrm{T},HH}$ [GeV]")
        # cbar.set_label(r"$A^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"$(A_\mathrm{w/ ~cuts} - A_\mathrm{w/o ~cuts}) / A_\mathrm{w/o ~cuts}~|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"relative difference of fit results $|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        cbar.set_label(r"$((A^\mathrm{w/}_{"f"{i}"r"}/A_1^\mathrm{w/}) - (A^\mathrm{w/o}_{"f"{i}"r"}/A_1^\mathrm{w/o})) / (A^\mathrm{w/o}_{"f"{i}"r"}/A_1^\mathrm{w/o})$")
        plt.tight_layout()
        
        fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_direct_differences_div_by_A1_SplitLastmHHBin/hist_parab_diffs_{h2_name}_cosBin{h_num}.pdf", pad_inches=-1)
        plt.close()


# -------------------------------
# Combine all plot pdfs into one
# -------------------------------
from os import walk
from os.path import join

pdffiles = []
for (dirpath, dirnames, filenames) in walk("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_direct_differences_div_by_A1_SplitLastmHHBin/"):
    pdffiles.extend([join(dirpath, f) for f in filenames if f[-4:] == ".pdf" and f != "merged.pdf" and f != "merged_hot_cold.pdf"])
    break


import fitz

result = fitz.open()
pdffiles.sort()

for pdf in pdffiles:
    with fitz.open(pdf) as mfile:
        result.insert_pdf(mfile)
    
result.save("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_direct_differences_div_by_A1_SplitLastmHHBin/merged.pdf")
