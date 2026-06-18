#!/bin/bash

### Info ###############
# this rivet version is not used anymore
########################

cd ~/my-hhbbtt-analysis-project/

setupATLAS
asetup 23.6.40,AthGeneration
source setupRivet

echo ""
echo Checking rivet version:
rivet --version
echo ""


alias build_rivet=". ./build_rivet.sh"
alias plot_rivet=". ./plot_rivet.sh"
alias save_rivet_plots=". ./save_rivet_plots.sh"
alias plot_rivet_reweighting=". ./plot_rivet_reweighting.sh"
alias run_athena=". ./run_athena.sh"
