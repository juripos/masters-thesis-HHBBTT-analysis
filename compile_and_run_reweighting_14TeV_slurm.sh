#!/bin/bash

### Inputs: #################################
# -n:  forces a user defined number of events to be processed for each file
# -a:  can be used to provide the Analysis Options in a string like "TTTF" for TRUE TRUE TRUE FALSE
# -x:  Can be used to provide the rw. var. name (allways in combination with -r)
#      Default: "3D_EFT_14TeV", can provide e.g. "3D_EFT_14TeV_nJet", see ANALYSIS.cc
# $1:  Reference numbers that should be executed (e.g. 123456[78] to execute all.)
#############################################

### Numbers correspond to: ##################
# "000044"   #1
# "000045"   #2
# "000046"   #3
# "000047"   #4
# "000048"   #5
# "000049"   #6
# "000091"   #7
# "000093"   #8
#############################################

### Inputs handling: #######################################################################
PositionCount=0
# unsetting all option arguments, for being able to use default values instead
unset n
unset r
unset a
unset x
while getopts ":n:r:a:x:" opt; do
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
        x)
            echo "-x was triggered, Parameter: $OPTARG" >&2
            x="$OPTARG"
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

# provide default values
x=${x:-3D_EFT_14TeV}
echo done processing arguments: n=${n:-none}, r=${r:-none}, a=${a:-none}, x=${x:-none}, v=${v:-none} positional args = $@

# only here, r is always set!
# # x canot be set when r is not
# if [[ -n "$x" && -z "$r" ]]; then
#     echo "Error: option 'x' requires 'r'." >&2
#     exit 1
# fi
############################################################################################
if [ -n "$r" ]; then
    echo "Error: the reweighting flagg '-r' should not be provided here"
    exit 1
fi

if [ "$#" -ne 1 ]; then
    echo "Error: Exactly one argument required!"
    exit 1
fi
input1=$1

echo checking if rivet is active:
rivet --version

# Ending:
AnaOptions=${a:-TTTF}

# Directory and pattern to check
OUTDIR="/work/classic/fr_jp342-event_generation/rivet_run/000459"
PATTERN="MyOutput_HHBBTT_MCGen_14TeV_000459_*_${AnaOptions}_*${x}.yoda.gz"

# Reweighting samples:
PossibleReweightingSamples=( "000044" "000045" "000046" "000047" "000048" "000049" "000091" "000093" )
ReweightingSamples=()
for (( i=0; i<${#input1}; i++ )); do
    char="${input1:$i:1}"
    char=$(( $char - 1 ))
    ReweightingSamples+=("${PossibleReweightingSamples[$char]}")
done
echo Running for these samples: ${ReweightingSamples[@]}

# Ask if it should be compiled
read -p "Should the rutine be compiled first? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo Compiling the routine once:
    echo "/cvmfs/sft.cern.ch/lcg/releases/gcc/11.3.0-de683/x86_64-el9/bin/g++ -std=c++17 -o "RivetMY_HHBBTT_ANALYSIS.so" -shared -fPIC -DNDEBUG -I/home/fr/fr_jp342/rivet_installation_411/hdf5-1.14.6/src/H5FDsubfiling -I/home/fr/fr_jp342/rivet_installation_411/local/include -I/usr/include   -pedantic -Wall -Wunused-variable -Wno-long-long -Wno-format -Werror=delete-non-virtual-dtor -fopenmp -std=c++17 -O2   -ldl -lfastjet -lfastjetcontribfragile -lfastjetplugins -lfastjettools -lhdf5 -lhdf5_hl -lHepMC3 -lHepMC3search -L/home/fr/fr_jp342/rivet_installation_411/local/lib -L/home/fr/fr_jp342/rivet_installation_411/local/lib64 -lm -lsiscone -lsiscone_spherical -lsz -lYODA -lz -Wl,--no-as-needed  -lRivet    MY_HHBBTT_ANALYSIS.cc"
    /cvmfs/sft.cern.ch/lcg/releases/gcc/11.3.0-de683/x86_64-el9/bin/g++ -std=c++17 -o "RivetMY_HHBBTT_ANALYSIS.so" -shared -fPIC -DNDEBUG -I/home/fr/fr_jp342/rivet_installation_411/hdf5-1.14.6/src/H5FDsubfiling -I/home/fr/fr_jp342/rivet_installation_411/local/include -I/usr/include   -pedantic -Wall -Wunused-variable -Wno-long-long -Wno-format -Werror=delete-non-virtual-dtor -fopenmp -std=c++17 -O2   -ldl -lfastjet -lfastjetcontribfragile -lfastjetplugins -lfastjettools -lhdf5 -lhdf5_hl -lHepMC3 -lHepMC3search -L/home/fr/fr_jp342/rivet_installation_411/local/lib -L/home/fr/fr_jp342/rivet_installation_411/local/lib64 -lm -lsiscone -lsiscone_spherical -lsz -lYODA -lz -Wl,--no-as-needed  -lRivet    MY_HHBBTT_ANALYSIS.cc
fi

# Ask for proceeding, since the compilation might have failed
read -p "Proceed and submit jobs to slurm? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Proceeding..."
    # Continue with the rest of your script
else
    echo "Aborting..."
    exit 1
fi

# Remove old files if they exist
if compgen -G "$OUTDIR/$PATTERN" > /dev/null; then
    ls -v $OUTDIR/$PATTERN
    read -p "Found old output files (see above), remove them? (y/n): " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo removing old output files
        rm $OUTDIR/$PATTERN
    fi
else
    echo "No old output files with the Analysis Options ${AnaOptions}${x} found in $OUTDIR"
fi

# Number of iterations = number of samples
NITER=${#ReweightingSamples[@]}

# Function: wait until all job logs contain "waiting..."
wait_for_jobs() {
    local jobids=("$@")
    echo "Waiting for jobs: ${jobids[*]}"

    while true; do

        job_count=$(squeue | wc -l)
        # "1" means only the headers are printed by squeue
        if [ "$job_count" -eq "1" ]; then
            echo "Error: the jobs might have failed or might have gotten canceled"
            exit 1
        fi

        all_ready=true
        for jid in "${jobids[@]}"; do
            logfile="slurm-${jid}.out"
            if [[ ! -f "$logfile" ]]; then
                all_ready=false
                break
            fi
            if ! grep -q "waiting..." "$logfile"; then
                all_ready=false
                break
            fi
        done

        if $all_ready; then
            echo "All jobs reached 'waiting...'"
            break
        fi

        sleep 5
    done
}

for ((i=1; i<=NITER; i++)); do
    echo "=== Iteration $i/$NITER ==="

    # Edit the reweighting variable
    index=$(( i - 1 ))
    r=${ReweightingSamples[$index]}

    # # # if [[ $i -lt 6 ]]; then
    # echo skipping iter $i
    # continue
    # # # fi

    sed -i "s|#SBATCH --ntasks-per-node=.*|#SBATCH --ntasks-per-node=142|" submit_rivet_hepmc_to_slurm.sh
    sleep 3
    # Submit the three jobs
    jid1=$(sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -r "$r" -a "$a" -x "$x" 0 142     | awk '{print $4}')
    jid2=$(sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -r "$r" -a "$a" -x "$x" 0 142 142 | awk '{print $4}')
    jid3=$(sbatch submit_rivet_hepmc_to_slurm.sh -n "$n" -r "$r" -a "$a" -x "$x" 0 142 284 | awk '{print $4}')

    echo "Submitted jobs: $jid1 $jid2 $jid3"
    jobids_per_iter[$i]="$jid1 $jid2 $jid3"

    # Wait until all logs contain "waiting..."
    # wait_for_jobs "$jid1" "$jid2" "$jid3"
done

# jobids_per_iter[1]="2656282 2656283 2656284"
# jobids_per_iter[2]="2325169 2325170 2325171"
# jobids_per_iter[3]="2325173 2325174 2325175"
# jobids_per_iter[4]="2325176 2325177 2325178"
# jobids_per_iter[5]="2325179 2325180 2325181"

echo "All ${NITER} SM batches submitted"

# --- Keep track of job IDs per sample ---
declare -A sample_jobs
for ((i=1; i<=NITER; i++)); do
    sample="${ReweightingSamples[$((i-1))]}"
    sample_jobs[$sample]="${jobids_per_iter[$i]}"
done

echo "Checking logs and merging outputs..."

OUTBASE="/home/fr/fr_jp342/my-hhbbtt-analysis-project"
RUNDIR="/work/classic/fr_jp342-event_generation/rivet_run"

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

# Loop over all samples, wait for them to finish, and merge the outputs
for sample in ${ReweightingSamples[@]}; do
    echo "Processing sample $sample"

    # Wait for jobs linked to this sample
    IFS=' ' read -r -a jobids <<< "${sample_jobs[$sample]}"
    echo "  Waiting for job IDs: ${jobids[*]}"
    wait_for_done "${jobids[@]}"

    # Collect rivet outputs for this sample
    outputs=(${OUTDIR}/MyOutput_HHBBTT_MCGen_14TeV_000459_*_${AnaOptions}_${sample}${x}.yoda.gz)

    if [[ ${#outputs[@]} -eq 1 ]]; then
        echo "Error: no output files found for sample $sample, skipping..."
        continue
    fi

    logfile="${OUTBASE}/merge_and_reduce_reweighting_${AnaOptions}_${sample}${x}.out"
    echo "=== Starting merge+reduction for sample ${sample} ==="

    (
        outfile="${OUTBASE}/MyOutput_HHBBTT_MCGen_14TeV_000459_${AnaOptions}_${sample}${x}.yoda.gz"
        echo "  Merging ${#outputs[@]} files into $outfile"
        rivet-merge --pwd --assume-reentrant -e -o "$outfile" ${outputs[@]}
        echo "Merged into $outfile"

        outred="${OUTBASE}/MyOutput_HHBBTT_MCGen_14TeV_reduced_000459_${AnaOptions}_${sample}${x}.yoda.gz"
        yoda2yoda --unmatch '(.*/_.*|.*\[.*\].*|.*/n_Jet.*|.*/m_.*|.*/eta_HH|.*/dR.*|.*/cos.*|.*/HT_Jets|.*/MET.*)' $outfile $outred
        sleep 3
        rm ${outputs[@]}
    ) > $logfile 2>&1 &

    echo "Output written to $logfile"
done

wait
echo "Outputs merged and reduced."
