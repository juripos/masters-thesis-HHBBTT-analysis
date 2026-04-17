#!/bin/bash

### example: ################################
# rivet-mkhtml MyOutput_TRUEHH_000459.yoda.gz:"Title=SM" MyOutput_TRUEHH_000044.yoda.gz:"Title=cgghh0p5"
#############################################

### The corresponding jO names are: #########
# local_jO_000459_SM     # 0
# local_jO_000044_cgghh0p5     # 1
# local_jO_000045_cgghh1p0     # 2
# local_jO_000046_cgghhm0p5    # 3
# local_jO_000047_ctthh0p5     # 4
# local_jO_000048_ctthh1p0     # 5
# local_jO_000049_ctthhm0p5    # 6
#############################################

### Inputs: #################################
# $1:  Reference numbers that should be plotted 
#      Usually just one: e.g. 5 to plot the 000048 histograms together with the respective reweighted SM histograms
#                        or 50 to plot 000048 & rweighted + the SM
# -a:  Can be used to provide the Analysis Options in a string.
#      Default: "TTTF" for TRUE TRUE TRUE FALSE
# -o:   an option, that is passed to --smratio for correct_plot_files.py
#       Defauls: "", if "remove" the SM is removed from the ratio panel
# -x:  Can be used to provide the rw. var. name
#      Default: "3D_EFT_14TeV", can provide e.g. "3D_EFT_14TeV_nJet", see ANALYSIS.cc
#############################################

### Inputs handling: #######################################################################
PositionCount=0
# unsetting all option arguments, for being able to use default values instead
unset a
unset o
unset x
while getopts ":a:o:x:" opt; do
    case $opt in
        # 'a:' in the string above tells that a takes an option argument
        a)
            echo "-a was triggered, Parameter: $OPTARG" >&2
            a=$OPTARG
            ((++PositionCount))
            ;;
        o)
            echo "-o was triggered, Parameter: $OPTARG" >&2
            o=$OPTARG
            ((++PositionCount))
            ;;
        x)
            echo "-x was triggered, Parameter: $OPTARG" >&2
            x=$OPTARG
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
echo "done processing arguments: a=${a:-none}(Default = TTTF) o=${o:-none} x=${x:-none}, positional args = $@"
############################################################################################


# Save the default plot file
# mv MY_HHBBTT_ANALYSIS.plot MY_HHBBTT_ANALYSIS.plot.bak
# python generate_plot_file.py "$1"

identifier0="000459_SM"
identifier1="000044_cgghh0p5"
identifier2="000045_cgghh1p0"
identifier3="000046_cgghhm0p5"
identifier4="000047_ctthh0p5"
identifier5="000048_ctthh1p0"
identifier6="000049_ctthhm0p5"
identifier7="000091_cgghh0p5_ctthh0p5"
identifier8="000093_cgghh0p5_ctthhm0p5"

name1="EFT \$ggHH\$ 0.5"
name2="EFT \$ggHH\$ 1.0"
name3="EFT \$ggHH\$ -0.5"
name4="EFT \$ttHH\$ 0.5"
name5="EFT \$ttHH\$ 1.0"
name6="EFT \$ttHH\$ -0.5"
name7="EFT CT 1"
name8="EFT CT 2"

# Store the first input in a regular variable
input1="$1"
# Define file names (can be .yoda or .yoda.gz)
# e.g. FILES=("MyOutput_HHBBTT_000459_SM_TTT.yoda.gz" "MyOutput_HHBBTT_000045_cgghh1p0_TTT.yoda.gz")
FILES=()
# Define corresponding titles
# e.g. TITLES=("SM" "cgghh1p0")
TITLES=()

# (see https://atlas-mpl.readthedocs.io/en/latest/colors.html)
# default:
# COLORS=("#3f90da" "#ffa90d" "#bc1e00" "#94a4a2" "#832db5" "#a96b59" "#e76300" "#b8ab6f" "#707480" "#92dadd")
COLORS=(            "#ffa90d" "#bc1e00" "#3f90da")  # put the SM blue in 3rd (and last) position

# copy the correct .plot file in place
cp MY_HHBBTT_ANALYSIS.plot.14TeVrw MY_HHBBTT_ANALYSIS.plot

for (( i=0; i<${#input1}; i++ )); do
    char="${input1:$i:1}"
    id="identifier"$char
    nm="name"$char
    if [ "$char" = "0" ]; then
        FILES+=("MyOutput_HHBBTT_MCGen_14TeV_reduced_${!id%%_*}_${a:-TTTF}.yoda.gz")
        TITLES+=("SM")
    else
        FILES+=("MyOutput_HHBBTT_MCGen_14TeV_reduced_${!id%%_*}_${a:-TTTF}.yoda.gz")
        TITLES+=("${!nm}")
        FILES+=("MyOutput_HHBBTT_MCGen_14TeV_reduced_${identifier0%%_*}_${a:-TTTF}_${!id%%_*}${x}.yoda.gz")
        TITLES+=("SM reweighted")
    fi
done
echo "${FILES[@]}"
echo "${TITLES[@]}"
echo "${COLORS[@]}"

# Check that the number of files matches the number of titles
if [ "${#FILES[@]}" -ne "${#TITLES[@]}" ]; then
    echo "Error: The number of files and titles does not match."
    echo "Skipping rivet-mkhtml..."
else
    # Construct rivet-mkhtml command arguments
    ARGS=()
    for i in "${!FILES[@]}"; do
        ARGS+=(${FILES[$i]}:"Title=${TITLES[$i]}":"LineColor=${COLORS[$i]}")
    done

    # Run the command
    rivet-mkhtml -o "rivet_plots" "${ARGS[@]}"
fi

# copy the default plot file back in place
# mv MY_HHBBTT_ANALYSIS.plot.bak MY_HHBBTT_ANALYSIS.plot

echo "Correcting plots:"
python correct_plot_files.py --smratio "$o"
echo Done.
