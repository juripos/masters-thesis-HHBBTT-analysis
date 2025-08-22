#!/bin/bash

### example command: ########################
# athena local_jO_000044.py > athena_output/terminal_out_000044.log 2>&1 &
#############################################

### The corresponding jO names are: #########
# (local_jO_000459     # 0)
# local_jO_000044     # 1
# local_jO_000045     # 2
# local_jO_000046     # 3
# local_jO_000047     # 4
# local_jO_000048     # 5
# local_jO_000049     # 6
#############################################

### Inputs: #################################
# $1:  Reference numbers that should be executed (e.g. 0123456 to execute all.)

# OBS: The execution details are ONLY controlled by the local_jOs 
#############################################

### Handling: ###############################
# jobs            display running jobs
# fg %1           bring 1st job in foreground
# kill -TERM %1   to kill the 1st job
#############################################

identifier0="000459"
identifier1="000044"
identifier2="000045"
identifier3="000046"
identifier4="000047"
identifier5="000048"
identifier6="000049"
# Store the first input in a regular variable
input1="$1"

JOBS=()
OUTPUTS=()
for (( i=0; i<${#input1}; i++ )); do
    char="${input1:$i:1}"
    id="identifier"$char
    JOBS+=("local_jO_${!id}.py")
    OUTPUTS+=("athena_output/terminal_out_${!id}.log")
done
echo Jobs: "${JOBS[@]}"
echo Outputs: "${OUTPUTS[@]}"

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

# wait
