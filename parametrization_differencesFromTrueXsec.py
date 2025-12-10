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

histo_entries = (param_wcuts_list - param_list)/param_list

# vmin_quadratic_ggHH = -1
# vmax_quadratic_ggHH = 1
# vmin_quadratic_ttHH = -1
# vmax_quadratic_ttHH = 1
# vmin_lin_ggHH = -1
# vmax_lin_ggHH = 1
# vmin_lin_ttHH = -1
# vmax_lin_ttHH = 1


(vmax_quadratic_ggHH, vmin_quadratic_ggHH) = (histo_entries[:,:,:,1].max(), histo_entries[:,:,:,1].min())
(vmax_lin_ggHH, vmin_lin_ggHH)             = (histo_entries[:,:,:,5].max(), histo_entries[:,:,:,5].min())
(vmax_quadratic_ttHH, vmin_quadratic_ttHH) = (histo_entries[:,:,:,2].max(), histo_entries[:,:,:,2].min())
(vmax_lin_ttHH, vmin_lin_ttHH)             = (histo_entries[:,:,:,4].max(), histo_entries[:,:,:,4].min())

# print((param_list.max(), param_wcuts_list.max()), (param_list.min(),param_wcuts_list.min()))
# print("max/min relative differences: ",
#       "\nggHH^2: ", (vmax_quadratic_ggHH, vmin_quadratic_ggHH),
#       "\nggHH: ",   (vmax_lin_ggHH, vmin_lin_ggHH)            ,
#       "\nttHH^2: ", (vmax_quadratic_ttHH, vmin_quadratic_ttHH),
#       "\nttHH: ",   (vmax_lin_ttHH, vmin_lin_ttHH)            ,
#       )


vmin_const, vmax_const = np.percentile(histo_entries[:, :, :, 0], 1), np.percentile(histo_entries[:, :, :, 0], 99)

vmin_quadratic_ggHH, vmax_quadratic_ggHH = np.percentile(histo_entries[:, :, :, 1], 1), np.percentile(histo_entries[:, :, :, 1], 99)
vmin_lin_ggHH, vmax_lin_ggHH             = np.percentile(histo_entries[:, :, :, 5], 1), np.percentile(histo_entries[:, :, :, 5], 99)
vmin_quadratic_ttHH, vmax_quadratic_ttHH = np.percentile(histo_entries[:, :, :, 2], 1), np.percentile(histo_entries[:, :, :, 2], 99)
vmin_lin_ttHH, vmax_lin_ttHH             = np.percentile(histo_entries[:, :, :, 4], 1), np.percentile(histo_entries[:, :, :, 4], 99)

# print("max/min relative differences: ",
#       "\nggHH^2: ", (vmax_quadratic_ggHH, vmin_quadratic_ggHH),
#       "\nggHH: ",   (vmax_lin_ggHH, vmin_lin_ggHH)            ,
#       "\nttHH^2: ", (vmax_quadratic_ttHH, vmin_quadratic_ttHH),
#       "\nttHH: ",   (vmax_lin_ttHH, vmin_lin_ttHH)            ,
#       )

vmin_quadratic_ggHH = -0.8
vmax_quadratic_ggHH = -0.35
vmin_lin_ggHH = -0.8
vmax_lin_ggHH = -0.35
vmin_quadratic_ttHH = -0.8
vmax_quadratic_ttHH = -0.35
vmin_lin_ttHH = -0.8
vmax_lin_ttHH = -0.35
vmin_const = -0.8
vmax_const = -0.35

hoehe = 8

# iterate through cosThetaStar bins
for h_num, cos_slice in enumerate(histo_entries, 1):
    # "[1, cgghh**2, ctthh**2, ctthh*cgghh, ctthh, cgghh]"
    #  [0,        1,        2,           3,     4,     5]
    #  ... = cos_slice[allInX,allInY,indexInParams]
    constant_entries = cos_slice[:,:,0]
    quadratic_entries_gghh = cos_slice[:,:,1]
    linear_entries_gghh = cos_slice[:,:,5]
    quadratic_entries_tthh = cos_slice[:,:,2]
    linear_entries_tthh = cos_slice[:,:,4]


    # generic_label = ""
    generic_label = "_generic_label"

    for h2, h2_name in zip([quadratic_entries_gghh, quadratic_entries_tthh ],
                           [f"quadratic{generic_label}_ggHH", f"quadratic{generic_label}_ttHH"]):
        i = 2 if h2_name[-4:] == "ggHH" else 3
        
        fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
        mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1,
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
        # cbar.set_label(r"$(A^\mathrm{w/}_{"f"{i}"r"} - A^\mathrm{w/o}_{"f"{i}"r"}) / A^\mathrm{w/o}_{"f"{i}"r"}$")
        # generic label:
        cbar.set_label(r"$(A^\mathrm{w/}_i - A^\mathrm{w/o}_i) / A^\mathrm{w/o}_i$")
        plt.tight_layout()
        
        fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_direct_differences/hist_parab_diffs_{h2_name}_cosBin{h_num}.pdf", pad_inches=-1)
        plt.close()

    print("Warning: generic_label is used")
    continue

    for h2, h2_name in zip([linear_entries_gghh, linear_entries_tthh ],
                           ["linear_ggHH", "linear_ttHH"]):
        i = 6 if h2_name[-4:] == "ggHH" else 5
    
        fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
        mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1,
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
        cbar.set_label(r"$(A^\mathrm{w/}_{"f"{i}"r"} - A^\mathrm{w/o}_{"f"{i}"r"}) / A^\mathrm{w/o}_{"f"{i}"r"}$")
        plt.tight_layout()
        
        fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_direct_differences/hist_parab_diffs_{h2_name}_cosBin{h_num}.pdf", pad_inches=-1)
        plt.close()

    for h2, h2_name in zip([constant_entries ],
                           ["constant_entries"]):
        i = 1
    
        fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
        mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1,
                                                  vmin = vmin_const,
                                                  vmax = vmax_const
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
        cbar.set_label(r"$(A^\mathrm{w/}_{"f"{i}"r"} - A^\mathrm{w/o}_{"f"{i}"r"}) / A^\mathrm{w/o}_{"f"{i}"r"}$")
        plt.tight_layout()
        
        fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_direct_differences/hist_parab_diffs_{h2_name}_cosBin{h_num}.pdf", pad_inches=-1)
        plt.close()


# -------------------------------
# Combine all plot pdfs into one
# -------------------------------
from os import walk
from os.path import join

pdffiles = []
for (dirpath, dirnames, filenames) in walk("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_direct_differences/"):
    pdffiles.extend([join(dirpath, f) for f in filenames if f[-4:] == ".pdf" and f != "merged.pdf" and f != "merged_hot_cold.pdf"])
    break


import fitz

result = fitz.open()
pdffiles.sort()

for pdf in pdffiles:
    with fitz.open(pdf) as mfile:
        result.insert_pdf(mfile)
    
result.save("/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_direct_differences/merged.pdf")
