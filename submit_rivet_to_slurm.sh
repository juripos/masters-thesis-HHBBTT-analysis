#!/bin/bash

#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=100
#SBATCH --time=4:20:00
#SBATCH --mem=15gb
# export THE_JOB_ID=${SLURM_JOB_ID}

./run_athena_14TeV.sh 1

# expected:
# running time: 
# mem usage: 