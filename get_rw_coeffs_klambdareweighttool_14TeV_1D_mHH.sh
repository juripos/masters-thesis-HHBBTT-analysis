#!/bin/bash

# Arrays
mhh_bin_arr=(250 270 290 310 330 350 370 390 410 430 450 490 530 570 610 650 700 750 800 850 900 1000 1200 1400 8000)

# Function to compute midpoints
get_midpoints() {
    local -n arr=$1
    local mids=()
    for ((i=0; i<${#arr[@]}-1; i++)); do
        mids+=($(echo "scale=6; (${arr[i]}+${arr[i+1]})/2" | bc -l))
    done
    echo "${mids[@]}"
}

# Midpoints
mhh_bin_midpoints=($(get_midpoints mhh_bin_arr))

# Sample IDs and coefficients
sample_ids=("000044" "000045" "000046" "000047" "000048" "000049" "000091" "000093")
coefficients_list=("1 1 0 0 0.5" "1 1 0 0 1" "1 1 0 0 -0.5" "1 1 0.5 0 0" "1 1 1 0 0" "1 1 -0.5 0 0" "1 1 0.5 0 0.5" "1 1 -0.5 0 0.5")

# Paths
JSON_FILE="/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_14TeV_1D_mHH/ACoefs/HEFT/HLLHC/ACoefs.json"
SCRIPT="/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_14TeV_1D_mHH/GetAcoefsFromJson.py"
OUTDIR="/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_inputs"

mkdir -p "$OUTDIR"

# Function that processes one sample ID
process_sample() {
    local id="$1"
    local coefficients="$2"

    local outputname="${OUTDIR}/$((10#$id))_m_HH_3Dbinning.txt"
    echo "[$id] Writing $outputname ..."
    : > "$outputname"

    for mhh in "${mhh_bin_midpoints[@]}"; do
        key=$(printf "%.3f" "$mhh")

        result=$(python3 "$SCRIPT" \
            --json "$JSON_FILE" \
            --mhh "$mhh" \
            --poly chhh_ctth_ctthh_cggh_cgghh_NLO_14TeV \
            --EFT HEFT \
            --coefficients $coefficients \
            --coefficients_ref 1 1 0 0 0 \
            | grep 'EFT weight' | awk '{print substr($0, 14)}')

        if [ $? -ne 0 ] || [ -z "$result" ]; then
            result="ERROR"
        fi

        echo "$key $result" >> "$outputname"
    done
    echo "[$id] Done."
}

# Launch one job per output file
for idx in "${!sample_ids[@]}"; do
    process_sample "${sample_ids[$idx]}" "${coefficients_list[$idx]}" &
done

# Wait for all background jobs
wait
echo "All jobs finished."
