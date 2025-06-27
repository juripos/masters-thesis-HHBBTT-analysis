import re
import subprocess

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

        # Ersetze den alten Baustein durch den neuen im Text
        text = text.replace(block, new_block)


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