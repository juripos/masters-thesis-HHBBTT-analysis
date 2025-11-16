#!/bin/bash

### example command: ########################
# athena local_jO_602744_cgghh0p5.py > athena_output/terminal_out_602744.log 2>&1 &
#############################################

### The corresponding jO names are: #########
# local_jO_600459_cHHH01d0     # 0
# local_jO_602744_cgghh0p5     # 1
# local_jO_602745_cgghh1p0     # 2
# local_jO_602746_cgghhm0p5    # 3
# local_jO_602747_ctthh0p5     # 4
# local_jO_602748_ctthh1p0     # 5
# local_jO_602749_ctthhm0p5    # 6
#############################################

### Inputs: #################################
# $1:  Reference numbers that should be executed (e.g. 123456 to execute all.)
# $2:  Reweighting variables (e.g. pT_HH__m_HH)

# OBS: The execution details are controlled by the local_jOs 
#############################################

### Handling: ###############################
# jobs            display running jobs
# fg %1           bring 1st job in foreground
# kill -TERM %1   to kill the 1st job
#############################################

identifier1="602744_cgghh0p5"
identifier2="602745_cgghh1p0"
identifier3="602746_cgghhm0p5"
identifier4="602747_ctthh0p5"
identifier5="602748_ctthh1p0"
identifier6="602749_ctthhm0p5"

if [ "$#" -ne 2 ]; then
    echo "Error: Exactly two argument required!"
else

    # Store the first input in a regular variable
    input1="$1"

    JOBS=()
    OUTPUTS=()
    # Iterate using indices
    for (( i=0; i<${#input1}; i++ )); do
        char="${input1:$i:1}"
        id="identifier"$char

        current_jO_file="local_jO_600459_cHHH01d0_${!id%%_*}.py"

        # deleting line 23
        sed -i "23d" $current_jO_file
        # inserting new line 23
        sed -i "23ireweightingVars = '$2'  # pT_HH__m_HH or n_Jet" $current_jO_file

        JOBS+=($current_jO_file)
        OUTPUTS+=("athena_output/terminal_out_600459_${!id%%_*}__$2.log")
    done
    echo "${JOBS[@]}"
    echo "${OUTPUTS[@]}"

    # Check that the arrays are the same length
    if [ "${#JOBS[@]}" -ne "${#OUTPUTS[@]}" ]; then
        echo "Error: Arrays are not the same length!"
    else
        # Iterate using indices
        for ((i=0; i<${#JOBS[@]}; i++)); do
            # echo ${JOBS[i]} > ${OUTPUTS[i]} 2>&1 &
            athena ${JOBS[i]} > ${OUTPUTS[i]} &  # 2>&1
        done
    fi

    # read -p "Wait until jobs finished and reduce the .yoda output (the newest ${#JOBS[@]} by then will be affected)? (y/n): " -n 1 -r
    # echo ""
    # if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo Waiting for the processes to finish, then reducing the output files
        wait

        for i in $(ls -1t MyOutput_HHBBTT_60* | head -n "${#JOBS[@]}"); do
            yoda2yoda --unmatch "(.*/_.*|.*\[.*\].*|.*/n_Jet.*|.*/m_.*|.*/eta_HH|.*/dR.*|.*/cos.*|.*/HT_Jets|.*/MET.*)" $i ${i%%_60*}_reduced_${i#MyOutput_HHBBTT_}
        done
    # else
    #     echo Exiting the run skript.
    # fi
fi

