#!/bin/bash

#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=142
#SBATCH --cpus-per-task=1
#SBATCH --time=01:00:00
#SBATCH --mem=700gb
# export THE_JOB_ID=${SLURM_JOB_ID}

./helper_run_rivet_hepmc_14TeV_slurm.sh $1 $2 $3

# expected: (HEFT)
## running time: 2:30h
## mem usage: 200gb (max value: 700gb)

# tasks: 38 for HEFT, 3 jobs x 142 tasks per node for SM (combinations: 142, 142 142, 142 284)
# combine SM by hand: rivet-merge --pwd --assume-reentrant -j 3 -e -o MyOutput_HHBBTT_MCGen_14TeV_000459_evAll_TTTF.yoda.gz MyOutput_HHBBTT_MCGen_14TeV_000459_ev7100000_TTTF.yoda.gz MyOutput_HHBBTT_MCGen_14TeV_000459_ev14200000_TTTF.yoda.gz MyOutput_HHBBTT_MCGen_14TeV_000459_ev21300000_TTTF.yoda.gz
# combine SM by hand from original files: rivet-merge --pwd --assume-reentrant -e -o /home/fr/fr_jp342/my-hhbbtt-analysis-project/MyOutput_HHBBTT_MCGen_14TeV_000459_evAll_TTTF.yoda.gz /work/classic/fr_jp342-event_generation/rivet_run/000459/*


### Comments on parallelizing: #############
# It takes about 02:11 mins for rivet to skip 50,000 events, and it has analysed
# about 19,000 events in the meantime.
# I.e.: 
# -  it takes about 06 mins to analyse 50,000 events, and 08:00 mins to finish 
#    a full run when split into two processes
# -  it takes about 03 mins to analyse 25,000 events, and about 03:30 mins
#    to skip trough 75,000 events, so 06:30 to finish a run split into four processes
#
# including approx combination time of the single runs (excl rivet-merge)
# 7:00 for 4 processes per file
# 8:30 for 2 processes per file
# 12:30 for 1 process per file
#############################################


### Inputs: #################################
# $1:  Reference number that should be executed (e.g. 0 for SM, or 5 for ctthh1p0)
# $2:  ($NJobsMax) Can be used to provide max number of jobs (maximum is --tasks-per-node)
# $3:  ($NJobsSkip) Can be used to provide a number of jobs to skip (skips the first $3 jobs)
#############################################