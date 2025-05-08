#!/bin/bash

cd ~/my-hhbbtt-analysis-project/

setupATLAS
asetup 23.6.40,AthGeneration
source setupRivet

echo ""
echo Checking rivet version:
rivet --version
echo ""

# Instead of the following aliasses, I could put all the sctipts in ~/bin and append that to PATH
# But I wanted changes in these bash scripts to be tracked, so I decided to do it like this.
# Besides that, doing so is usefull since the execution of these scripts should only work inside
# the my-hhbbtt-analysis-project/ folder anyways (which corresponds to the files location).
alias build_rivet=". ./build_rivet.sh"
alias plot_rivet=". ./plot_rivet.sh"
alias save_rivet_plots=". ./save_rivet_plots.sh"
