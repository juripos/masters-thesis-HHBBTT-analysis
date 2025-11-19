#!/bin/bash


# # ./get_xsec.sh 2> xsec_14TeV.out
# rivet --pwd -n 1 --nskip 0 -o "small_run_000044.yoda.gz" -a "MY_HHBBTT_ANALYSIS:IDNR=000044" /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc/000044/evgen_*_001.hepmc
# rivet --pwd -n 1 --nskip 0 -o "small_run_000045.yoda.gz" -a "MY_HHBBTT_ANALYSIS:IDNR=000045" /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc/000045/evgen_*_001.hepmc
# rivet --pwd -n 1 --nskip 0 -o "small_run_000046.yoda.gz" -a "MY_HHBBTT_ANALYSIS:IDNR=000046" /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc/000046/evgen_*_001.hepmc
# rivet --pwd -n 1 --nskip 0 -o "small_run_000047.yoda.gz" -a "MY_HHBBTT_ANALYSIS:IDNR=000047" /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc/000047/evgen_*_001.hepmc
# rivet --pwd -n 1 --nskip 0 -o "small_run_000048.yoda.gz" -a "MY_HHBBTT_ANALYSIS:IDNR=000048" /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc/000048/evgen_*_001.hepmc
# rivet --pwd -n 1 --nskip 0 -o "small_run_000049.yoda.gz" -a "MY_HHBBTT_ANALYSIS:IDNR=000049" /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc/000049/evgen_*_001.hepmc
# rivet --pwd -n 1 --nskip 0 -o "small_run_000091.yoda.gz" -a "MY_HHBBTT_ANALYSIS:IDNR=000091" /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc/000091/evgen_*_001.hepmc
# rivet --pwd -n 1 --nskip 0 -o "small_run_000093.yoda.gz" -a "MY_HHBBTT_ANALYSIS:IDNR=000093" /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc/000093/evgen_*_001.hepmc
# rivet --pwd -n 1 --nskip 0 -o "small_run_000459.yoda.gz" -a "MY_HHBBTT_ANALYSIS:IDNR=000459" /work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/hepmc/000459/evgen_*_001.hepmc


# # ./get_xsec.sh 2> xsec_13TeV.out
athena local_jO_600459_cHHH01d0.py
athena local_jO_602744_cgghh0p5.py
athena local_jO_602745_cgghh1p0.py
athena local_jO_602746_cgghhm0p5.py
athena local_jO_602747_ctthh0p5.py
athena local_jO_602748_ctthh1p0.py
athena local_jO_602749_ctthhm0p5.py
