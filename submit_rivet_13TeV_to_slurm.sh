#!/bin/bash

#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=4
#SBATCH --cpus-per-task=1
#SBATCH --time=05:00:00
#SBATCH --mem=100gb
# export THE_JOB_ID=${SLURM_JOB_ID}

./helper_run_athena_13TeV_slurm.sh 0123 "3D_EFT"

# expected: (HEFT)
## running time: 2:30h
## mem usage: 200gb
# Job ID: 2069083
# Cluster: nemo
# User/Group: fr_jp342/fr_fr
# State: COMPLETED (exit code 0)
# Nodes: 1
# Cores per node: 38
# CPU Utilized: 10:04:05
# CPU Efficiency: 63.04% of 15:58:14 core-walltime
# Job Wall-clock time: 00:25:13
# Memory Utilized: 86.75 GB
# Memory Efficiency: 86.75% of 100.00 GB

### Inputs: #################################
# $1:  Reference number that should be executed (e.g. 0 for SM, or 5 for ctthh1p0)
# !not in use atm $2:  Maximum number of jobs
#############################################