#!/bin/bash

#############################################################
# input:      Number of (latest) saved plots to export
#############################################################


if [ "$#" -ne 1 ]; then
    echo "Error: Exactly one argument required!"
else
    echo "perfect: $1"
    
    # Set base paths and date
    DEST_FOLDER=~/my-hhbbtt-analysis-project/rivet_plots_export/

    
    rm -r rivet_plots_export/*

    # Perform the copy
    cp -r `ls -t -d rivet_plots_saved/*/ | head -"$1"` $DEST_FOLDER
    echo "Copied to $DEST_FOLDER"

    # copy the index.html part
    head -n 57 rivet_plots_saved/index.html > ${DEST_FOLDER}index.html

    ## Claude ###############
    # Input file
    input_file="rivet_plots_saved/index.html"
    # Pattern to search for
    pattern=$(ls -t -d rivet_plots_saved/*/ | head -"$1" | tail -1 | xargs basename)
    echo "pattern: $pattern"
    # Output file
    output_file="${DEST_FOLDER}index.html"
    # Find the first occurrence of the pattern and print everything from there to the end
    sed -n "/$pattern/,\$p" "$input_file" >> "$output_file"
    echo "The content from the first match of '$pattern' to the end has been written to '$output_file'."


    ## todo: ###############
    # scp to the website

fi
