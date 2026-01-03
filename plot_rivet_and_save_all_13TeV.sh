#!/bin/bash

echo "NOTE: for the validation plots, extra steps are neccesary: "\
"_validation14TeV in the analysis.cc needs to be set to true manually,"\
"such that the binning histo binning is comparible and histos are normalized"\
"-> this is readily implemented in the 14TeV-sample-validation branch"
echo OBS: the validation part needs to be executed by copying the commands. "(Not clear why)"
echo ""

### complete plotting: (13 TeV) ################

# ./plot_rivet.sh 0
# ./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/SM" "Plotting a single sample [SM]" "Overview: SM [TTTF]"
# ./plot_rivet.sh 1
# ./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602744" "Plotting a single sample [cgghh0p5]" "Overview: cgghh0p5 [TTTF]"
# ./plot_rivet.sh 2
# ./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602745" "Plotting a single sample [cgghh1p0]" "Overview: cgghh1p0 [TTTF]"
# ./plot_rivet.sh 3
# ./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602746" "Plotting a single sample [cgghhm0p5]" "Overview: cgghhm0p5 [TTTF]"
# ./plot_rivet.sh 4
# ./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602747" "Plotting a single sample [ctthh0p5]" "Overview: ctthh0p5 [TTTF]"
# ./plot_rivet.sh 5
# ./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602748" "Plotting a single sample [ctthh1p0]" "Overview: ctthh1p0 [TTTF]"
# ./plot_rivet.sh 6
# ./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602749" "Plotting a single sample [ctthhm0p5]" "Overview: ctthhm0p5 [TTTF]"


# ./plot_rivet.sh 0123
# ./save_rivet_plots.sh -d "13TeV/TTTF/cgghhVariations" "All variations of cgghh plotted together" "cgghh results [TTTF]"
# ./plot_rivet.sh 0456
# ./save_rivet_plots.sh -d "13TeV/TTTF/ctthhVariations" "All variations of ctthh plotted together" "ctthh results [TTTF]"


./plot_rivet_reweighting.sh 10 3D_EFT
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw_vetoEventsOutsidemHHRange/withSM/602744" "3D_EFT parametrization based reweighting of SM to cgghh0p5\n  Events outside the mHH range have been vetoed manually to see how the distributions change" "Reweighting to cgghh0p5 [TTTF]"
./plot_rivet_reweighting.sh 20 3D_EFT
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw_vetoEventsOutsidemHHRange/withSM/602745" "3D_EFT parametrization based reweighting of SM to cgghh1p0\n  Events outside the mHH range have been vetoed manually to see how the distributions change" "Reweighting to cgghh1p0 [TTTF]"
./plot_rivet_reweighting.sh 30 3D_EFT
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw_vetoEventsOutsidemHHRange/withSM/602746" "3D_EFT parametrization based reweighting of SM to cgghhm0p5\n  Events outside the mHH range have been vetoed manually to see how the distributions change" "Reweighting to cgghhm0p5 [TTTF]"
./plot_rivet_reweighting.sh 40 3D_EFT
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw_vetoEventsOutsidemHHRange/withSM/602747" "3D_EFT parametrization based reweighting of SM to ctthh0p5\n  Events outside the mHH range have been vetoed manually to see how the distributions change" "Reweighting to ctthh0p5 [TTTF]"
./plot_rivet_reweighting.sh 50 3D_EFT
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw_vetoEventsOutsidemHHRange/withSM/602748" "3D_EFT parametrization based reweighting of SM to ctthh1p0\n  Events outside the mHH range have been vetoed manually to see how the distributions change" "Reweighting to ctthh1p0 [TTTF]"
./plot_rivet_reweighting.sh 60 3D_EFT
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw_vetoEventsOutsidemHHRange/withSM/602749" "3D_EFT parametrization based reweighting of SM to ctthhm0p5\n  Events outside the mHH range have been vetoed manually to see how the distributions change" "Reweighting to ctthhm0p5 [TTTF]"


# ./plot_rivet_reweighting.sh 10 m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH/withSM/602744" "m_HH based reweighting of SM to cgghh0p5" "Reweighting to cgghh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 20 m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH/withSM/602745" "m_HH based reweighting of SM to cgghh1p0" "Reweighting to cgghh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 30 m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH/withSM/602746" "m_HH based reweighting of SM to cgghhm0p5" "Reweighting to cgghhm0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 40 m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH/withSM/602747" "m_HH based reweighting of SM to ctthh0p5" "Reweighting to ctthh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 50 m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH/withSM/602748" "m_HH based reweighting of SM to ctthh1p0" "Reweighting to ctthh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 60 m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH/withSM/602749" "m_HH based reweighting of SM to ctthhm0p5" "Reweighting to ctthhm0p5 [TTTF]"


# # ... (missing: m_HH + pT_HH, + n_Jet & n_Jet__pT_HH__m_HH)
# ./plot_rivet_reweighting.sh 10 m_HH__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH/withSM/602744" "m_HH__pT_HH based reweighting of SM to cgghh0p5" "Reweighting to cgghh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 20 m_HH__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH/withSM/602745" "m_HH__pT_HH based reweighting of SM to cgghh1p0" "Reweighting to cgghh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 30 m_HH__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH/withSM/602746" "m_HH__pT_HH based reweighting of SM to cgghhm0p5" "Reweighting to cgghhm0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 40 m_HH__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH/withSM/602747" "m_HH__pT_HH based reweighting of SM to ctthh0p5" "Reweighting to ctthh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 50 m_HH__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH/withSM/602748" "m_HH__pT_HH based reweighting of SM to ctthh1p0" "Reweighting to ctthh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 60 m_HH__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH/withSM/602749" "m_HH__pT_HH based reweighting of SM to ctthhm0p5" "Reweighting to ctthhm0p5 [TTTF]"


# ./plot_rivet_reweighting.sh 10 m_HH__pT_HH__n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH__n_Jet/withSM/602744" "m_HH__pT_HH__n_Jet based reweighting of SM to cgghh0p5" "Reweighting to cgghh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 20 m_HH__pT_HH__n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH__n_Jet/withSM/602745" "m_HH__pT_HH__n_Jet based reweighting of SM to cgghh1p0" "Reweighting to cgghh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 30 m_HH__pT_HH__n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH__n_Jet/withSM/602746" "m_HH__pT_HH__n_Jet based reweighting of SM to cgghhm0p5" "Reweighting to cgghhm0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 40 m_HH__pT_HH__n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH__n_Jet/withSM/602747" "m_HH__pT_HH__n_Jet based reweighting of SM to ctthh0p5" "Reweighting to ctthh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 50 m_HH__pT_HH__n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH__n_Jet/withSM/602748" "m_HH__pT_HH__n_Jet based reweighting of SM to ctthh1p0" "Reweighting to ctthh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 60 m_HH__pT_HH__n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/m_HH__pT_HH__n_Jet/withSM/602749" "m_HH__pT_HH__n_Jet based reweighting of SM to ctthhm0p5" "Reweighting to ctthhm0p5 [TTTF]"


# ./plot_rivet_reweighting.sh 10 n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet/withSM/602744" "n_Jet based reweighting of SM to cgghh0p5" "Reweighting to cgghh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 20 n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet/withSM/602745" "n_Jet based reweighting of SM to cgghh1p0" "Reweighting to cgghh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 30 n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet/withSM/602746" "n_Jet based reweighting of SM to cgghhm0p5" "Reweighting to cgghhm0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 40 n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet/withSM/602747" "n_Jet based reweighting of SM to ctthh0p5" "Reweighting to ctthh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 50 n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet/withSM/602748" "n_Jet based reweighting of SM to ctthh1p0" "Reweighting to ctthh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 60 n_Jet
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet/withSM/602749" "n_Jet based reweighting of SM to ctthhm0p5" "Reweighting to ctthhm0p5 [TTTF]"


# ./plot_rivet_reweighting.sh 10 n_Jet__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH/withSM/602744" "n_Jet__pT_HH based reweighting of SM to cgghh0p5" "Reweighting to cgghh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 20 n_Jet__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH/withSM/602745" "n_Jet__pT_HH based reweighting of SM to cgghh1p0" "Reweighting to cgghh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 30 n_Jet__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH/withSM/602746" "n_Jet__pT_HH based reweighting of SM to cgghhm0p5" "Reweighting to cgghhm0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 40 n_Jet__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH/withSM/602747" "n_Jet__pT_HH based reweighting of SM to ctthh0p5" "Reweighting to ctthh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 50 n_Jet__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH/withSM/602748" "n_Jet__pT_HH based reweighting of SM to ctthh1p0" "Reweighting to ctthh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 60 n_Jet__pT_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH/withSM/602749" "n_Jet__pT_HH based reweighting of SM to ctthhm0p5" "Reweighting to ctthhm0p5 [TTTF]"


# ./plot_rivet_reweighting.sh 10 n_Jet__pT_HH__m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH__m_HH/withSM/602744" "n_Jet__pT_HH__m_HH based reweighting of SM to cgghh0p5" "Reweighting to cgghh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 20 n_Jet__pT_HH__m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH__m_HH/withSM/602745" "n_Jet__pT_HH__m_HH based reweighting of SM to cgghh1p0" "Reweighting to cgghh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 30 n_Jet__pT_HH__m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH__m_HH/withSM/602746" "n_Jet__pT_HH__m_HH based reweighting of SM to cgghhm0p5" "Reweighting to cgghhm0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 40 n_Jet__pT_HH__m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH__m_HH/withSM/602747" "n_Jet__pT_HH__m_HH based reweighting of SM to ctthh0p5" "Reweighting to ctthh0p5 [TTTF]"
# ./plot_rivet_reweighting.sh 50 n_Jet__pT_HH__m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH__m_HH/withSM/602748" "n_Jet__pT_HH__m_HH based reweighting of SM to ctthh1p0" "Reweighting to ctthh1p0 [TTTF]"
# ./plot_rivet_reweighting.sh 60 n_Jet__pT_HH__m_HH
# ./save_rivet_plots.sh -d "13TeV/TTTF/n_Jet__pT_HH__m_HH/withSM/602749" "n_Jet__pT_HH__m_HH based reweighting of SM to ctthhm0p5" "Reweighting to ctthhm0p5 [TTTF]"


# add also 14 TeV validation plots
# cp MY_HHBBTT_ANALYSIS.plot.13TeVvalidation MY_HHBBTT_ANALYSIS.plot
# sleep 2

# rivet-mkhtml -o rivet_plots MyOutput_HHBBTT_MCGen_14TeV_reduced_000459_TTTF14TeVvalidation.yoda.gz:"Title=SM (14 TeV)":"LineColor=${COLORS[0]}" MyOutput_HHBBTT_reduced_600459_cHHH01d0_TTTF_14TeVvalidation.yoda.gz:"Title=SM (13 TeV)":"LineColor=${COLORS[1]}"
# python correct_plot_files.py --TeV "13"
# ./save_rivet_plots.sh -d "14TeV/validation/SM" "Sample generation validation from SM samples at 13 and 14 TeV" "Validation: SM"

# rivet-mkhtml -o rivet_plots MyOutput_HHBBTT_MCGen_14TeV_reduced_000044_TTTF14TeVvalidation.yoda.gz:"Title=EFT \$ggHH\$ 0.5 (14 TeV)":"LineColor=${COLORS[0]}" MyOutput_HHBBTT_reduced_602744_cgghh0p5_TTTF_14TeVvalidation.yoda.gz:"Title=EFT \$ggHH\$ 0.5 (13 TeV)":"LineColor=${COLORS[1]}"
# python correct_plot_files.py --TeV "13"
# ./save_rivet_plots.sh -d "14TeV/validation/000044" "Sample generation validation from SM samples at 13 and 14 TeV" "Validation: EFT ggHH 0.5"

# rivet-mkhtml -o rivet_plots MyOutput_HHBBTT_MCGen_14TeV_reduced_000045_TTTF14TeVvalidation.yoda.gz:"Title=EFT \$ggHH\$ 1.0 (14 TeV)":"LineColor=${COLORS[0]}" MyOutput_HHBBTT_reduced_602745_cgghh1p0_TTTF_14TeVvalidation.yoda.gz:"Title=EFT \$ggHH\$ 1.0 (13 TeV)":"LineColor=${COLORS[1]}"
# python correct_plot_files.py --TeV "13"
# ./save_rivet_plots.sh -d "14TeV/validation/000045" "Sample generation validation from SM samples at 13 and 14 TeV" "Validation: EFT ggHH 1.0"

# rivet-mkhtml -o rivet_plots MyOutput_HHBBTT_MCGen_14TeV_reduced_000048_TTTF14TeVvalidation.yoda.gz:"Title=EFT \$ttHH\$ 1.0 (14 TeV)":"LineColor=${COLORS[0]}" MyOutput_HHBBTT_reduced_602748_ctthh1p0_TTTF_14TeVvalidation.yoda.gz:"Title=EFT \$ttHH\$ 1.0 (13 TeV)":"LineColor=${COLORS[1]}"
# python correct_plot_files.py --TeV "13"
# ./save_rivet_plots.sh -d "14TeV/validation/000048" "Sample generation validation from SM samples at 13 and 14 TeV" "Validation: EFT ttHH 1.0"

#################################################