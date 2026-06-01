#!/bin/bash

# Arrays
mhh_bin_arr=(250 270 290 310 330 350 370 390 410 430 450 490 530 570 610 650 700 750 800 850 900 1000 1200 1400 8000)
PtHHSyst_bin_arr=(0 20 40 70 100 140 200 290 420 4000)
PtHHSyst_bin_arr_bin2=(0 4000)
CosStar_bin_arr=(0 0.25 0.5 0.75 1.0)
CosStar_bin_arr_bin2=(0 1.0)
HTJets_bin_arr=(0 2200 10000)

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
PtHHSyst_bin_midpoints=($(get_midpoints PtHHSyst_bin_arr))
PtHHSyst_bin_midpoints_bin2=($(get_midpoints PtHHSyst_bin_arr_bin2))
CosStar_bin_midpoints=($(get_midpoints CosStar_bin_arr))
CosStar_bin_midpoints_bin2=($(get_midpoints CosStar_bin_arr_bin2))
HTJets_bin_midpoints=($(get_midpoints HTJets_bin_arr))

# Sample IDs and coefficients
sample_ids=("000044" "000045" "000046" "000047" "000048" "000049" "000091" "000093")
coefficients_list=("1 1 0 0 0.5" "1 1 0 0 1" "1 1 0 0 -0.5" "1 1 0.5 0 0" "1 1 1 0 0" "1 1 -0.5 0 0" "1 1 0.5 0 0.5" "1 1 -0.5 0 0.5")

# Paths
JSON_FILE="/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_14TeV_4D/ACoefs/HEFT/HLLHC/ACoefs.json"
SCRIPT="/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_14TeV_4D/GetAcoefsFromJson.py"
OUTDIR="/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_inputs"

mkdir -p "$OUTDIR"

# Function that processes one sample ID
process_sample() {
    local id="$1"
    local coefficients="$2"

    local outputname="${OUTDIR}/$((10#$id))_4D_EFT_14TeV.txt"
    echo "[$id] Writing $outputname ..."
    : > "$outputname"

    # HT bin 1
    ht="${HTJets_bin_midpoints[0]}"
    for mhh in "${mhh_bin_midpoints[@]}"; do
        for pt in "${PtHHSyst_bin_midpoints[@]}"; do
            for cos in "${CosStar_bin_midpoints[@]}"; do
                if (( $(echo "$ht < 2200" | bc -l) )); then
                    key=$(printf "%.3f__%.3f__%.3f__bin1" "$mhh" "$pt" "$cos")
                else
                    key=$(printf "%.3f__%.3f__%.3f__bin2" "$mhh" "$pt" "$cos")
                fi


                result=$(python3 "$SCRIPT" \
                    --json "$JSON_FILE" \
                    --mhh "$mhh" \
                    --cos_star "$cos" \
                    --pthh "$pt" \
                    --ht_jets "$ht" \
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
        done
    done


    # HT bin2
    ht="${HTJets_bin_midpoints[1]}"
    for mhh in "${mhh_bin_midpoints[@]}"; do
        for pt in "${PtHHSyst_bin_midpoints_bin2[@]}"; do
            for cos in "${CosStar_bin_midpoints_bin2[@]}"; do
                if (( $(echo "$ht < 2200" | bc -l) )); then
                    key=$(printf "%.3f__%.3f__%.3f__bin1" "$mhh" "$pt" "$cos")
                else
                    key=$(printf "%.3f__%.3f__%.3f__bin2" "$mhh" "$pt" "$cos")
                fi


                result=$(python3 "$SCRIPT" \
                    --json "$JSON_FILE" \
                    --mhh "$mhh" \
                    --cos_star "$cos" \
                    --pthh "$pt" \
                    --ht_jets "$ht" \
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
        done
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
