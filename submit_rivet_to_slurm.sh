#!/bin/bash

#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=38
#SBATCH --cpus-per-task=1
#SBATCH --time=02:30:00
#SBATCH --mem=100gb
# export THE_JOB_ID=${SLURM_JOB_ID}

./helper_run_athena_14TeV_slurm.sh 3

# expected: (HEFT)
# running time: 2:30h
# mem usage: 200gb

### Inputs: #################################
# $1:  Reference number that should be executed (e.g. 0 for SM, or 5 for ctthh1p0)
# !not in use atm $2:  Maximum number of jobs
#############################################