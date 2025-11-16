#!/bin/bash

### Inputs: ###
# -n and -a are allowed:
# -n:  forces a user defined number of events to be processed for each file
# -r:  option for providing the reweightingNr.
# -a:  Can be used to provide the Analysis Options in a string.
#      Default: "TTTF" for TRUE TRUE TRUE FALSE
###############

# Ask if it should be compiled, saves time if not needed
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
    exit 0
fi

### Inputs handling: #######################################################################
PositionCount=0
# unsetting all option arguments, for being able to use default values instead
unset n
unset r
unset a
while getopts ":n:r:a:" opt; do
    case $opt in
        # 'n:' in the string above tells that n takes an option argument
        n)
            echo "-n was triggered, Parameter: $OPTARG" >&2
            n=$OPTARG
            ((++PositionCount))  # needs to be increased by 1 for the argument
            ;;
        r)
            echo "-r was triggered, Parameter: $OPTARG" >&2
            r=$OPTARG
            ((++PositionCount))
            ;;
        a)
            echo "-a was triggered, Parameter: $OPTARG" >&2
            a=$OPTARG
            ((++PositionCount))
            ;;
        # examples for options without an argument (flag / switch)
        # x)
        #     echo "-x was triggered" >&2
        #     ;;
        # y)
        #     echo "-y was triggered" >&2
        #     ;;
        \?)
            echo "Invalid option: -$OPTARG" >&2
            exit 1
            ;;
        # checks if there is an argument following for options with ":"
        :)
            echo "Option -$OPTARG requires an argument." >&2
            exit 1
            ;;
    esac

    # checks if the argument is valid i.e. not starting with "-"
    case $OPTARG in
        -*) echo "Option $opt needs a valid argument, but got $OPTARG"
        exit 1
        ;;
    esac
    ((++PositionCount))
done
# shift the positional arguments by the number of options + option arguments
shift $PositionCount
echo done processing arguments: n=${n:-none}, r=${r:-none}, a=${a:-none} positional args = $@
############################################################################################
if [ -n "$r" ]; then
    echo "Error: the reweighting flagg '-r' should not be provided here"
    exit 1
fi

# sed -i "0,/REWEIGHTING=.*/s|REWEIGHTING=.*|REWEIGHTING=0|" run_rivet_hepmc_14TeV.sh


sed -i "s|#SBATCH --ntasks-per-node=.*|#SBATCH --ntasks-per-node=142|" submit_rivet_hepmc_to_slurm.sh
sleep 3

jid1=$(sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 0 142     | awk '{print $4}')
jid2=$(sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 0 142 142 | awk '{print $4}')
jid3=$(sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 0 142 284 | awk '{print $4}')
echo "Submitted SM jobs: $jid1 $jid2 $jid3"
sleep 3
sed -i "s|#SBATCH --ntasks-per-node=.*|#SBATCH --ntasks-per-node=38|" submit_rivet_hepmc_to_slurm.sh
sleep 3
sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 1
sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 2
sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 3
sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 4
sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 5
sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 6
# sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 7
# sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -a "$a" 8

squeue
echo "Waiting for the jobs to finish, and then combine the SM outputs"

# Function: wait until all job logs contain "waiting done."
wait_for_done() {
    local jobids=("$@")
    while true; do
        all_done=true
        for jid in "${jobids[@]}"; do
            logfile="slurm-${jid}.out"
            if [[ ! -f "$logfile" ]]; then
                all_done=false
                break
            fi
            if ! grep -q "waiting done." "$logfile"; then
                all_done=false
                break
            fi
        done
        if $all_done; then
            echo "All jobs finished ('waiting done.')"
            break
        fi
        sleep 5
    done
}

sleep 10

wait_for_done $jid1 $jid2 $jid3

RUNDIR="/work/classic/fr_jp342-event_generation/rivet_run/000459"
OUTBASE="/home/fr/fr_jp342/my-hhbbtt-analysis-project"
AnaOptions=${a:-TTTF}
AnaOptions="${AnaOptions}14TeVvalidation"

# Collect only the correct non-reweighting SM outputs
outputs=(${RUNDIR}/MyOutput_HHBBTT_MCGen_14TeV_000459_*_${AnaOptions}.yoda.gz)

if [[ ${#outputs[@]} -eq 1 ]]; then  # there is one element in the array if it fails to find the output files
    echo "No output files found to merge!"
else
    logfile="${OUTBASE}/merge_and_reduce_SM_${AnaOptions}.out"
    echo "=== Starting merge+reduction for the SM sample ==="
    
    (
    outfile="${OUTBASE}/MyOutput_HHBBTT_MCGen_14TeV_000459_${AnaOptions}.yoda.gz"
    echo "Merging ${#outputs[@]} files into $outfile"
    rivet-merge --pwd --assume-reentrant -e -o "$outfile" ${outputs[@]}

    outred="${OUTBASE}/MyOutput_HHBBTT_MCGen_14TeV_reduced_000459_${AnaOptions}.yoda.gz"
    yoda2yoda --unmatch '(.*/_.*|.*\[.*\].*|.*/n_Jet.*|.*/m_.*|.*/eta_HH|.*/dR.*|.*/cos.*|.*/HT_Jets|.*/MET.*)' "$outfile" "$outred"
    sleep 3
    rm ${outputs[@]}
    ) > $logfile 2>&1 &
    
    echo "Output written to $logfile"
fi

wait
echo "Outputs merged and reduced."

# rivet-merge --pwd --assume-reentrant -e -o /home/fr/fr_jp342/my-hhbbtt-analysis-project/MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz /work/classic/fr_jp342-event_generation/rivet_run/000459/*
