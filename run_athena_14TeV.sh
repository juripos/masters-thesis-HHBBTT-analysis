#!/bin/bash

### example command: ########################
# athena local_jO_000044.py > athena_output/terminal_out_000044.log 2>&1 &
############################################s#

### Inputs: #################################
# $1:  Reference number that should be executed (e.g. 0 for SM, or 5 for ctthh1p0)
# $2:  Maximum number of jobs
#############################################

### Handling: ###############################
# jobs            display running jobs
# fg %1           bring 1st job in foreground
# kill -TERM %1   to kill the 1st job
#############################################

identifier0="000459_SM"
identifier1="000044_cgghh0p5"
identifier2="000045_cgghh1p0"
identifier3="000046_cgghhm0p5"
identifier4="000047_ctthh0p5"
identifier5="000048_ctthh1p0"
identifier6="000049_ctthhm0p5"

if [ "$#" -ne 2 ]; then
    echo "Error: Exactly two arguments required!"
else
    echo "Start time: $(date)"
    start_time=$(date +%s)

    DIR="/work/classic/fr_jp342-event_generation/athena_run"
    InputDir="/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events"

    # collect all jOs in a list, to remove them after running
    JOList=()
    ShellOutputs=()

    if [ $1 -gt 6 ]; then
        echo The input was invalid
        exit 1
    fi

    char="$1"
    id="identifier"$char
    id=${!id}
    echo "the following identifier has be identified: $id :), ID: ${id%%_*}, Name: ${id##*_}"

    # Determine the number of jobs, dependent on the sample size
    if [[ "${id%%_*}" == "000459" ]]; then
        NJobs="1050"
    else
        NJobs="95"
    fi
    if [ $NJobs -gt $2 ]; then
        NJobs=$2
    fi
    echo "Number of jobs: $NJobs"
    if [ -z "$NJobs" ]; then
        echo "Error: the scipt could not decide how many jobs ($JOBS) should be processed"
        exit 1
    fi

    # check if the output folder is empty
    if [ ! -z "$(ls -A ${DIR}/${id%%_*}/)" ]; then  # this has been validated and is working correctly
        echo "Warning: Some old outputfiles have been found and removed from ${DIR}/${id%%_*}/*."
        rm ${DIR}/${id%%_*}/*
    fi
    
    # collect the input files in a comma separated string
    InputFiles=""
    for f in "${InputDir}/${id%%_*}"/*; do
        InputFiles="${InputFiles:+$InputFiles, }'$f'"
    done
    echo The follwoing input files where found: $InputFiles

    echo The jO files are being created and the jobs are being submitted
    echo Time: $(date); elapsed=$(($(date +%s) - start_time))
    echo "Time elapsed: $((elapsed / 3600)):$(((elapsed % 3600) / 60)):$((elapsed % 60)) h"
    # Run many jobs for each number from input1
    for n in $(seq 1 $NJobs); do

        # Name of the current jO
        TheJO="${DIR}/jOs/local_jO_${id%%_*}_$(( ($n - 1) * 20000 )).py"
        # Place the jO in a testrun folder for small job numbers
        # This enables having tests and full runs run in parallel
        if [ $NJobs -lt 15 ]; then
            TheJO="${DIR}/jOs/testrun/local_jO_${id%%_*}_$(( ($n - 1) * 20000 )).py"
        fi

        # Name of the current file that collects the athena shell output
        ShellOutput="${DIR}/athena_output_logs/terminal_out_${id%%_*}_$(( ($n - 1) * 20000 )).log"
        if [ $NJobs -lt 15 ]; then
            ShellOutput="${DIR}/athena_output_logs/testrun/terminal_out_${id%%_*}_$(( ($n - 1) * 20000 )).log"
        fi
        
        # replace the IDENTIFYERNR space holder with the ID, replace the SkipEvents number, and replace the input files
        { sed -e "s|IDENTIFYERNR|${id%%_*}|g" -e "s|svcMgr.EventSelector.SkipEvents = .*|svcMgr.EventSelector.SkipEvents = $(( ($n - 1) * 20000 ))|" -e "s|'input_files'|${InputFiles}|" "local_jO_14TeV_template.py" > $TheJO; athena $TheJO > $ShellOutput; } &  # touch ${DIR}/${id%%_*}/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_$(( ($n - 1) * 20000 ))_TTTF.yoda.gz
        JOList+=("$TheJO")
    done

    # Wait for the processes to finish and delete the split files after combination
    wait
    echo Time: $(date); elapsed=$(($(date +%s) - start_time))
    echo "Time elapsed: $((elapsed / 3600)):$(((elapsed % 3600) / 60)):$((elapsed % 60)) h"

    OutputName="${DIR}/${id%%_*}/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_0_"
    OutputName=$(ls "$OutputName"*.yoda.gz)
    echo the output name was: ${OutputName}
    echo the output path was: ${OutputName%/*}
    echo the output ending was: ${OutputName##*_}
    yodamerge -j $NJobs -o /home/fr/fr_jp342/my-hhbbtt-analysis-project/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_${OutputName##*_} ${OutputName%/*}/*

    echo Time: $(date); elapsed=$(($(date +%s) - start_time))
    echo "Time elapsed: $((elapsed / 3600)):$(((elapsed % 3600) / 60)):$((elapsed % 60)) h"

    # Remove the jOs after running
    for jO in ${JOList[@]}; do
        rm $jO
    done

    # Remove the single job yoda files after running
    # rm ${OutputName%/*}/*

    echo End time: $(date); elapsed=$(($(date +%s) - start_time))
    echo "Total elapsed time: $((elapsed / 3600)):$(((elapsed % 3600) / 60)):$((elapsed % 60)) h"

fi
