import re
import subprocess
import numpy as np  ## double marked linse have been changed, w.r.t. correct_plot_files.py
from chi2utils import *

histo_names = ["e_m_bb","e_m_tautau","e_m_HH","e_pT_HH","e_pT_H_lead","e_pT_H_sublead","e_n_Jet","e_dR_HH",
               "e_dR_bb","e_dR_tautau","e_dR_b1tau1","e_dR_b2tau2","e_MET","e_eta_HH","e_pT_Jet_lead","e_pT_Jet_sublead",
               "Taus","Bjets","e_m_HH_normal","e_pT_HH_normal","e_HT_Jets","corr_mHH_NJet","corr_mHH_pTHH","corr_pTHH_NJet",
               "e_n_Jet_normal","e_cos_theta_star","correlations"]

correction_2DPlots_filename_correct = "./correcting_plots/2DPlots_correct_pattern.txt"
correction_2DPlots_filename_wrong   = "./correcting_plots/2DPlots_wrong_pattern.txt"
correction_2DCorrelationPlot_filename_correct = "./correcting_plots/2DCorrelationPlot_correct_pattern.txt"
correction_2DCorrelationPlot_filename_wrong   = "./correcting_plots/2DCorrelationPlot_wrong_pattern.txt"

print("- ' [TRUEBH=TRUE]' im 'legende'-Block werden gelöscht,\n- 2D Plots werden korrigiert,\n- der Ankerpunkt von um 45° rotierten labels wird korrigiert\n... und die Dateien werden aktualisiert:\n")

# for executing the python files in parallel after modifying the labels
processes = []
for histo_name in histo_names:
    dateiname = "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + ".py"
    dateiname__data = "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + "__data.py"  ##

    # Histogram plot datei einlesen
    with open(dateiname, "r") as f:
        text = f.read()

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
    else:
        # In practice, this searches for every histogram.py, also in all the ones that do not even contain a 2D histogram.
        # This is not an issue, because it does simply not find anything there and the searching does not take much time.
        text = text.replace(correction_2DPlots_text_wrong, correction_2DPlots_text_correct)

    # Correct placement of the rotated labels, if the new version isn't found already, in which case the script has been executed before
    if text.find(", rotation=45, ha='right', rotation_mode='anchor'") == -1:
        text = text.replace(", rotation=45", ", rotation=45, ha='right', rotation_mode='anchor'")

    # Correct legends with the [TRUEBH=TRUE]
    # Den "legende = { ... }" Block finden per regexpression
    match = re.search(r'labels = \{.*?\}', text, re.DOTALL)
    if match:
        block = match.group(0)

        # Erstelle den neuen Baustein
        new_block = block.replace(" [TRUEBH=TRUE]", "")

        # Ersetze alle alten Bausteine durch den neuen
        text = text.replace(block, new_block)

    # Check if chi2 annotation exists:  ##
    pattern_chi2 = r', \$\\chi\^2=.*?\$'  ##
    match_chi2 = re.search(pattern_chi2, text)  ##
    if match_chi2:  ##
        # Speicher den block
        block_chi2 = match_chi2.group(0)  ##

        # Berechne chi2 neu  ##
        # Histogram yvals und yerrs einlesen um chi2 berechnen zu können  ##
        yvals_dict, yerrs_dict = import_data_and_err_dicts(dateiname__data)  ##

        # Sammle die Daten und Fehler arrays:  ##
        values_and_errors = []  ##
        for key in yvals_dict.keys():  ##

            # check first if the errors are symmetric
            if not (np.array(yerrs_dict[key])[0] == np.array(yerrs_dict[key])[1]).all():
                raise ValueError(f"The yerrs seem to be not symmetric in {histo_name}__data.py, {key}")
            
            values_and_errors.append(np.array(yvals_dict[key]))
            values_and_errors.append(np.array(yerrs_dict[key][0]))
        
        try:  ##
            chi2_red = my_chi2(*values_and_errors)
        except TypeError as err:  ##
            print(err)
            print("Too many graphs in the histogram, the chi2 correction was skipped.")
        else:
            # pattern = r', \$\\chi\^2=.*?\$'  ##
            pattern_annotation = r'\\\\fontsize{10pt}{10pt}\\\\selectfont \$\\sqrt{s}\$ = .*? TeV, .*? fb\$\^{-1}\$'  ##
            match_annotation = re.search(pattern_annotation, text)  ##
            if match_annotation:
                block_annotation = match_annotation.group(0)
                print("success : ", block_annotation)

                # Ersetelle den neuen Baustein
                new_block_annotation = block_annotation + "\\n$\\chi^2_\\mathrm{red} = " + "{:.2f}$".format(chi2_red)
                print("newblock: ",new_block_annotation)

                text = text.replace(block_chi2, "")
                text = text.replace(block_annotation, new_block_annotation)
            else:
                text = text.replace(block_chi2, ", $\\chi^2_\\mathrm{red} = " + "{:.2f}$".format(chi2_red))


    # Überschreibe die originaldatei mit dem modifizierten Text
    with open(dateiname, "w") as f_out:
        f_out.write(text)

    print("Das skript "+ dateiname +" wird jetzt ausgeführt...            ",
            end = "\r")
    p = subprocess.Popen(["python", dateiname])
    processes.append(p)

for p in processes:
    p.wait()
print("\n")