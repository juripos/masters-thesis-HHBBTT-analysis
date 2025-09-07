#!/bin/bash

# Ending:
AnaOptions="TTTF"

# Directory and pattern to check
OUTDIR="/work/classic/fr_jp342-event_generation/rivet_run/000459"
PATTERN="MyOutput_HHBBTT_MCGen_14TeV_000459_4450000_${AnaOptions}_*.yoda.gz"

# Remove old files if they exist
if compgen -G "$OUTDIR/$PATTERN" > /dev/null; then
    echo "Found old output files, removing them:"
    ls -1 $OUTDIR/$PATTERN
    rm $OUTDIR/$PATTERN
else
    echo "No old output files with the Analysis Options ${AnaOptions} found in $OUTDIR"
fi

# Reweighting samples:
ReweightingSamples=( "000044" "000045" "000046" "000047" "000048" "000049" )

# How many iterations
NITER=6

# Function: wait until all job logs contain "waiting..."
wait_for_jobs() {
    local jobids=("$@")
    echo "Waiting for jobs: ${jobids[*]}"

    while true; do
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
        sleep 10
    done
}

for ((i=1; i<=NITER; i++)); do
    echo "=== Iteration $i/$NITER ==="

    # Edit the reweighting variable
    index=$(( i - 1 ))
    sed -i "s|REWEIGHTING=.*|REWEIGHTING=${ReweightingSamples[$index]}|" run_rivet_hepmc_14TeV.sh

    # Submit the three jobs
    jid1=$(sbatch submit_rivet_hepmc_to_slurm.sh 0 142     | awk '{print $4}')
    jid2=$(sbatch submit_rivet_hepmc_to_slurm.sh 0 142 142 | awk '{print $4}')
    jid3=$(sbatch submit_rivet_hepmc_to_slurm.sh 0 142 284 | awk '{print $4}')

    echo "Submitted jobs: $jid1 $jid2 $jid3"

    # Wait until all logs contain "waiting..."
    wait_for_jobs "$jid1" "$jid2" "$jid3"
done

echo "All ${NITER} SM batches submitted"

echo "Checking logs and merging outputs..."

OUTBASE="/home/fr/fr_jp342/my-hhbbtt-analysis-project"
RUNDIR="/work/classic/fr_jp342-event_generation/rivet_run"
AnaOptions="TTTF"

for sample in "${ReweightingSamples[@]}"; do
    echo "Processing sample $sample"

    # Find all slurm log files for this sample
    logs=$(grep -l "waiting done." slurm-*.out | xargs grep -l "$sample")

    if [[ -z "$logs" ]]; then
        echo "  No finished jobs found for $sample (no 'waiting done.' in logs)"
        continue
    fi

    echo "  Found finished jobs for $sample (logs: $logs)"

    # Collect rivet outputs for this sample
    outputs=(${RUNDIR}/000459/MyOutput_HHBBTT_MCGen_14TeV_000459_*_${AnaOptions}_${sample}.yoda.gz)

    if [[ ${#outputs[@]} -eq 0 ]]; then
        echo "  No Rivet output files found for $sample!"
        continue
    fi

    # Merge into one file
    outfile="${OUTBASE}/MyOutput_HHBBTT_MCGen_14TeV_000459_${AnaOptions}_${sample}.yoda.gz"
    echo "  Merging ${#outputs[@]} files -> $outfile"

    rivet-merge --pwd --assume-reentrant -e -o "$outfile" "${outputs[@]}"
done

echo "All merging steps finished."
