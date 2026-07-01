#!/bin/bash

cd /home/fr/fr_jp342/my-hhbbtt-analysis-project/

export ALRB_localConfigDir="/etc/hepix/sh/GROUP/zp/alrb";
export ATLAS_LOCAL_ROOT_BASE=/cvmfs/atlas.cern.ch/repo/ATLASLocalRootBase;
source $ATLAS_LOCAL_ROOT_BASE/user/atlasLocalSetup.sh;
# return $?

asetup 23.6.48,AthGeneration
source setupRivet

echo ""
echo Checking rivet version:
rivet --version
echo ""


./run_athena_reweighting.sh $1 $2