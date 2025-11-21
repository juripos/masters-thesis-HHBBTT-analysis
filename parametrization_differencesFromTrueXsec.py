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
        
        fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
        mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1, cmap="coolwarm",
                                                  vmin = vmin_quadratic_ggHH if h2_name[-4:] == "ggHH" else vmin_quadratic_ttHH,
                                                  vmax = vmax_quadratic_ggHH if h2_name[-4:] == "ggHH" else vmax_quadratic_ttHH)

        ax1.set_xlim((250,2000))
        ax1.set_ylim((1,500))
        ax1.set_aspect("auto")
        ax1.set_xlabel(r"$m_{HH}$ [GeV]")
        ax1.set_ylabel(r"$p_{\mathrm{T},HH}$ [GeV]")
        # cbar.set_label(r"$A^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"$(A_\mathrm{w/ ~cuts} - A_\mathrm{w/o ~cuts}) / A_\mathrm{w/o ~cuts}~|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        cbar.set_label(r"relative difference of fit results $|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        plt.tight_layout()
        
        fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_SM_ref/hist_parab_diffs_{h2_name}_cosBin{h_num}.pdf", pad_inches=-1)
        plt.close()

    for h2, h2_name in zip([linear_entries_gghh, linear_entries_tthh ],
                           ["linear_ggHH", "linear_ttHH"]):
    
        fig, ax1 = plt.subplots(1, 1, figsize=[hoehe/2.54*1.4, hoehe/2.54])
        mash, cbar = atlas_mpl_style.plot.plot_2d(SM_histogram.xEdges(), SM_histogram.yEdges(), h2, ax=ax1, cmap="coolwarm",
                                                  vmin = vmin_lin_ggHH if h2_name[-4:] == "ggHH" else vmin_lin_ttHH,
                                                  vmax = vmax_lin_ggHH if h2_name[-4:] == "ggHH" else vmax_lin_ttHH)

        ax1.set_xlim((250,2000))
        ax1.set_ylim((1,500))
        ax1.set_aspect("auto")
        ax1.set_xlabel(r"$m_{HH}$ [GeV]")
        ax1.set_ylabel(r"$p_{\mathrm{T},HH}$ [GeV]")
        # cbar.set_label(r"$A^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        # cbar.set_label(r"$(A_\mathrm{w/ ~cuts} - A_\mathrm{w/o ~cuts}) / A_\mathrm{w/o ~cuts}~|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        cbar.set_label(r"relative difference of fit results $|^\mathrm{"f"{h2_name[:-5]}"r"}_{"f"{h2_name[-4:]}"r"}$")
        plt.tight_layout()
        
        fig.savefig(f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/rivet_plots_latex/param_plots_SM_ref/hist_parab_diffs_{h2_name}_cosBin{h_num}.pdf", pad_inches=-1)
        plt.close()
