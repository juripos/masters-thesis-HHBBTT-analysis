#!/bin/bash
### complete plotting: (14 TeV) ################

# ./plot_rivet_14TeV.sh 0
# ./save_rivet_plots.sh -d "14TeV/TTTF/singleSamples/SM" "Plotting a single sample [SM]" "Overview: SM [TTTF]"
# ./plot_rivet_14TeV.sh 1
# ./save_rivet_plots.sh -d "14TeV/TTTF/singleSamples/000044" "Plotting a single sample [cgghh0p5]" "Overview: cgghh0p5 [TTTF]"
# ./plot_rivet_14TeV.sh 2
# ./save_rivet_plots.sh -d "14TeV/TTTF/singleSamples/000045" "Plotting a single sample [cgghh1p0]" "Overview: cgghh1p0 [TTTF]"
# ./plot_rivet_14TeV.sh 3
# ./save_rivet_plots.sh -d "14TeV/TTTF/singleSamples/000046" "Plotting a single sample [cgghhm0p5]" "Overview: cgghhm0p5 [TTTF]"
# ./plot_rivet_14TeV.sh 4
# ./save_rivet_plots.sh -d "14TeV/TTTF/singleSamples/000047" "Plotting a single sample [ctthh0p5]" "Overview: ctthh0p5 [TTTF]"
# ./plot_rivet_14TeV.sh 5
# ./save_rivet_plots.sh -d "14TeV/TTTF/singleSamples/000048" "Plotting a single sample [ctthh1p0]" "Overview: ctthh1p0 [TTTF]"
# ./plot_rivet_14TeV.sh 6
# ./save_rivet_plots.sh -d "14TeV/TTTF/singleSamples/000049" "Plotting a single sample [ctthhm0p5]" "Overview: ctthhm0p5 [TTTF]"
# ./plot_rivet_14TeV.sh 7
# ./save_rivet_plots.sh -d "14TeV/TTTF/singleSamples/000091" "Plotting a single sample [xterm 7]" "Overview: xterm (sample 7) [TTTF]"
# ./plot_rivet_14TeV.sh 8
# ./save_rivet_plots.sh -d "14TeV/TTTF/singleSamples/000093" "Plotting a single sample [xterm 8]" "Overview: xterm (sample 8) [TTTF]"

# ./plot_rivet_14TeV.sh -a FTTT 0
# ./save_rivet_plots.sh -d "14TeV/FTTT/singleSamples/SM" "Plotting a single sample [SM]" "Overview: SM [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 1
# ./save_rivet_plots.sh -d "14TeV/FTTT/singleSamples/000044" "Plotting a single sample [cgghh0p5]" "Overview: cgghh0p5 [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 2
# ./save_rivet_plots.sh -d "14TeV/FTTT/singleSamples/000045" "Plotting a single sample [cgghh1p0]" "Overview: cgghh1p0 [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 3
# ./save_rivet_plots.sh -d "14TeV/FTTT/singleSamples/000046" "Plotting a single sample [cgghhm0p5]" "Overview: cgghhm0p5 [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 4
# ./save_rivet_plots.sh -d "14TeV/FTTT/singleSamples/000047" "Plotting a single sample [ctthh0p5]" "Overview: ctthh0p5 [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 5
# ./save_rivet_plots.sh -d "14TeV/FTTT/singleSamples/000048" "Plotting a single sample [ctthh1p0]" "Overview: ctthh1p0 [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 6
# ./save_rivet_plots.sh -d "14TeV/FTTT/singleSamples/000049" "Plotting a single sample [ctthhm0p5]" "Overview: ctthhm0p5 [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 7
# ./save_rivet_plots.sh -d "14TeV/FTTT/singleSamples/000091" "Plotting a single sample [xterm 7]" "Overview: xterm (sample 7) [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 8
# ./save_rivet_plots.sh -d "14TeV/FTTT/singleSamples/000093" "Plotting a single sample [xterm 8]" "Overview: xterm (sample 8) [FTTT]"


# ./plot_rivet_14TeV.sh 0123
# ./save_rivet_plots.sh -d "14TeV/TTTF/cgghhVariations" "All variations of cgghh plotted together" "cgghh results [TTTF]"
# ./plot_rivet_14TeV.sh 0456
# ./save_rivet_plots.sh -d "14TeV/TTTF/ctthhVariations" "All variations of ctthh plotted together" "ctthh results [TTTF]"
# ./plot_rivet_14TeV.sh 078
# ./save_rivet_plots.sh -d "14TeV/TTTF/xtermVariations" "All variations of xterms plotted together" "xterms results [TTTF]"

# ./plot_rivet_14TeV.sh -a FTTT 0123
# ./save_rivet_plots.sh -d "14TeV/FTTT/cgghhVariations" "All variations of cgghh plotted together" "cgghh results [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 0456
# ./save_rivet_plots.sh -d "14TeV/FTTT/ctthhVariations" "All variations of ctthh plotted together" "ctthh results [FTTT]"
# ./plot_rivet_14TeV.sh -a FTTT 078
# ./save_rivet_plots.sh -d "14TeV/FTTT/xtermVariations" "All variations of xterms plotted together" "xterms results [FTTT]"


# ./plot_rivet_14TeV_reweighting.sh -o remove 10
# ./save_rivet_plots.sh -d "14TeV/TTTF/3Drw/withSM/000044" "Reweighting + SM for cgghh0p5" "Reweighting of cgghh0p5 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove 20
# ./save_rivet_plots.sh -d "14TeV/TTTF/3Drw/withSM/000045" "Reweighting + SM for cgghh1p0" "Reweighting of cgghh1p0 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove 30
# ./save_rivet_plots.sh -d "14TeV/TTTF/3Drw/withSM/000046" "Reweighting + SM for cgghhm0p5" "Reweighting of cgghhm0p5 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove 40
# ./save_rivet_plots.sh -d "14TeV/TTTF/3Drw/withSM/000047" "Reweighting + SM for ctthh0p5" "Reweighting of ctthh0p5 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove 50
# ./save_rivet_plots.sh -d "14TeV/TTTF/3Drw/withSM/000048" "Reweighting + SM for ctthh1p0" "Reweighting of ctthh1p0 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove 60
# ./save_rivet_plots.sh -d "14TeV/TTTF/3Drw/withSM/000049" "Reweighting + SM for ctthhm0p5" "Reweighting of ctthhm0p5 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove 70
# ./save_rivet_plots.sh -d "14TeV/TTTF/3Drw/withSM/000091" "Reweighting + SM for xterm 7" "Reweighting of xterm 7 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove 80
# ./save_rivet_plots.sh -d "14TeV/TTTF/3Drw/withSM/000093" "Reweighting + SM for xterm 8" "Reweighting of xterm 8 [TTTF]"

# ./plot_rivet_14TeV_reweighting.sh -o remove -a FTTT 10
# ./save_rivet_plots.sh -d "14TeV/FTTT/3Drw/withSM/000044" "Reweighting + SM for cgghh0p5" "Reweighting of cgghh0p5 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -a FTTT 20
# ./save_rivet_plots.sh -d "14TeV/FTTT/3Drw/withSM/000045" "Reweighting + SM for cgghh1p0" "Reweighting of cgghh1p0 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -a FTTT 30
# ./save_rivet_plots.sh -d "14TeV/FTTT/3Drw/withSM/000046" "Reweighting + SM for cgghhm0p5" "Reweighting of cgghhm0p5 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -a FTTT 40
# ./save_rivet_plots.sh -d "14TeV/FTTT/3Drw/withSM/000047" "Reweighting + SM for ctthh0p5" "Reweighting of ctthh0p5 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -a FTTT 50
# ./save_rivet_plots.sh -d "14TeV/FTTT/3Drw/withSM/000048" "Reweighting + SM for ctthh1p0" "Reweighting of ctthh1p0 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -a FTTT 60
# ./save_rivet_plots.sh -d "14TeV/FTTT/3Drw/withSM/000049" "Reweighting + SM for ctthhm0p5" "Reweighting of ctthhm0p5 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -a FTTT 70
# ./save_rivet_plots.sh -d "14TeV/FTTT/3Drw/withSM/000091" "Reweighting + SM for xterm 7" "Reweighting of xterm 7 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -a FTTT 80
# ./save_rivet_plots.sh -d "14TeV/FTTT/3Drw/withSM/000093" "Reweighting + SM for xterm 8" "Reweighting of xterm 8 [FTTT]"


# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet 10
# ./save_rivet_plots.sh -d "14TeV/TTTF/3DrwnJet/withSM/000044" "3D reweighting from nJet, plotted together with SM for cgghh0p5" "Reweighting of cgghh0p5 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet 20
# ./save_rivet_plots.sh -d "14TeV/TTTF/3DrwnJet/withSM/000045" "3D reweighting from nJet, plotted together with SM for cgghh1p0" "Reweighting of cgghh1p0 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet 30
# ./save_rivet_plots.sh -d "14TeV/TTTF/3DrwnJet/withSM/000046" "3D reweighting from nJet, plotted together with SM for cgghhm0p5" "Reweighting of cgghhm0p5 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet 40
# ./save_rivet_plots.sh -d "14TeV/TTTF/3DrwnJet/withSM/000047" "3D reweighting from nJet, plotted together with SM for ctthh0p5" "Reweighting of ctthh0p5 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet 50
# ./save_rivet_plots.sh -d "14TeV/TTTF/3DrwnJet/withSM/000048" "3D reweighting from nJet, plotted together with SM for ctthh1p0" "Reweighting of ctthh1p0 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet 60
# ./save_rivet_plots.sh -d "14TeV/TTTF/3DrwnJet/withSM/000049" "3D reweighting from nJet, plotted together with SM for ctthhm0p5" "Reweighting of ctthhm0p5 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet 70
# ./save_rivet_plots.sh -d "14TeV/TTTF/3DrwnJet/withSM/000091" "3D reweighting from nJet, plotted together with SM for xterm 7" "Reweighting of xterm 7 [TTTF]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet 80
# ./save_rivet_plots.sh -d "14TeV/TTTF/3DrwnJet/withSM/000093" "3D reweighting from nJet, plotted together with SM for xterm 8" "Reweighting of xterm 8 [TTTF]"

# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet -a FTTT 10
# ./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnJet/withSM/000044" "3D reweighting from nJet, plotted together with SM for cgghh0p5" "Reweighting of cgghh0p5 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet -a FTTT 20
# ./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnJet/withSM/000045" "3D reweighting from nJet, plotted together with SM for cgghh1p0" "Reweighting of cgghh1p0 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet -a FTTT 30
# ./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnJet/withSM/000046" "3D reweighting from nJet, plotted together with SM for cgghhm0p5" "Reweighting of cgghhm0p5 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet -a FTTT 40
# ./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnJet/withSM/000047" "3D reweighting from nJet, plotted together with SM for ctthh0p5" "Reweighting of ctthh0p5 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet -a FTTT 50
# ./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnJet/withSM/000048" "3D reweighting from nJet, plotted together with SM for ctthh1p0" "Reweighting of ctthh1p0 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet -a FTTT 60
# ./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnJet/withSM/000049" "3D reweighting from nJet, plotted together with SM for ctthhm0p5" "Reweighting of ctthhm0p5 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet -a FTTT 70
# ./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnJet/withSM/000091" "3D reweighting from nJet, plotted together with SM for xterm 7" "Reweighting of xterm 7 [FTTT]"
# ./plot_rivet_14TeV_reweighting.sh -o remove -x _nJet -a FTTT 80
# ./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnJet/withSM/000093" "3D reweighting from nJet, plotted together with SM for xterm 8" "Reweighting of xterm 8 [FTTT]"

./plot_rivet_14TeV_reweighting.sh -o remove -x _wcuts -a FTTT 10
./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnWcuts/withSM/000044" "3D reweighting derived from the fiducial region, plotted together with SM for cgghh0p5" "Reweighting of cgghh0p5 [FTTT]"
./plot_rivet_14TeV_reweighting.sh -o remove -x _wcuts -a FTTT 20
./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnWcuts/withSM/000045" "3D reweighting derived from the fiducial region, plotted together with SM for cgghh1p0" "Reweighting of cgghh1p0 [FTTT]"
./plot_rivet_14TeV_reweighting.sh -o remove -x _wcuts -a FTTT 30
./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnWcuts/withSM/000046" "3D reweighting derived from the fiducial region, plotted together with SM for cgghhm0p5" "Reweighting of cgghhm0p5 [FTTT]"
./plot_rivet_14TeV_reweighting.sh -o remove -x _wcuts -a FTTT 40
./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnWcuts/withSM/000047" "3D reweighting derived from the fiducial region, plotted together with SM for ctthh0p5" "Reweighting of ctthh0p5 [FTTT]"
./plot_rivet_14TeV_reweighting.sh -o remove -x _wcuts -a FTTT 50
./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnWcuts/withSM/000048" "3D reweighting derived from the fiducial region, plotted together with SM for ctthh1p0" "Reweighting of ctthh1p0 [FTTT]"
./plot_rivet_14TeV_reweighting.sh -o remove -x _wcuts -a FTTT 60
./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnWcuts/withSM/000049" "3D reweighting derived from the fiducial region, plotted together with SM for ctthhm0p5" "Reweighting of ctthhm0p5 [FTTT]"
./plot_rivet_14TeV_reweighting.sh -o remove -x _wcuts -a FTTT 70
./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnWcuts/withSM/000091" "3D reweighting derived from the fiducial region, plotted together with SM for xterm 7" "Reweighting of xterm 7 [FTTT]"
./plot_rivet_14TeV_reweighting.sh -o remove -x _wcuts -a FTTT 80
./save_rivet_plots.sh -d "14TeV/FTTT/3DrwnWcuts/withSM/000093" "3D reweighting derived from the fiducial region, plotted together with SM for xterm 8" "Reweighting of xterm 8 [FTTT]"

#################################################