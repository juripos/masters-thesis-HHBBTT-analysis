#!/bin/bash

### Info ###############
# this rivet version is currently used for running the analysis
########################

cd /home/fr/fr_jp342/my-hhbbtt-analysis-project/

#### for the local installation: ################################################################

echo sourcing...

# source /cvmfs/sft.cern.ch/lcg/releases/LCG_105/ROOT/6.30.02/x86_64-el9-gcc13-opt/ROOT-env.sh
source /cvmfs/sft.cern.ch/lcg/releases/LCG_104/ROOT/6.28.04/x86_64-el9-gcc11-opt/ROOT-env.sh
# export PATH=/cvmfs/sft.cern.ch/lcg/external/texlive/2023/bin/x86_64-linux:$PATH
export PATH=/cvmfs/sft.cern.ch/lcg/external/texlive/2021/bin/x86_64-linux:$PATH
source /home/fr/fr_jp342/rivet_installation_411/local/rivetenv.sh

echo ""
echo Checking rivet version:
rivet --version
echo ""

alias build_rivet=". ./build_rivet.sh"
alias save_rivet_plots=". ./save_rivet_plots.sh"

echo Check if any old output files exist:
ls /work/classic/fr_jp342-event_generation/rivet_run/000*/* 2> /dev/null
echo
echo If any existed, delete them!

#################################################################################################


#### from container: ############################################################################
#
# singularity run -B /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc -B /work/classic/fr_jp342-event_generation/rivet_run -B /work/classic/fr_jp342-event_storage/000459 -i docker://hepstore/rivet:4.1.1 /bin/bash -c \
# "alias build_rivet='. ./build_rivet.sh'; /bin/bash"
#
# # checking the rivet --version does not work from the -c commands for some reason
#
#################################################################################################
