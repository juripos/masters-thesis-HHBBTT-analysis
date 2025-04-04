#!/bin/bash

rivet-mkhtml MyOutput_TRUEHH_600459.yoda.gz:"Title=SM" MyOutput_TRUEHH_602744.yoda.gz:"Title=cgghh0p5"

# # Define file names (can be .yoda or .yoda.gz)
# FILES=("MyOutput_1.yoda.gz" "MyOutput_with_different_title_2.yoda.gz" "MyOutput_3.yoda.gz")

# # Define corresponding titles
# TITLES=("M1" "M2" "M3")

# # Check that the number of files matches the number of titles
# if [ "${#FILES[@]}" -ne "${#TITLES[@]}" ]; then
#     echo "Error: The number of files and titles must match."
#     exit 1
# fi

# # Construct rivet-mkhtml command arguments
# ARGS=()
# for i in "${!FILES[@]}"; do
#     ARGS+=("${FILES[$i]}:Title=${TITLES[$i]}")
# done

# # Run the command
# echo "${ARGS[@]}"
