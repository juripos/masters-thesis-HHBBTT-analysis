#!/bin/bash

# for getting the *__customRwBins.yoda.gz files, simply put "m_HH" into reweightingVars
# in the local_jO_600459_cHHH01d0.py (which is not the one used when reweighting, and since no rw sample is 
# provided, nothing will happen). Same for all the wilson coeffs with local_jO_602744_c**.py
echo 'WARNING: *__customRwBins.yoda.gz must exist already, make sure it is plotted (manually aktivating it in ./plot_rivet.sh)'
echo 'WARNING: make sure, SM reweighted is plotted before the EFT sample (manually swapping positions in ./plot_rivet_reweighting.sh)'


# resulting in m_HH__pT_HH__n_Jet
./plot_rivet.sh 0123456
python extract_reweighting_factors_m_HH.py

./run_athena_reweighting.sh 123456 m_HH

./plot_rivet_reweighting.sh 1 m_HH
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 2 m_HH
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 3 m_HH
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 4 m_HH
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 5 m_HH
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 6 m_HH
python extract_reweighting_factors_pT_HH.py

./run_athena_reweighting.sh 123456 m_HH__pT_HH

./plot_rivet_reweighting.sh 1 m_HH__pT_HH
python extract_reweighting_factors_n_Jet.py
./plot_rivet_reweighting.sh 2 m_HH__pT_HH
python extract_reweighting_factors_n_Jet.py
./plot_rivet_reweighting.sh 3 m_HH__pT_HH
python extract_reweighting_factors_n_Jet.py
./plot_rivet_reweighting.sh 4 m_HH__pT_HH
python extract_reweighting_factors_n_Jet.py
./plot_rivet_reweighting.sh 5 m_HH__pT_HH
python extract_reweighting_factors_n_Jet.py
./plot_rivet_reweighting.sh 6 m_HH__pT_HH
python extract_reweighting_factors_n_Jet.py

./run_athena_reweighting.sh 123456 m_HH__pT_HH__n_Jet



# and the other way around, resulting in n_Jet__pT_HH__m_HH
./plot_rivet.sh 0123456
python extract_reweighting_factors_n_Jet.py

./run_athena_reweighting.sh 123456 n_Jet

./plot_rivet_reweighting.sh 1 n_Jet
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 2 n_Jet
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 3 n_Jet
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 4 n_Jet
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 5 n_Jet
python extract_reweighting_factors_pT_HH.py
./plot_rivet_reweighting.sh 6 n_Jet
python extract_reweighting_factors_pT_HH.py

./run_athena_reweighting.sh 123456 n_Jet__pT_HH

./plot_rivet_reweighting.sh 1 n_Jet__pT_HH
python extract_reweighting_factors_m_HH.py
./plot_rivet_reweighting.sh 2 n_Jet__pT_HH
python extract_reweighting_factors_m_HH.py
./plot_rivet_reweighting.sh 3 n_Jet__pT_HH
python extract_reweighting_factors_m_HH.py
./plot_rivet_reweighting.sh 4 n_Jet__pT_HH
python extract_reweighting_factors_m_HH.py
./plot_rivet_reweighting.sh 5 n_Jet__pT_HH
python extract_reweighting_factors_m_HH.py
./plot_rivet_reweighting.sh 6 n_Jet__pT_HH
python extract_reweighting_factors_m_HH.py

./run_athena_reweighting.sh 123456 n_Jet__pT_HH__m_HH

