#!/bin/bash

### example: ################################
# rivet-mkhtml MyOutput_TRUEHH_600459.yoda.gz:"Title=SM" MyOutput_TRUEHH_602744.yoda.gz:"Title=cgghh0p5"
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
# $1:  Reference numbers that should be plotted 
#      Usually just one: e.g. 5 to plot the 602748 histograms together with the respective reweighted SM histograms
#                        or 50 to plot 602748 & rweighted + the SM
# $2:  Reweighting variables (e.g. pT_HH__m_HH or 3D_EFT)
#############################################

# Save the default plot file
# mv MY_HHBBTT_ANALYSIS.plot MY_HHBBTT_ANALYSIS.plot.bak
# python generate_plot_file.py "$1"

identifier0="600459_cHHH01d0"
identifier1="602744_cgghh0p5"
identifier2="602745_cgghh1p0"
identifier3="602746_cgghhm0p5"
identifier4="602747_ctthh0p5"
identifier5="602748_ctthh1p0"
identifier6="602749_ctthhm0p5"

name1="EFT \$ggHH\$ 0.5"
name2="EFT \$ggHH\$ 1.0"
name3="EFT \$ggHH\$ -0.5"
name4="EFT \$ttHH\$ 0.5"
name5="EFT \$ttHH\$ 1.0"
name6="EFT \$ttHH\$ -0.5"

# Store the first input in a regular variable
input1="$1"
# Define file names (can be .yoda or .yoda.gz)
# e.g. FILES=("MyOutput_HHBBTT_600459_cHHH01d0_TTT.yoda.gz" "MyOutput_HHBBTT_602745_cgghh1p0_TTT.yoda.gz")
FILES=()
# Define corresponding titles
# e.g. TITLES=("SM" "cgghh1p0")
TITLES=()

# (see https://atlas-mpl.readthedocs.io/en/latest/colors.html)
# default:
# COLORS=("#3f90da" "#ffa90d" "#bc1e00" "#94a4a2" "#832db5" "#a96b59" "#e76300" "#b8ab6f" "#707480" "#92dadd")
# put the SM blue in 3rd (last) position; it should be plotted last because
# chi2 is calculated between the first two plotted histograms
# Edit: changed also the order of 1st and 2nd, such that colors are in the same order 
# as in the 14 TeV plots, but for the 1D reweighting the order was hardcoded for extracting
# the reweighting histograms
COLORS=(            "#bc1e00" "#ffa90d" "#3f90da")

# copy the correct .plot file in place
cp MY_HHBBTT_ANALYSIS.plot.13TeVrw MY_HHBBTT_ANALYSIS.plot

if [ "$#" -ne 2 ]; then
    echo "Error: Exactly two argument required!"
    exit 1
fi

for (( i=0; i<${#input1}; i++ )); do
    char="${input1:$i:1}"
    id="identifier"$char
    nm="name"$char
    if [[ $2 == "3D_EFT" ]]; then
        if [ "$char" = "0" ]; then
            FILES+=("MyOutput_HHBBTT_reduced_${!id}_TTTF.yoda.gz")
            TITLES+=("SM")
        else
            FILES+=("MyOutput_HHBBTT_reduced_${identifier0}_TTTF_${!id%%_*}__$2.yoda.gz")
            TITLES+=("SM reweighted")
            FILES+=("MyOutput_HHBBTT_reduced_${!id}_TTTF.yoda.gz")
            TITLES+=("${!nm}")
        fi
    else
        # before the 3D_EFT reweighting, a different binning was used. This is stored in te *__customRwBins yoda files
        if [ "$char" = "0" ]; then
            FILES+=("MyOutput_HHBBTT_reduced_${!id}_TTTF__customRwBins.yoda.gz")
            TITLES+=("SM")
        else
            FILES+=("MyOutput_HHBBTT_reduced_${identifier0}_TTTF_${!id%%_*}__$2.yoda.gz")
            TITLES+=("SM reweighted")
            FILES+=("MyOutput_HHBBTT_reduced_${!id}_TTTF__customRwBins.yoda.gz")
            TITLES+=("${!nm}")
        fi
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
python correct_plot_files.py --smratio "remove" --TeV "13"
echo Done.
