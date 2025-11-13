#!/bin/bash
### complete plotting: (13 TeV) ################

./plot_rivet.sh 0
./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/SM" "Plotting a single sample [SM]" "Overview: SM [TTTF]"
./plot_rivet.sh 1
./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602744" "Plotting a single sample [cgghh0p5]" "Overview: cgghh0p5 [TTTF]"
./plot_rivet.sh 2
./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602745" "Plotting a single sample [cgghh1p0]" "Overview: cgghh1p0 [TTTF]"
./plot_rivet.sh 3
./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602746" "Plotting a single sample [cgghhm0p5]" "Overview: cgghhm0p5 [TTTF]"
./plot_rivet.sh 4
./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602747" "Plotting a single sample [ctthh0p5]" "Overview: ctthh0p5 [TTTF]"
./plot_rivet.sh 5
./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602748" "Plotting a single sample [ctthh1p0]" "Overview: ctthh1p0 [TTTF]"
./plot_rivet.sh 6
./save_rivet_plots.sh -d "13TeV/TTTF/singleSamples/602749" "Plotting a single sample [ctthhm0p5]" "Overview: ctthhm0p5 [TTTF]"


./plot_rivet.sh 0123
./save_rivet_plots.sh -d "13TeV/TTTF/cgghhVariations" "All variations of cgghh plotted together" "cgghh results [TTTF]"
./plot_rivet.sh 0456
./save_rivet_plots.sh -d "13TeV/TTTF/ctthhVariations" "All variations of ctthh plotted together" "ctthh results [TTTF]"


./plot_rivet_reweighting.sh -o remove 10
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw/withSM/602744" "Reweighting + SM for cgghh0p5" "Reweighting of cgghh0p5 [TTTF]"
./plot_rivet_reweighting.sh -o remove 20
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw/withSM/602745" "Reweighting + SM for cgghh1p0" "Reweighting of cgghh1p0 [TTTF]"
./plot_rivet_reweighting.sh -o remove 30
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw/withSM/602746" "Reweighting + SM for cgghhm0p5" "Reweighting of cgghhm0p5 [TTTF]"
./plot_rivet_reweighting.sh -o remove 40
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw/withSM/602747" "Reweighting + SM for ctthh0p5" "Reweighting of ctthh0p5 [TTTF]"
./plot_rivet_reweighting.sh -o remove 50
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw/withSM/602748" "Reweighting + SM for ctthh1p0" "Reweighting of ctthh1p0 [TTTF]"
./plot_rivet_reweighting.sh -o remove 60
./save_rivet_plots.sh -d "13TeV/TTTF/3Drw/withSM/602749" "Reweighting + SM for ctthhm0p5" "Reweighting of ctthhm0p5 [TTTF]"

#################################################