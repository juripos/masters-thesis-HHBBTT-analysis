#!/bin/bash

if [ "$#" -ne 2 ]; then
    echo "Error: Exactly two arguments required by plot_and_save_for_brian! 1. title for m_bb histogram (taken from plotting_output_600459.csv), 2. analysis output code e.g. TTT or TFF"
else
    plot_rivet "$1" "$2"

    save_rivet_plots "For Wonho Jang (Brian): plotting different configurations of m_bb, where the Momentum of all particles that don't stam from Higgs was substracted.\n  This time: $1"

fi