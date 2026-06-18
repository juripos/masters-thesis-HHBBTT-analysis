#!/bin/bash

### Info ###############
# this rivet version is currently used for plotting - together with correct_plot_files.py
# the newest version of rivet (4.1.2) would have some of the issues fixed, 
# but this setup is already ready to use
########################

cd /home/fr/fr_jp342/my-hhbbtt-analysis-project/

setupATLAS
asetup 23.6.48,AthGeneration
source setupRivet

echo ""
echo Checking rivet version:
rivet --version
echo ""


alias build_rivet=". ./build_rivet.sh"
alias plot_rivet=". ./plot_rivet.sh"
alias save_rivet_plots=". ./save_rivet_plots.sh"
alias export_rivet_plots=". ./export_rivet_plots.sh"
alias plot_rivet_reweighting=". ./plot_rivet_reweighting.sh"
alias run_athena=". ./run_athena.sh"
alias run_athena_reweighting=". ./run_athena_reweighting.sh"
alias build_and_run_all=". ./build_and_run_all.sh"
