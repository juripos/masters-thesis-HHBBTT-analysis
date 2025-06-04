from operator import sub
import re
import subprocess

histo_names = ["e_m_bb","e_m_tautau","e_m_HH","e_pT_HH","e_pT_H_lead","e_pT_H_sublead","e_n_Jet","e_dR_HH",
               "e_dR_bb","e_dR_tautau","e_dR_b1tau1","e_dR_b2tau2","e_MET","e_eta_HH","e_pT_Jet_lead","e_pT_Jet_sublead",
               "Taus","Bjets","e_m_HH_normal","e_pT_HH_normal","e_HT_Jets"]

print("Alle ' [TRUEBH=TRUE]' im 'legende'-Block werden gelöscht und die Dateien werden aktualisiert:\n")

# for executing the python files in parallel after modifying the labels
processes = []
for histo_name in histo_names:
    dateiname = "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + ".py"

    # Datei einlesen
    with open(dateiname, "r") as f:
        text = f.read()

    # Block "legende = { ... }" finden
    match = re.search(r'labels = \{.*?\}', text, re.DOTALL)

    if match:
        block = match.group(0)

        # Ersetzungen im Block vornehmen
        new_block = block.replace(" [TRUEBH=TRUE]", "")

        # Ersetze alten Block durch neuen im gesamten Text
        text = text.replace(block, new_block)

        # Schreibe zurück in die Originaldatei (überschreibt sie)
        with open(dateiname, "w") as f_out:
            f_out.write(text)

        print("Das skript "+ dateiname +" wird jetzt ausgeführt...            ",
               end = "\r")
        p = subprocess.Popen(["python", dateiname])
        processes.append(p)
    else:
        print("Kein 'legende = { ... }'-Block gefunden.")

for p in processes:
    p.wait()
print("\n")