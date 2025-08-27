#!/bin/bash

#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=100
#SBATCH --time=01:30:00
#SBATCH --mem=500gb
# export THE_JOB_ID=${SLURM_JOB_ID}

./helper_run_athena_14TeV_slurm.sh 1

# expected:
# running time: 
# mem usage: 