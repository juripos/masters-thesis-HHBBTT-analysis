import re
import subprocess
import numpy as np
import argparse
from chi2utils import *

"""
Note: this script can only be executed once. A second correction messes things up ;)
"""

# Parse arguments
parser = argparse.ArgumentParser(description="Here can be a discription")
parser.add_argument("--smratio", type=str, required=False, help="remove")
parser.add_argument("--TeV", type=str, required=False, help="Can be '13' or '14', for specific corrections.")
args = parser.parse_args()

histo_names = ["e_m_bb","e_m_tautau","e_m_HH","e_pT_HH","e_pT_H_lead","e_pT_H_sublead","e_n_Jet","e_dR_HH",
               "e_dR_bb","e_dR_tautau","e_dR_b1tau1","e_dR_b2tau2","e_MET","e_eta_HH","e_pT_Jet_lead","e_eta_Htautau","e_eta_Hbb",
               "e_pT_Jet_sublead","Taus","Bjets","e_m_HH_normal","e_pT_HH_normal","e_HT_Jets","corr_mHH_NJet",
               "corr_mHH_pTHH","corr_pTHH_NJet","e_n_Jet_normal","e_cos_theta_star","weights1D","e_m_HH_3Dbinning",
               "e_pT_HH_3nJet","e_n_Jet_3","e_pT_HH_3", 
               "e_HT_Jets_4Dbinning", "e_cos_theta_star_highHTCut", "e_pT_HH_highHTCut", "e_m_HH_highHTCut",
               "e_cos_theta_star_3Dbinning","e_pT_HH_3Dbinning","correlations","number_of_entries_0p0_0p25",
               "number_of_entries_0p25_0p5", "number_of_entries_0p5_0p75", "number_of_entries_0p75_1p0",
               "weights_0p0_0p25", "weights_0p25_0p5", "weights_0p5_0p75", "weights_0p75_1p0", "weights_rel_errors_0p0_0p25",
               "weights_rel_errors_0p25_0p5", "weights_rel_errors_0p5_0p75", "weights_rel_errors_0p75_1p0","weights_280_30_0p125",
               "e_n_Jet_3Dbinning", "e_pT_HH_3DnJetbinning", "number_of_entries_n_Jet_2_3", "number_of_entries_n_Jet_4", "number_of_entries_n_Jet_5",
               "number_of_entries_n_Jet_6", "number_of_entries_n_Jet_15", "number_of_entries_n_Jet_7",
               "e_pT_b0", "e_pT_b1", "e_pT_tau0", "e_pT_tau1" ]

profile_names2D = [ "number_of_entries_0p0_0p25",  "number_of_entries_0p25_0p5",  "number_of_entries_0p5_0p75",  "number_of_entries_0p75_1p0",
                              "weights_0p0_0p25",            "weights_0p25_0p5",            "weights_0p5_0p75",            "weights_0p75_1p0",
                   "weights_rel_errors_0p0_0p25", "weights_rel_errors_0p25_0p5", "weights_rel_errors_0p5_0p75", "weights_rel_errors_0p75_1p0",
                   "number_of_entries_n_Jet_2_3", "number_of_entries_n_Jet_4", "number_of_entries_n_Jet_5", "number_of_entries_n_Jet_6", "number_of_entries_n_Jet_15", "number_of_entries_n_Jet_7",
                   ]

correction_2DPlots_filename_correct = "./correcting_plots/2DPlots_correct_pattern.txt"
correction_2DPlots_filename_wrong   = "./correcting_plots/2DPlots_wrong_pattern.txt"
correction_2DCorrelationPlot_filename_correct = "./correcting_plots/2DCorrelationPlot_correct_pattern.txt"
correction_2DCorrelationPlot_filename_wrong   = "./correcting_plots/2DCorrelationPlot_wrong_pattern.txt"
correction_2DProfiles_filename_correct = "./correcting_plots/2DProfiles_correct_pattern.txt"
correction_2DProfiles_filename_wrong = "./correcting_plots/2DProfiles_wrong_pattern.txt"
correction_yticks_filename_correct = "./correcting_plots/yticks_correct.txt"
correction_yticks_filename_wrong = "./correcting_plots/yticks_wrong.txt"
correction_log_ratio_filename_correct = "./correcting_plots/log_ratio_plot_correct.txt"
correction_log_ratio_filename_wrong = "./correcting_plots/log_ratio_plot_wrong.txt"
correction_lin_ratio_filename_correct = "./correcting_plots/ratio_plot_scale_linear_yaxis_correct.txt"
correction_ratio_remove_SM_filename = "./correcting_plots/ratio_plot_remove_SM.txt"

print("- ' [TRUEBH=TRUE]' im 'legende'-Block werden gelöscht,\n- 2D Plots werden korrigiert,\n- der Ankerpunkt von um 45° " \
      "rotierten labels wird korrigiert,\n- Chi2 lables werden korrigiert, falls vorhanden\n... und die Dateien werden aktualisiert:\n")

# changed the plot- and fontsize to custom default values
subprocess.run(["cp", "./custom_default.mplstyle", "./rivet_plots/default.mplstyle"], check=True)

# for executing the python files in parallel after modifying the labels
processes = []
for histo_name in histo_names:
    dateiname = "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + ".py"
    dateiname__data = "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + "__data.py"

    try:
        # Histogram Plotdatei einlesen
        with open(dateiname, "r") as f:
            text = f.read()
    except FileNotFoundError as e:
        print(f"\n\nFile was not found: {e.filename}, skipping to next...\n")
        continue

    # Histogram Datendatei einlesen
    with open(dateiname__data, "r") as f:
        text__data = f.read()

    # Correct 2D Plots
    # Read both correction_2DPlots files
    with open(correction_2DPlots_filename_correct, "r") as f:
        correction_2DPlots_text_correct = f.read()
    with open(correction_2DPlots_filename_wrong, "r") as f:
        correction_2DPlots_text_wrong = f.read()

    if histo_name == "correlations":
        # Correct the 2D Correlation Plot
        # Read both correction_2DCorrelationPlot files
        with open(correction_2DCorrelationPlot_filename_correct, "r") as f:
            correction_2DCorrelationPlot_text_correct = f.read()
        with open(correction_2DCorrelationPlot_filename_wrong, "r") as f:
            correction_2DCorrelationPlot_text_wrong = f.read()
        text = text.replace(correction_2DCorrelationPlot_text_wrong, correction_2DCorrelationPlot_text_correct)
    elif histo_name in profile_names2D:
        # Correct all the other provile 2D plots
        with open(correction_2DProfiles_filename_correct, "r") as f:
            correction_2DProfiles_text_correct = f.read()
        with open(correction_2DProfiles_filename_wrong, "r") as f:
            correction_2DProfiles_text_wrong = f.read()
        text = text.replace(correction_2DProfiles_text_wrong, correction_2DProfiles_text_correct)
        pass
    else:
        # In practice, this searches for every histogram.py, also in all the ones that do not even contain a 2D histogram.
        # This is not an issue, because it does simply not find anything there and the searching does not take much time.
        text = text.replace(correction_2DPlots_text_wrong, correction_2DPlots_text_correct)

    # Correct placement of the rotated labels, if not already done, which is the case vor the correlations plot
    if text.find(", rotation=45, ha='right', rotation_mode='anchor'") == -1:
        text = text.replace(", rotation=45", ", rotation=45, ha='right', rotation_mode='anchor'")

    # Correct legends with the [TRUEBH=TRUE]
    # Den "legende = { ... }" Block finden per regexpression
    match = re.search(r'labels = \{.*?\}', text, re.DOTALL)
    if match:
        block = match.group(0)

        # Erstelle den neuen Baustein
        new_block = block.replace(" [TRUEBH=TRUE]", "")
        new_block = new_block.replace(" [TRUEBH=FALSE]", "")

        # Ersetze alle alten Bausteine durch den neuen
        text = text.replace(block, new_block)

    def remove_truebh_in_first_legend_line(text: str) -> str:
        # *This function is the work of ChatGPT*
        # Regex that matches an entire *line* only if it
        # contains both 'legend' AND a TRUEBH tag
        pattern = re.compile(
            r'^(?=.*legend)(?=.*\[TRUEBH=(?:TRUE|FALSE)\]).*$',
            re.MULTILINE
        )

        def replace_truebh(match):
            line = match.group(0)
            # remove only the TRUEBH part from this line
            return re.sub(r'\s*\[TRUEBH=(TRUE|FALSE)\]', '', line)

        # Replace only the first such line (count=1)
        return pattern.sub(replace_truebh, text, count=1)
    
    text = remove_truebh_in_first_legend_line(text)


    # Correct the labels e.g. cgghhm0p5 -> r"$c_{ggHH}=-0.5$"
    label_pattern = r"\b(cgghh|ctthh)(m)?([0-9]+p[0-9]+)(\\_)?"
    text = re.sub(label_pattern, replace_coeff, text)
    text = re.sub(label_pattern, replace_coeff, text)

    # Check if chi2 annotation exists:
    pattern_chi2 = r', \$\\chi\^2=.*?\$'
    match_chi2 = re.findall(pattern_chi2, text)
    if match_chi2:
        # Speicher die blöcke (findall gibt eine Liste zurück)
        blocks_chi2 = match_chi2

        # Berechne chi2 neu
        # Histogram yvals und yerrs einlesen um chi2 berechnen zu können
        yvals_dict, yerrs_dict = import_data_and_err_dicts(dateiname__data)

        # Sammle die Daten und Fehler arrays:
        values_and_errors = []
        for key in yvals_dict.keys():

            # check first if the errors are symmetric
            if not (np.array(yerrs_dict[key])[0] == np.array(yerrs_dict[key])[1]).all():
                raise ValueError(f"The yerrs seem to be not symmetric in {histo_name}__data.py, {key}")
            
            values_and_errors.append(np.array(yvals_dict[key]))
            values_and_errors.append(np.array(yerrs_dict[key][0]))
        
        # calculate the chi2
        chi2_red = my_chi2(*values_and_errors[:4])
        if len(values_and_errors) > 4 :
            print("\nWarning: More than two histograms in the plot Chi2 is calculated for the two that are plotted first.")
        
        # place the calculated value underneath the text in the upper right corner of the plots.
        pattern_annotation = r"\$\\sqrt{s}\$ = (13|14) TeV, [0-9]+ (f|a)b\$\^{-1}\$"
        match_annotation = re.search(pattern_annotation, text)
        if match_annotation:
            block_annotation = match_annotation.group(0)

            # Ersetelle den neuen Baustein
            if not np.isnan(chi2_red):
                new_block_annotation = block_annotation + "\\n$\\chi^2/\\mathrm{ndf} = " + "{:.2f}$".format(chi2_red)
            else:
                new_block_annotation = block_annotation + "\\n$\\chi^2 = " + "{:.2f}$".format(my_chi2(*values_and_errors[:4],False))

            for block in blocks_chi2:
                text = text.replace(block, "")  # remove the old and broken chi2 labels
            text = text.replace(block_annotation, new_block_annotation)  # add the new chi2 annotation to the ATLAS logo text
            # adjust the ATLAS logo location to the new amount of text
            # text = text.replace('ax.text(0.63, 0.77', 'ax.text(0.63, 0.6876')
            pattern = r"ax\.text\((0\.[0-9]+), (0\.[0-9]+), ('\$\\sqrt\{s\}\$ =)"
            text = re.sub(pattern, lambda m: f"ax.text({m.group(1)}, {float(m.group(2))-0.0824}, {m.group(3)}", text)
        else:
            print("\nWarning: can only display the new chi2 value if the annotation text is present")
            # text = text.replace(blocks_chi2[0], ", $\\chi^2/\\mathrm{ndf} = " + "{:.2f}$".format(chi2_red))

    # Correct the weights1D histogram: 
    # Make it be displayed with uniform binsize, by editing the weights1D__data file,
    # and then correcting the labels to the original ones
    if histo_name in ["weights1D", "weights_280_30_0p125"]:
        xedges, xpoints, xerrs = import_xedges_xpoints_xerrs_dict(dateiname__data)
        xedges_old = np.array( xedges[list(xedges.keys())[0]] )
        xedges_old = list(xedges_old)
        xedges_new = np.arange(0,len(xedges_old),1)
        xedges_new = list(xedges_new)
        for key in xedges.keys():  # keys are the same for all dictionaries
            xedges[key] = xedges_new
            xpoints[key] = [xedges_new[i] + (xedges_new[i+1] - xedges_new[i])/2 for i in range(len(xedges_new)-1)]
            xerror_list = [xpoints[key][i] - xedges[key][i]  for i in range(len(xpoints[key]))]
            xerrs[key] = [xerror_list, xerror_list]

        text__data = replace_dict_in_text(text__data, "xedges = {", xedges)
        text__data = replace_dict_in_text(text__data, "xpoints = {", xpoints)
        text__data = replace_dict_in_text(text__data, "xerrs = {", xerrs)

        # Korrigiere die angegebenen xlims
        match = re.search(r'xLims = \(.*?\)', text)
        if match:
            block = match.group(0)
            # Erstelle den neuen Baustein
            new_block = f"xLims = ({(list(xedges.values())[0])[0]}, {(list(xedges.values())[0])[-1]})"
            # Ersetze alle alten Bausteine durch den neuen
            text = text.replace(block, new_block)

        # Korrigiere die Beschriftung
        text = text.replace("xMajorTickMarks = [-40000.0, 0.0, 40000.0]", "xMajorTickMarks = " + str(xedges_new))
        text = text.replace("xCustomTickLabels = ['alibi1', 'label2', 'label3']", "xCustomTickLabels = " + str(xedges_old))

    # Correct the title placements and ratio plot y axis if it is logarithmic
    if histo_name in ["e_m_bb","e_m_tautau","e_m_HH","e_pT_HH","e_pT_H_lead","e_pT_H_sublead","e_n_Jet","e_dR_HH",
                      "e_dR_bb","e_dR_tautau","e_dR_b1tau1","e_dR_b2tau2","e_MET","e_eta_HH","e_pT_Jet_lead",
                      "e_pT_Jet_sublead","Taus","Bjets","e_m_HH_normal","e_pT_HH_normal","e_HT_Jets","e_n_Jet_normal",
                      "e_cos_theta_star","weights1D","e_m_HH_3Dbinning","e_eta_Htautau","e_eta_Hbb",
                      "e_HT_Jets_4Dbinning", "e_cos_theta_star_highHTCut", "e_pT_HH_highHTCut", "e_m_HH_highHTCut",
                      "e_cos_theta_star_3Dbinning","e_pT_HH_3Dbinning", "weights_280_30_0p125", "e_n_Jet_3Dbinning", "e_pT_HH_3DnJetbinning",
                      "e_pT_HH_3nJet","e_n_Jet_3","e_pT_HH_3", "e_pT_b0", "e_pT_b1", "e_pT_tau0", "e_pT_tau1"] :
        with open(correction_yticks_filename_correct, "r") as f:
            correction_yticks_text_correct = f.read()
        with open(correction_yticks_filename_wrong, "r") as f:
            correction_yticks_text_wrong = f.read()
        text = text.replace(correction_yticks_text_wrong, correction_yticks_text_correct)

    
        with open(correction_log_ratio_filename_correct, "r") as f:
            correction_log_ratio_text_correct = f.read()
        with open(correction_log_ratio_filename_wrong, "r") as f:
            correction_log_ratio_text_wrong = f.read()
        match = re.search(r'ratio0_ax\.set_ylim\((.*?), (.*?)\)', text)  # , re.DOTALL
        if match:
            lower_value = float(match.group(1))
            upper_value = float(match.group(2))
        # if upper_value == 1.1 and lower_value == 1.0, the ratio plot y-axis will instead be autoscaled
        correction_log_ratio_text_correct = correction_log_ratio_text_correct.replace("UPPER", str(upper_value))
        correction_log_ratio_text_correct = correction_log_ratio_text_correct.replace("LOWER", str(lower_value))
        text = text.replace(correction_log_ratio_text_wrong, correction_log_ratio_text_correct)

        
        # do same autoscale also for linear yaxis, if desired by upper_value == 1.1 and lower_value == 1.0
        with open(correction_lin_ratio_filename_correct, "r") as f:
            correction_lin_ratio_text_correct = f.read()
        correction_lin_ratio_text_correct = correction_lin_ratio_text_correct.replace("UPPER", str(upper_value))
        correction_lin_ratio_text_correct = correction_lin_ratio_text_correct.replace("LOWER", str(lower_value))
        if histo_name in ["e_cos_theta_star", "e_cos_theta_star_3Dbinning", "e_cos_theta_star_highHTCut"]:
            text = text.replace("# tick formatting", correction_lin_ratio_text_correct+"\n# tick formatting")
        else:
            text = text.replace("# Annotate under-/overflow bins", correction_lin_ratio_text_correct)

        # remove the SM from the ratio plot
        if args.smratio == "remove":
            pattern = r"styles = \{.*?'MyOutput_HHBBTT_(reduced_600459_cHHH01d0|MCGen_14TeV_reduced_000459)_(FTFT|FTTT|TTTF|TTTF__customRwBins)\.yoda\.gz( \[TRUEBH=TRUE\])?': \{.*?(    'ratio0_linestyle'.*?\},)"
            match = re.search(pattern, text, re.DOTALL)
            if match:
                sample_string = match.group(1)
                anaops = match.group(2)
                with open(correction_ratio_remove_SM_filename, "r") as f:
                    correction_ratio_remove_SM_text = f.read()
                correction_ratio_remove_SM_text = correction_ratio_remove_SM_text.replace("ANAOPTIONS", anaops)
                correction_ratio_remove_SM_text = correction_ratio_remove_SM_text.replace("SAMPLE", sample_string)
                text = text.replace("# plots on ratio panel", correction_ratio_remove_SM_text)

    # Some extra additional corrections:
    # 1. extend the y-axis of e_cos_theta_star by 50%
    if histo_name in ["e_cos_theta_star", "e_eta_HH", "e_n_Jet", "e_pT_HH_3", "e_m_HH", "e_n_Jet_3"] or (args.TeV == "13" and histo_name in ["e_dR_tautau", "e_dR_bb", "e_eta_Htautau", "e_eta_Hbb", "e_HT_Jets",
                                                                                                          "e_pT_HH", "e_pT_HH_3", "e_pT_HH_3nJet"]):
        # pattern = r"yLims = \(([0-9]+\.[0-9]+), ([0-9]+\.[0-9]+)\)"
        # the (?: ... ) operates like group search, but is not counted as onw (cannot be accessed by match.group(n))
        pattern = r"yLims = \(([0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?), ([0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)\)"

        # the y-axis is extended by yMax + yLength * factor. Extended by 50 % by default
        factor = 0.5
        if histo_name == "e_n_Jet": factor = 0.3
        elif histo_name == "e_n_Jet_3": factor = 0.25
        elif histo_name == "e_pT_HH_3": factor = 3
        elif histo_name == "e_m_HH": factor = 0.2
        elif histo_name == "e_dR_tautau"   and args.TeV == "13": factor = 0.15
        elif histo_name == "e_dR_bb"       and args.TeV == "13": factor = 0.4
        elif histo_name == "e_eta_Htautau" and args.TeV == "13": factor = 0.2
        elif histo_name == "e_eta_Hbb"     and args.TeV == "13": factor = 0.2
        elif histo_name == "e_HT_Jets"     and args.TeV == "13": factor = 5    # logarithmic plot
        elif histo_name in ["e_pT_HH", "e_pT_HH_3", "e_pT_HH_3nJet"]     and args.TeV == "13": factor = 3  # logarithmic plot

        def replace_func(match):
            ymin = float(match.group(1))
            ymax = float(match.group(2))
            # increase the ymax by [factor] percent of the y axis length
            ymax = ymax + (ymax - ymin) * factor
            return f"yLims = ({ymin}, {ymax})"

        # Ersetze den match mit der Rückgabe von replace_func
        text = re.sub(pattern, replace_func, text)
    
    # Change the mathrm sub-lead to text, to make the '-' text-like. Edit: does not work
    # text = text.replace("mathrm{sub-lead}", "text{sub-lead}")

    
    # Überschreibe die Originaldatei mit dem modifizierten Text
    with open(dateiname__data, "w") as f_out:
        f_out.write(text__data)

    # Überschreibe die Originaldatei mit dem modifizierten Text
    with open(dateiname, "w") as f_out:
        f_out.write(text)

    # Alle Skripte ausführen um die Plots zu aktualisieren
    print("Das skript "+ dateiname +" wird jetzt ausgeführt...            ",
            end = "\r")
    p = subprocess.Popen(["python", dateiname])
    processes.append(p)

# Warten bis alle Plots aktualisiert wurden
for p in processes:
    p.wait()
print("\n")