#!/bin/bash

if [ "$#" -ne 2 ]; then
    echo "Error: Exactly two arguments required by plot_and_save_for_brian! 1. title for m_bb histogram, 2. analysis output code e.g. TTT or TFF"
else
    plot_rivet "$1" "$2"

    save_rivet_plots "For Brian: plotting different configurations of m_bb.\n  This time: $1"

fi