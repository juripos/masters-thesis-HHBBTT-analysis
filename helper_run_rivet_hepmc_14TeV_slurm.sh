#!/bin/bash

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

cd /home/fr/fr_jp342/my-hhbbtt-analysis-project/

echo sourcing...

source /cvmfs/sft.cern.ch/lcg/releases/LCG_104/ROOT/6.28.04/x86_64-el9-gcc11-opt/ROOT-env.sh
export PATH=/cvmfs/sft.cern.ch/lcg/external/texlive/2021/bin/x86_64-linux:$PATH  # not needed, but does not bother
source /home/fr/fr_jp342/rivet_installation_411/local/rivetenv.sh

echo ""
echo Checking rivet version:
rivet --version
echo ""

echo Have you compiled the analysis code ??
# echo Compiling the routine once:
# echo "/cvmfs/sft.cern.ch/lcg/releases/gcc/11.3.0-de683/x86_64-el9/bin/g++ -std=c++17 -o "RivetMY_HHBBTT_ANALYSIS.so" -shared -fPIC -DNDEBUG -I/home/fr/fr_jp342/rivet_installation_411/hdf5-1.14.6/src/H5FDsubfiling -I/home/fr/fr_jp342/rivet_installation_411/local/include -I/usr/include   -pedantic -Wall -Wunused-variable -Wno-long-long -Wno-format -Werror=delete-non-virtual-dtor -fopenmp -std=c++17 -O2   -ldl -lfastjet -lfastjetcontribfragile -lfastjetplugins -lfastjettools -lhdf5 -lhdf5_hl -lHepMC3 -lHepMC3search -L/home/fr/fr_jp342/rivet_installation_411/local/lib -L/home/fr/fr_jp342/rivet_installation_411/local/lib64 -lm -lsiscone -lsiscone_spherical -lsz -lYODA -lz -Wl,--no-as-needed  -lRivet    MY_HHBBTT_ANALYSIS.cc"
# /cvmfs/sft.cern.ch/lcg/releases/gcc/11.3.0-de683/x86_64-el9/bin/g++ -std=c++17 -o "RivetMY_HHBBTT_ANALYSIS.so" -shared -fPIC -DNDEBUG -I/home/fr/fr_jp342/rivet_installation_411/hdf5-1.14.6/src/H5FDsubfiling -I/home/fr/fr_jp342/rivet_installation_411/local/include -I/usr/include   -pedantic -Wall -Wunused-variable -Wno-long-long -Wno-format -Werror=delete-non-virtual-dtor -fopenmp -std=c++17 -O2   -ldl -lfastjet -lfastjetcontribfragile -lfastjetplugins -lfastjettools -lhdf5 -lhdf5_hl -lHepMC3 -lHepMC3search -L/home/fr/fr_jp342/rivet_installation_411/local/lib -L/home/fr/fr_jp342/rivet_installation_411/local/lib64 -lm -lsiscone -lsiscone_spherical -lsz -lYODA -lz -Wl,--no-as-needed  -lRivet    MY_HHBBTT_ANALYSIS.cc


./run_rivet_hepmc_14TeV.sh -n "$n" -r "$r" -a "$a" -x "$x" $1 $2 $3