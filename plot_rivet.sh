#!/bin/bash

### example: ################################
# rivet-mkhtml MyOutput_TRUEHH_600459.yoda.gz:"Title=SM" MyOutput_TRUEHH_602744.yoda.gz:"Title=cgghh0p5"
#############################################

### The corresponding jO names are: #########
# local_jO_600459_cHHH01d0
# local_jO_602744_cgghh0p5
# local_jO_602745_cgghh1p0
# local_jO_602746_cgghhm0p5
# local_jO_602747_ctthh0p5
# local_jO_602748_ctthh1p0
# local_jO_602749_ctthhm0p5
#############################################

# if [ "$#" -ne 2 ]; then
#     echo "Error: Exactly two arguments required by plot_rivet! which are the title for the m_bb histogram and the code e.g. TTT or TFF"
# else
# echo "perfect: $1"

# python generate_plot_file.py "$1"

# Define file names (can be .yoda or .yoda.gz)
FILES=("MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz" "MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz")
# FILES=("MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz" "MyOutput_HHBBTT_602744_cgghh0p5_TTT.yoda.gz" "MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz" "MyOutput_HHBBTT_602746_cgghhm0p5_TTT.yoda.gz")

# Define corresponding titles
TITLES=("SM" "cgghh1p0")

# Check that the number of files matches the number of titles
if [ "${#FILES[@]}" -ne "${#TITLES[@]}" ]; then
    echo "Error: The number of files and titles does not match."
    echo "Skipping rivet-mkhtml..."
else
    # Construct rivet-mkhtml command arguments
    ARGS=()
    for i in "${!FILES[@]}"; do
        ARGS+=(${FILES[$i]}:"Title=${TITLES[$i]}")
    done

    # Run the command
    rivet-mkhtml -o "rivet_plots" ${ARGS[@]}
fi

# rm MY_HHBBTT_ANALYSIS.plot
echo Done.

# fi