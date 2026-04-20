#!/bin/bash

### example command: ########################
# athena local_jO_000044.py > athena_output/terminal_out_000044.log 2>&1 &
############################################s#

### Inputs: #################################
# -n:  forces a user defined number of events to be processed for each file
# -r:  option for providing the reweightingNr.
#      options: "000044" "000045" "000046" "000047" "000048" "000049" "000091" "000093"
# -a:  Can be used to provide the Analysis Options in a string.
#      Default: "TTTF" for TRUE TRUE TRUE FALSE
# -x:  Can be used to provide the rw. var. name (allways in combination with -r)
#      Default: "3D_EFT_14TeV", can provide e.g. "3D_EFT_14TeV_nJet", see ANALYSIS.cc
# $1:  Reference number that should be executed (e.g. 0 for SM, or 5 for ctthh1p0)
# $2:  ($NJobsMax) Can be used to provide max number of jobs (maximum is --tasks-per-node)
# $3:  ($NJobsSkip) Can be used to provide a number of jobs to skip (skips the first $3 jobs = the first 1.5 inputfiles)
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
identifier7="000091_cgghh0p5_ctthh0p5"
identifier8="000093_cgghh0p5_ctthhm0p5"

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

# echo number of inuputs $#
# exit 1

echo "Start time: $(date)"
start_time=$(date +%s)

DIR="/work/classic/fr_jp342-event_generation/rivet_run"
InputDir="/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc"

# collect all jOs in a list, to remove them after running
JOList=()
ShellOutputs=()
AnaOptions=${a:-TTTF}

if ! [[ "$1" =~ ^[0-8]$ ]]; then
    echo "Invalid input: must be integer 0-6"
    exit 1
fi

char="$1"
id="identifier"$char
id=${!id}
echo "the following identifier has be identified: $id :), ID: ${id%%_*}, Name: ${id#*_}"

if [[ -z "$r" && ( "$char" != "0" || -z "$3" ) ]]; then
    # remove old output files if any are found
    if compgen -G "${DIR}/${id%%_*}/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_*_$AnaOptions.yoda.gz" > /dev/null; then
        echo "> ls" ${DIR}/${id%%_*}/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_*_$AnaOptions.yoda.gz
        ls ${DIR}/${id%%_*}/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_*_$AnaOptions.yoda.gz
        echo removing old output files
        rm ${DIR}/${id%%_*}/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_*_$AnaOptions.yoda.gz
    else
        echo "No old output files with the Analysis Options ${AnaOptions} found in $DIR/"
    fi
fi

# Determine the number of jobs, dependent on the sample. (100,000 events per file)
if [[ "${id%%_*}" == "000459" ]]; then
    NEPerJob="50000"  # can be used to process more events per job for the SM
else
    NEPerJob="50000"
fi
echo "Number of events per job: $NEPerJob"
if [ -z "$NEPerJob" ]; then
    echo "Error: the scipt could not decide how many events per job ($NEPerJob) should be processed"
    exit 1
fi

# collect the input files in an array
InputFiles=()
for f in "${InputDir}/${id%%_*}"/*; do
    InputFiles+=(${f})
done
echo The follwoing input files where found: ${InputFiles[@]}

echo The jobs are being submitted
echo Time: $(date); elapsed=$(($(date +%s) - start_time))
echo "Time elapsed: $((elapsed / 3600)):$(((elapsed % 3600) / 60)):$((elapsed % 60)) h"

# Run $((100000 / $NEPerJob)) jobs per file (100000 is the number of events in each file - for all files)
if (( 100000 % NEPerJob != 0 )); then
    echo NEPerJob must be divisor of 100000, but is $NEPerJob
    exit 1
fi
FileNr=0  # The name of this variable is a bit misleading. Must be understood as the ( number of inputfiles * number of jobs per inputfile )
NJobs=0   # Number of actually submitted jobs
LastEvent=0
NJobsMax=${2:-0}
NJobsSkip=${3:-0}
OutputFiles=()
for f in "${InputFiles[@]}"; do
    for TimesPerFile in $(seq 1 $((100000 / $NEPerJob))); do
        ((FileNr++))

        # if -n is provided, start only jobs where --nskip is 0, to avoid waiting time for small n or double counting for large n
        N=${n:-0}
        if (( TimesPerFile !=1 && N != 0 )); then
            continue
        fi

        # Skip a certain range of 
        if (( NJobs == NJobsMax && NJobsMax != 0 )); then
            continue
        fi
        if (( FileNr <= NJobsSkip && NJobsSkip != 0 )); then 
            continue
        fi

        # Name of the current file that collects the rivet shell output
        ShellOutput="${DIR}/output_logs/terminal_out_${id%%_*}_$(( ( $FileNr - 1 ) * $NEPerJob )).log"
        echo ShellOutput = $ShellOutput

        #---- The following is used to set the Analysis Options -----------------------------------------------------------#
        OptsArr=()
        for (( i=0; i<${#AnaOptions}; i++ )); do
            char=${AnaOptions:$i:1}
            if [[ $char == "T" ]]; then
                OptsArr+=("TRUE")
            else
                OptsArr+=("FALSE")
            fi
        done

        INVISIBLES=${OptsArr[0]}
        MUONS=${OptsArr[1]}
        TRUEBH=${OptsArr[2]}
        ANALYSISCUTS=${OptsArr[3]}
        REWEIGHTING=${r:-0}
        REWEIGHTINGVARS=${x}
        IDNR=${id%%_*}
        #------------------------------------------------------------------------------------------------------------------#

        OutputFile="${DIR}/${id%%_*}/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_$(( ( $FileNr - 1 ) * $NEPerJob ))_${INVISIBLES:0:1}${MUONS:0:1}${TRUEBH:0:1}${ANALYSISCUTS:0:1}.yoda.gz"

        if [[ "${REWEIGHTING}" != "0" ]]; then

            if [[ "${IDNR}" != "000459" || "${REWEIGHTING}" == "000459" ]]; then
                echo Aborting submission since some other sample than the SM is launched with a reweighting identifyer != 0
                exit 1
            fi

            OutputFile=${OutputFile%.yoda.gz}_${REWEIGHTING}${x}.yoda.gz
            echo $OutputFile
        fi

        # check if the output file exists and if so, delete it
        if [ -f "$OutputFile" ]; then
            echo "Warning: Old outputfile found at $OutputFile, removing it."
            rm "$OutputFile"
        fi

        # replace the IDENTIFYERNR space holder with the ID, replace the SkipEvents number, and replace the input files
        rivet --pwd -n "${n:-$NEPerJob}" --nskip "$(( ($TimesPerFile - 1) * $NEPerJob ))" -o "${OutputFile}" -a "MY_HHBBTT_ANALYSIS:INVISIBLES=$INVISIBLES:MUONS=$MUONS:TRUEBH=$TRUEBH:ANALYSISCUTS=$ANALYSISCUTS:REWEIGHTING=$REWEIGHTING:REWEIGHTINGVARS=$REWEIGHTINGVARS:IDNR=${id%%_*}" "$f" > $ShellOutput &  # std::cout goes to ShellOutput, std::cerr goes to slurm-<JobID>.out
        # echo "rivet --pwd -n '$NEPerJob' --nskip '$(( ($TimesPerFile - 1) * $NEPerJob ))' -o '${OutputFile}' -a 'MY_HHBBTT_ANALYSIS:INVISIBLES=$INVISIBLES:MUONS=$MUONS:TRUEBH=$TRUEBH:ANALYSISCUTS=$ANALYSISCUTS:REWEIGHTING=$REWEIGHTING:IDNR=${id%%_*}' '$f' > $ShellOutput &"

        OutputFiles+=("${OutputFile}")
        LastEvent=$(( $FileNr * $NEPerJob ))

        ((NJobs++))

    done
done

OutputName=${OutputFiles[0]}
if [ -z "$OutputName" ]; then 
    echo "'OutputName' was empty! exiting.."
    exit 1
fi

# Wait for the processes to finish and delete the split files after combination
echo waiting...
wait
echo "waiting done."
echo Time: $(date); elapsed=$(($(date +%s) - start_time))
echo "Time elapsed: $((elapsed / 3600)):$(((elapsed % 3600) / 60)):$((elapsed % 60)) h"

echo the output name was: ${OutputName}
echo the output path was: ${OutputName%/*}     # used below in the merge command
echo the output ending was: ${OutputName##*_}  # used below in the merge command
# if [ $FileNr -ge 128 ]; then  # use max 128 cores for merging
#     FileNr=128
# fi
if [[ "${id%%_*}" == "000459" ]]; then
    echo skipping the merging for the SM sample
else
    rivet-merge --pwd --assume-reentrant -j $FileNr -e -o /home/fr/fr_jp342/my-hhbbtt-analysis-project/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_${OutputName##*_} ${OutputFiles[@]}
    # might be useful to run all the follwoing commands.
    # might all need run separately
    # yoda2yoda --unmatch ".*/_.*" --unmatch ".*\[.*\].*" --unmatch ".*/n_Jet.*" --unmatch ".*/m_.*" --unmatch ".*/eta_HH" --unmatch ".*/dR.*" --unmatch ".*/cos.*" --unmatch ".*/HT_Jets" --unmatch ".*/MET.*" Reduced_Output.yoda.gz Reduced_Output.yoda.gz
    yoda2yoda --unmatch "(.*/_.*|.*\[.*\].*|.*/n_Jet.*|.*/m_.*|.*/eta_HH|.*/dR.*|.*/cos.*|.*/HT_Jets|.*/MET.*)" /home/fr/fr_jp342/my-hhbbtt-analysis-project/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_${OutputName##*_} /home/fr/fr_jp342/my-hhbbtt-analysis-project/MyOutput_HHBBTT_MCGen_14TeV_reduced_${id%%_*}_${OutputName##*_}
    sleep 3
    rm ${OutputFiles[@]}
fi
# rivet-merge --pwd --assume-reentrant -j $FileNr -e -o /home/fr/fr_jp342/my-hhbbtt-analysis-project/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_ev${LastEvent}_${OutputName##*_} ${OutputFiles[@]}
# rivet-merge --pwd --assume-reentrant -j $FileNr -e -o /home/fr/fr_jp342/my-hhbbtt-analysis-project/MyOutput_HHBBTT_MCGen_14TeV_${id%%_*}_ev${LastEvent}_${OutputName##*_} ${OutputName%/*}/*

echo Time: $(date); elapsed=$(($(date +%s) - start_time))
echo "Time elapsed: $((elapsed / 3600)):$(((elapsed % 3600) / 60)):$((elapsed % 60)) h"

# Remove the single job yoda files after running
# rm ${OutputName%/*}/*

echo End time: $(date); elapsed=$(($(date +%s) - start_time))
echo "Total elapsed time: $((elapsed / 3600)):$(((elapsed % 3600) / 60)):$((elapsed % 60)) h"
