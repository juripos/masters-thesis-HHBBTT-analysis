#!/bin/bash

### example: ############
# rivet-mkhtml MyOutput_TRUEHH_600459.yoda.gz:"Title=SM" MyOutput_TRUEHH_602744.yoda.gz:"Title=cgghh0p5"
#########################

# Define file names (can be .yoda or .yoda.gz)
FILES=("MyOutput_HHBBTT_600459_cHHH01d0_TTT_test.yoda.gz" "MyOutput_HHBBTT_602747_ctthh0p5_TTT_test.yoda.gz" "MyOutput_HHBBTT_602748_ctthh1p0_TTT_test.yoda.gz" "MyOutput_HHBBTT_602749_ctthhm0p5_TTT_test.yoda.gz")

# Define corresponding titles
TITLES=("SM" "ctthh0p5" "ctthh1p0" "ctthhm0p5")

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
    rivet-mkhtml ${ARGS[@]}
fi

echo Done.
