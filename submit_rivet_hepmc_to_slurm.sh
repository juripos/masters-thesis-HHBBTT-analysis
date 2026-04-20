#!/bin/bash

#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=142
#SBATCH --cpus-per-task=1
#SBATCH --time=00:45:00
#SBATCH --mem=700gb
# export THE_JOB_ID=${SLURM_JOB_ID}

### Inputs handling: #######################################################################
PositionCount=0
# unsetting all option arguments, for being able to use default values instead
unset n
unset r
unset a
unset x
while getopts ":n:r:a:x:" opt; do
    case $opt in
        # 'n:' in the string above tells that n takes an option argument
        n)
            echo "-n was triggered, Parameter: $OPTARG" >&2
            n=$OPTARG
            ((++PositionCount))  # needs to be increased by 1 for the argument
            ;;
        r)
            echo "-r was triggered, Parameter: $OPTARG" >&2
            r=$OPTARG
            ((++PositionCount))
            ;;
        a)
            echo "-a was triggered, Parameter: $OPTARG" >&2
            a=$OPTARG
            ((++PositionCount))
            ;;
        x)
            echo "-x was triggered, Parameter: $OPTARG" >&2
            x="$OPTARG"
            ((++PositionCount))
            ;;
        # examples for options without an argument (flag / switch)
        # x)
        #     echo "-x was triggered" >&2
        #     ;;
        # y)
        #     echo "-y was triggered" >&2
        #     ;;
        \?)
            echo "Invalid option: -$OPTARG" >&2
            exit 1
            ;;
        # checks if there is an argument following for options with ":"
        :)
            echo "Option -$OPTARG requires an argument." >&2
            exit 1
            ;;
    esac

    # checks if the argument is valid i.e. not starting with "-"
    case $OPTARG in
        -*) echo "Option $opt needs a valid argument, but got $OPTARG"
        exit 1
        ;;
    esac
    ((++PositionCount))
done
# shift the positional arguments by the number of options + option arguments
shift $PositionCount

# provide default values
x=${x:-3D_EFT_14TeV}
echo done processing arguments: n=${n:-none}, r=${r:-none}, a=${a:-none}, x=${x:-none}, v=${v:-none} positional args = $@

# depricated:
# # x canot be set when r is not
# if [[ -n "$x" && -z "$r" ]]; then
#     echo "Error: option 'x' requires 'r'." >&2
#     exit 1
# fi
############################################################################################

./helper_run_rivet_hepmc_14TeV_slurm.sh -n "$n" -r "$r" -a "$a" -x "$x" $1 $2 $3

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
# -n:  forces a user defined number of events to be processed for each file
# -r:  option for providing the reweightingNr.
# -a:  Can be used to provide the Analysis Options in a string.
#      Default: "TTTF" for TRUE TRUE TRUE FALSE
# -x:  Can be used to provide the rw. var. name (allways in combination with -r)
#      Default: "3D_EFT_14TeV", can provide e.g. "3D_EFT_14TeV_nJet", see ANALYSIS.cc
#############################################