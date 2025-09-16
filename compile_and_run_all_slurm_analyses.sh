#!/bin/bash

# Ask if it should be compiled
read -p "Should the rutine be compiled first? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo Compiling the routine once:
    echo "/cvmfs/sft.cern.ch/lcg/releases/gcc/11.3.0-de683/x86_64-el9/bin/g++ -std=c++17 -o "RivetMY_HHBBTT_ANALYSIS.so" -shared -fPIC -DNDEBUG -I/home/fr/fr_jp342/rivet_installation_411/hdf5-1.14.6/src/H5FDsubfiling -I/home/fr/fr_jp342/rivet_installation_411/local/include -I/usr/include   -pedantic -Wall -Wunused-variable -Wno-long-long -Wno-format -Werror=delete-non-virtual-dtor -fopenmp -std=c++17 -O2   -ldl -lfastjet -lfastjetcontribfragile -lfastjetplugins -lfastjettools -lhdf5 -lhdf5_hl -lHepMC3 -lHepMC3search -L/home/fr/fr_jp342/rivet_installation_411/local/lib -L/home/fr/fr_jp342/rivet_installation_411/local/lib64 -lm -lsiscone -lsiscone_spherical -lsz -lYODA -lz -Wl,--no-as-needed  -lRivet    MY_HHBBTT_ANALYSIS.cc"
    /cvmfs/sft.cern.ch/lcg/releases/gcc/11.3.0-de683/x86_64-el9/bin/g++ -std=c++17 -o "RivetMY_HHBBTT_ANALYSIS.so" -shared -fPIC -DNDEBUG -I/home/fr/fr_jp342/rivet_installation_411/hdf5-1.14.6/src/H5FDsubfiling -I/home/fr/fr_jp342/rivet_installation_411/local/include -I/usr/include   -pedantic -Wall -Wunused-variable -Wno-long-long -Wno-format -Werror=delete-non-virtual-dtor -fopenmp -std=c++17 -O2   -ldl -lfastjet -lfastjetcontribfragile -lfastjetplugins -lfastjettools -lhdf5 -lhdf5_hl -lHepMC3 -lHepMC3search -L/home/fr/fr_jp342/rivet_installation_411/local/lib -L/home/fr/fr_jp342/rivet_installation_411/local/lib64 -lm -lsiscone -lsiscone_spherical -lsz -lYODA -lz -Wl,--no-as-needed  -lRivet    MY_HHBBTT_ANALYSIS.cc
fi

read -p "Proceed and submit jobs to slurm? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Proceeding..."
    # Continue with the rest of your script
else
    echo "Aborting..."
    exit 1
fi

sed -i "0,/REWEIGHTING=.*/s|REWEIGHTING=.*|REWEIGHTING=0|" run_rivet_hepmc_14TeV.sh


sed -i "s|#SBATCH --ntasks-per-node=.*|#SBATCH --ntasks-per-node=142|" submit_rivet_hepmc_to_slurm.sh
sbatch submit_rivet_hepmc_to_slurm.sh 0 142
sbatch submit_rivet_hepmc_to_slurm.sh 0 142 142
sbatch submit_rivet_hepmc_to_slurm.sh 0 142 284
sleep 3
sed -i "s|#SBATCH --ntasks-per-node=.*|#SBATCH --ntasks-per-node=38|" submit_rivet_hepmc_to_slurm.sh
sbatch submit_rivet_hepmc_to_slurm.sh 1
sbatch submit_rivet_hepmc_to_slurm.sh 2
sbatch submit_rivet_hepmc_to_slurm.sh 3
sbatch submit_rivet_hepmc_to_slurm.sh 4
sbatch submit_rivet_hepmc_to_slurm.sh 5
sbatch submit_rivet_hepmc_to_slurm.sh 6

squeue
echo "Waiting for the jobs to finish, and then combine the SM outputs"

sleep 10
job_count=$(squeue | wc -l)

# "1" means only the headers are printed by squeue
while [ ! "$job_count" -eq "1" ]; do
    sleep 10
    job_count=$(squeue | wc -l)
done

RUNDIR="/work/classic/fr_jp342-event_generation/rivet_run/000459"
OUTBASE="/home/fr/fr_jp342/my-hhbbtt-analysis-project"
AnaOptions="TTTF"

# Collect only the correct non-reweighting outputs
outputs=(${RUNDIR}/MyOutput_HHBBTT_MCGen_14TeV_000459_*_${AnaOptions}.yoda.gz)

if [[ ${#outputs[@]} -eq 1 ]]; then  # there is one element in the array if it fails to find the output files
    echo "No output files found to merge!"
else
    outfile="${OUTBASE}/MyOutput_HHBBTT_MCGen_14TeV_000459_${AnaOptions}.yoda.gz"
    echo "Merging ${#outputs[@]} files into $outfile"
    rivet-merge --pwd --assume-reentrant -e -o "$outfile" ${outputs[@]}

    outred="${OUTBASE}/MyOutput_HHBBTT_MCGen_14TeV_reduced_000459_${AnaOptions}.yoda.gz"
    echo Reducing the output
    yoda2yoda --unmatch "(.*/_.*|.*\[.*\].*|.*/n_Jet.*|.*/m_.*|.*/eta_HH|.*/dR.*|.*/cos.*|.*/HT_Jets|.*/MET.*)" "$outfile" "$outred"
fi


# rivet-merge --pwd --assume-reentrant -e -o /home/fr/fr_jp342/my-hhbbtt-analysis-project/MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz /work/classic/fr_jp342-event_generation/rivet_run/000459/*
