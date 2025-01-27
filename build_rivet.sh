#!/bin/bash

arg1=${1:-"MY_HHBBTT_ANALYSIS"}

echo Given analysis name: $arg1
FILE=./$arg1.cc
if [[ -e $FILE ]]; then
    echo ""
else
    echo $FILE 'does not exist!'
    echo
    return
fi
rivet-build Rivet$arg1.so $arg1.cc
# echo If it worked, the analysis name should appear again here: 
# rivet --pwd --list-analyses | grep $arg1
# echo
# echo Done... :-\)
