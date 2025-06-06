// -*- C++ -*-
#include "Rivet/Analysis.hh"
#include "Rivet/Projections/FinalState.hh"
#include "Rivet/Projections/FastJets.hh"
#include "Rivet/Projections/LeptonFinder.hh"
#include "Rivet/Projections/MissingMomentum.hh"
#include "Rivet/Projections/DirectFinalState.hh"
#include "Rivet/Projections/TauFinder.hh"
#include "Rivet/Projections/ParticleFinder.hh"
#include "Rivet/Tools/Cutflow.hh"

#define YELLOW "\033[1;33m"
#define RESET  "\033[0m"
#define CODE_CHECK std::cout << YELLOW "Code check" RESET << std::endl



namespace Rivet {


  /// @brief Add a short analysis description here
  class MY_HHBBTT_ANALYSIS : public Analysis {
  public:

    /// Constructor
    RIVET_DEFAULT_ANALYSIS_CTOR(MY_HHBBTT_ANALYSIS);

    // Output file for debugging
    std::ofstream _outputFileGeneral;
    // Output file for storing information relevant for plotting. 
    // Layout:
    // name1 value value value ... [newline]
    // name2 value value value ... [newline]
    std::ofstream _outputCSV;
    // Output file for the cutflow, could be removed later on; The Cutflow is better observed in the histograms
    std::ofstream _outputCutflow;
    // Input file with the m_HH reweighting factors
    std::ifstream _reweightingInputFile_mHH;
    doubles _reweightingInputValues_mHH;
    // Input file with the pT_HH reweighting factors
    std::ifstream _reweightingInputFile_pTHH;
    doubles _reweightingInputValues_pTHH;
    
    int _rawEventCount = 0;
    // Analysis Option INVISIBLES: whether to include invisible final state particles (neutrinos) or not
    bool _includeInvisibles = false;
    // Analysis Option MUONS: whether to include Muons in jet reco or not; could be removed and instead included by default
    bool _includeMuonsInJets = false;
    // Analysis Option TRUEBH: whether to calculate with the real Higgs momentum instead of the invariant dibjet momentum
    bool _trueHFromBjet = false;
    // Analysis Option REWEIGHTING: whether  to apply weights (bool) and to which sample (size_t). 
    //                                 Designed for an m_HH based reweighting of the SM sample to some EFT sample.
    bool _reweighting;
    size_t _reweightingNr;
    // Analysis Option IDNR: get the analyzed datasets identification number. 
    //                       Required for the output file naming: expect either "123456" or "123456_test"
    std::string _dataIdNr;

    /// @name Analysis methods 
    /// @{

    /// Book histograms and initialise projections before the run
    void init() {

      // standard order of the options: INVISIBLES MUONS TRUEBH REWEIGHTING IDNR (MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE:MUONS=TRUE:TRUEBH=TRUE:IDNR=xyz)
      /// @note IDNR must be last, so that the _test option in local_jO.py works, which appends a '_test' flag to IDNR
      _includeInvisibles = getOption("INVISIBLES",true);
      _includeMuonsInJets = getOption("MUONS",true);
      _trueHFromBjet = getOption("TRUEBH",true);
      _reweightingNr = getOption<size_t>("REWEIGHTING",0);
      _reweighting = _reweightingNr;
      _dataIdNr = getOption("IDNR");
      if (_dataIdNr.empty()) {
        std::cerr << YELLOW "Error: " RESET "The analysis identification number was not provided." << std::endl;
        std::cerr << YELLOW "Error: " RESET "It is required and can be provided by the Analysis Option IDNR." << std::endl;
        std::exit(EXIT_FAILURE);
      }

      // Open output files
      if (!_outputFileGeneral.is_open()) _outputFileGeneral.open("outputGeneral.txt");
      if (!_outputCutflow.is_open()) _outputCutflow.open("outputCutflow.txt");
      std::stringstream _fileName;
      _fileName << "./plotting_outputs/plotting_output_" << _dataIdNr << ".csv";
      if (!_outputCSV.is_open()) _outputCSV.open(_fileName.str());
      if (!(_outputFileGeneral.is_open() && _outputCutflow.is_open() && _outputCSV.is_open())) {
        std::cerr << YELLOW "Error: " RESET "One of the files 'outputGeneral.txt', 'outputCutflow.txt' or '" << _fileName.str() << "' could not be opened." << std::endl;
        std::exit(EXIT_FAILURE);
      }

      // Open the reweighting input file, if applicable
      // And check first if the current dataset is the SM (which schould always be the one that is reweighted)
      if (_reweighting && (_dataIdNr.substr(0, 6) != "600459")) {
        std::cerr << YELLOW "Warning: " RESET "You tried to reweight a non SM sample." << std::endl;
        std::cerr <<        "         "       "-> This will be ignored!" << std::endl;
        _reweighting = false;
      }
      if (_reweighting) {
        // Open and read the m_HH reweighting file
        std::stringstream _inputFileName_mHH;
        _inputFileName_mHH << "/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_inputs/" << _reweightingNr << "_mHH.txt";
        _reweightingInputFile_mHH.open(_inputFileName_mHH.str());
        if (!_reweightingInputFile_mHH.is_open()) {
          std::cerr << YELLOW "Error: " RESET "The m_HH reweighting input file could not be opened." << std::endl;
          std::exit(EXIT_FAILURE);
        }
        // Reading the m_HH reweighting file to the std::vector<double> _reweightingInputValues
        double i;
        while ( _reweightingInputFile_mHH >> i ) {
          _reweightingInputValues_mHH.push_back(i);
        }

        
        // Open and read the pT_HH reweighting file
        std::stringstream _inputFileName_pTHH;
        _inputFileName_pTHH << "/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_inputs/" << _reweightingNr << "_pTHH.txt";
        _reweightingInputFile_pTHH.open(_inputFileName_pTHH.str());
        if (!_reweightingInputFile_pTHH.is_open()) {
          std::cerr << YELLOW "Error: " RESET "The pT_HH reweighting input file could not be opened." << std::endl;
          std::exit(EXIT_FAILURE);
        }
        // Reading the pT_HH reweighting file to the std::vector<double> _reweightingInputValues
        double j;
        while ( _reweightingInputFile_pTHH >> j ) {
          _reweightingInputValues_pTHH.push_back(j);
        }
      }


      // Initialise and register projections

      // The basic final-state projection:
      // all final-state particles
      /// @todo include overall eta acceptance? (Cuts::abseta < 4.9)
      const FinalState fs;

      // The final-state particles declared above are clustered using FastJet with
      // the anti-kT algorithm and a jet-radius parameter 0.4 (from JHEP07(2023)040)
      // muons and neutrinos are included or excluded based on the respective Analysis Options INVISIBLES and MUONS
      /// @todo ALL or DECAY?
      const double jet_radius = 0.4;  // standard is 0.4
      FastJets jetfs(fs, JetAlg::ANTIKT, jet_radius, _includeMuonsInJets ? JetMuons::ALL : JetMuons::NONE, _includeInvisibles ? JetInvisibles::ALL : JetInvisibles::NONE);  
      declare(jetfs, "jets");

      _outputCSV << "Neutrinos: " << getOption("INVISIBLES") << ", Muons: " << getOption("MUONS") << ", TrueBH: " << getOption("TRUEBH") << ", R = " << jet_radius << std::endl;

      // The taus are not part of the final state, but Rivet can find them automatically
      // The taus are not dressed with photons in this step.
      // Instead this is done later using the truth level information.
      /// @todo include overall eta acceptance? (Cuts::abseta < 4.9)
      TauFinder taus(TauDecay::ANY);
      declare(taus, "Taus");

      /// @todo MET could be used later
      // Missing momentum
      declare(MissingMomentum(fs), "MET");

      // Book two cutflows, one for the Taus, one for the Bjets.
      const strings cfheaders = {"Taus", "Bjets"};
      // Define the columns for each cutflow.
      /// @bug There was a problem when adding a new line in the label e.g.
      /// input: "Basic cuts\n(\\texttt{JHEP07(2023)040})"
      /// error: before creating the Histogram.py files
      ///        terminate called after throwing an instance of 'std::out_of_range'; what():  vector::_M_range_check: __n (which is 4) >= this->size() (which is 4)
      /// input: "Basic cuts\\newline(\\texttt{JHEP07(2023)040})"
      /// error: when running the Histogrum.py files
      ///        RuntimeError: latex was not able to process the following string: b'Basic cuts\\\\n(\\\\mathrmtt{JHEP07(2023)040})'
      /// @remark all '\text[...]' entries get changed to '\mathrm[...]' from the YODA plotting engine 
      /// see also: YODA Repository (release-2-0-x) /data/texmf/tex/latex/SIunits/SIunits.sty
      ///       or: YODA Repository (release-2-0-x) /data/texmf/tex/latex/sfmath/sfmath.sty
      /// possible solution: replace all '\mathrm' in the Histogram.py files by '\text'
      const strings cfnames_Taus = {"Taus and Jets", "Higgs as parent", "Basic cuts (JHEP07(2023)040)", "bb$\\tau\\tau$", "110 GeV $\\leq m_{\\tau\\tau} \\leq 140$ GeV"};
      const strings cfnames_Bjets_trueH = {"Taus and Jets", "Bjets", "Basic cuts (JHEP07(2023)040)", "Higgs Boson from Bjet", "bb$\\tau\\tau$", "110 GeV $\\leq m_\\text{bb} \\leq 140$ GeV"};
      const strings cfnames_Bjets = {"Taus and Jets", "Bjets", "Basic cuts (JHEP07(2023)040)", "bb$\\tau\\tau$", "110 GeV $\\leq m_\\text{bb} \\leq 140$ GeV"};
      book(_cutflows, cfheaders, {cfnames_Taus, _trueHFromBjet ? cfnames_Bjets_trueH : cfnames_Bjets});

      // Book histograms
      book(_h["m_tautau"],         "m_tautau",  60,  _includeInvisibles ? 115. : 0., _includeInvisibles ? 135. : 250);
      book(_h["m_bb"],                 "m_bb",  60,   _trueHFromBjet ? 115. : 0., _trueHFromBjet ? 135. : 250);
      book(_h["m_HH_normal"],   "m_HH_normal",  60,   0., 1200.);
      // {250.861, 328.75, 350.601, 363.568, 375.227, 385.669, 396.675, 407.563, 418.632, 430.021, 442.308, 455.664, 470.836, 487.574, 507.723, 531.522, 559.657, 598.675, 654.688, 771.67}
      // Last attempt
      // book(_h["m_HH"],                 "m_HH",  {0., 240., 260., 294., 328.75, 350.601, 363.568, 375.227, 385.669, 396.675, 407.563, 418.632, 430.021, 442.308, 455.664, 470.836, 487.574, 507.723, 531.522, 559.657, 598.675, 654.688, 712., 771.67, 847.149, 919.972, 973.179, 1063.85, 1150., 1250., 1350., 1450., 1575., 1700.});
      // Reducing slightly the number of bins between 350 GeV and 500 GeV
      book(_h["m_HH"],                 "m_HH",  {0., 240., 260., 290., 330., 360.0, 380.0, 400.0, 420., 440., 460., 480., 500., 530., 560., 600., 650., 710., 770., 850., 920., 970., 1060., 1150., 1250., 1350., 1450., 1575., 1700.});
      book(_h["pT_HH_normal"], "pT_HH_normal",  60,   0., 200.);
      // book(_h["pT_HH"],               "pT_HH",  {0.0, 3.0, 6.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 20.0, 21.0, 22.0, 23.0, 24.0, 25.0, 26.0, 27.0, 28.0, 29.0, 30.0, 31.0, 32.0, 33.0, 34.0, 35.0, 36.0, 37.0, 38.0, 39.0, 40.0, 41.0, 42.0, 43.0, 44.0, 45.0, 46.0, 47.0, 48.0, 49.0, 50.0, 51.0, 52.0, 53.0, 54.0, 55.0, 56.0, 57.0, 58.0, 59.0, 60.0, 61.0, 62.0, 63.0, 64.0, 65.0, 66.0, 67.0, 68.0, 69.0, 70.0, 71.0, 72.0, 73.0, 74.0, 75.0, 78.0, 81.0, 84.0, 87.0, 90.0, 93.0, 96.0, 99.0, 102.0, 105.0, 108.0, 111.0, 114.0, 117.0, 120.0, 123.0, 126.0, 129.0, 132.0, 135.0, 138.0, 141.0, 144.0, 147.0, 150.0, 153.0, 156.0, 159.0, 162.0, 165.0, 168.0, 171.0, 174.0, 177.0, 197.0, 217.0, 237.0, 257.0, 277.0, 297.0, 317.0, 337.0, 357.0, 377.0, 397.0, 417.0, 437.0, 457.0, 477.0, 497.0, 517.0, 567.0, 600.0, 650.0});  // , 700.0, 800.0, 900.0, 1000.});
      // much coarser
      book(_h["pT_HH"],               "pT_HH",  {0.0, 3., 6., 9., 12., 15., 18., 21., 24., 27., 30.0, 35., 40.0, 50.0, 60.0, 70.0, 87.0, 110.0, 140.0, 170.0, 230.0, 300.0, 400.0, 500.0, 600.0, 650.0});  // , 700.0, 800.0, 900.0, 1000.});
      book(_h["pT_H_lead"],       "pT_H_lead",  60,   0., 500.);
      book(_h["pT_H_sublead"], "pT_H_sublead",  60,   0., 500.);
      book(_h["n_Jet"],               "n_Jet",  26, -0.5, 25.5);
      
      // NEW:
      /// Done:
      book(_h["dR_HH"],                "dR_HH",  30,   0., 6.);
      book(_h["dR_bb"],                "dR_bb",  30,   0., 6.);
      book(_h["dR_tautau"],        "dR_tautau",  30,   0., 6.);
      book(_h["dR_b1tau1"],        "dR_b1tau1",  30,   0., 6.);
      book(_h["dR_b2tau2"],        "dR_b2tau2",  30,   0., 6.);
      book(_h["HT_Jets"],            "HT_Jets",  60,   0., 2000.);
      book(_h["MET"],                    "MET",  60,   0., 500.);
      book(_h["pT_Jet_lead"],       "pT_Jet_lead",  60,   0., 500.);
      book(_h["pT_Jet_sublead"], "pT_Jet_sublead",  60,   0., 500.);
      book(_h["eta_HH"],              "eta_HH",  60,  -8., 8.);

      // dr zwischen bs, taus, leadingb, leading taus, sub...
      // HT
      // MET
      // pt von leading jet (non bjet)
      // pt von subleading jet (non bjet)
      // eta HH  related ptHH, njets
      // dr HH

      // Book correlation histogram
      book(_c["corr_mHH_NJet"], "corr_mHH_NJet", 40, 0.0, 1600.0
                                               ,  8, 0.5,    8.5);
      book(_c["corr_mHH_pTHH"], "corr_mHH_pTHH", 40, 0.0, 1600.0
                                               , 40, 0.0,  400.0);
      book(_c["corr_pTHH_NJet"], "corr_pTHH_NJet", 40, 0.0, 400.0
                                                 ,  8, 0.5,   8.5);
      // for (const auto& [_histo_name, _histo]: _c ) {
      //   book(_ec["e_"s+_histo_name], "e_"s+_histo_name, 1, 0.0, 1.0
      //                                                 , 1, 0.0, 1.0);
      // }

      // Book a dummy histogram for the overflow bin handling
      for (const auto& [_histo_name, _histo]: _h ) {
        book(_e["e_"s+_histo_name],  "e_"s+_histo_name, 1, 0.0, 1.0);
      }

    }


    /// Perform the per-event analysis
    void analyze(const Event& event) {

      _cutflows->groupfillinit();
      _rawEventCount ++;
      _outputFileGeneral << "Event: " << _rawEventCount << std::endl;

      
      // Retreive MET
      const double MET = apply<MissingMomentum>(event, "MET").missingPt();
      
      // Retrieve clustered jets, sorted by pT
      /// @note could already include minimum pT cut here
      Jets jets = apply<FastJets>(event, "jets").jetsByPt();
      
      // Retrieve taus, sorted by pT
      Particles taus = apply<TauFinder>(event, "Taus").particlesByPt();
      
      /// @todo why does the following always return false?
      // if (_cutflows->groupfillnext((taus.size()>0 && jets.size()>0))) vetoEvent;  // "Taus and Jets",
      // I'm a bit unsure about the
      // logic of the if statement
      // here, but it seems to be
      // correct.. (see EXAMPLE_CUTFLOW.cc)
      // Use this instead:
      _cutflows->groupfillnext((taus.size()>0 && jets.size()>0));  // "Taus and Jets",
      if ( !(taus.size()>0 && jets.size()>0) ) {
        std::cerr << YELLOW "Warning: " RESET "somethinng vetoed 0" << std::endl;
        std::cout << YELLOW "Warning: " RESET "somethinng vetoed 0" << std::endl;
        vetoEvent;
      };
      
      // Filter for the the correct taus descending from a Higgs
      Particles taus_filtered;
      for (const Particle& tau : taus) {
        if (hasHiggsParent(tau)) {
          taus_filtered.push_back(tau);
        }
      }
      // Replace taus with taus_filtered
      taus = taus_filtered;
      
      // Retreive and dress visible or invisible taus based on the Analysis Option INVISIBLES
      for (Particle& tau : taus) {
        FourMomentum correct_tau_momentum;
        // Sum up the momentum of all descendants
        if(tau.children().empty()) {
          correct_tau_momentum += tau.momentum();
          std::cerr << YELLOW "Warning: " RESET "No child descending from the tau lepton. Its momentum was added directly." << std::endl;
        } 
        else {
          correct_tau_momentum += totalDescendantsMomentum(tau, _includeInvisibles);
        }
        // Add the momentum of all radiated photons
        correct_tau_momentum += totalRadiatedPhotonMomentum(tau);
        tau.setMomentum(correct_tau_momentum);
      }
      
      _cutflows->fillnext("Taus",taus.size()>1);  // "Higgs as parent"
      
      // Find bjets:
      // Select jets ghost-associated to B-hadrons with a certain fiducial selection
      /// @note other analyses often apply cuts here (e.g. Cuts::abseta < 2.5)
      Jets bjets = select(jets, hasBTag());
      _cutflows->fillnext("Bjets", bjets.size()>1);  // "Bjets"

      Jets no_bjets = select(jets, !hasBTag());
      _outputFileGeneral << "check number of jets: " << jets.size() << " = " << bjets.size()+no_bjets.size() << " ?" << std::endl;
      
      // Apply basic cuts on taus and bjets:
      /// @todo Double check the cuts w.r.t. to the paper JHEP07(2023)040. Make it an Analysis Option
      // bjets = select(bjets, (Cuts::pT > 20*GeV && Cuts::abseta < 2.5) || (Cuts::pT > 30*GeV && Cuts::abseta > 2.5 && Cuts::abseta < 4.5));
      // taus = select(taus, Cuts::pT > 20*GeV && Cuts::abseta < 2.5 && !(Cuts::abseta > 1.37 && Cuts::abseta < 1.52));
      _cutflows->fillnext("Taus", taus.size()>1);  // "Basic cuts (JHEP07(2023)040)"
      _cutflows->fillnext("Bjets", bjets.size()>1);  // "Basic cuts (JHEP07(2023)040)"
      
      // Retreive the true Higgs from the bjets based on the Analysis Option TRUEBH
      Particle higgs_from_bjets;
      if (_trueHFromBjet) {
        size_t _count = 0;
        for (const Jet& bjet : bjets) {
          ++ _count;
          // Particles bjet_constituents = bjet.particles();
          // std::vector<bool> ancestor_values;
          // bool higgs_is_ancestor = false;
          
          // // Find the bjet with higgs as ancestor, so that only higgses from more or less correctly reconstructed jets are counted
          // for (const Particle& constituent : bjet_constituents) {
          //   ancestor_values.push_back(hasHiggsParent(constituent, true));
          // }
          // // If at least half the constituants has a Higgs boson as ancestor, it be retreived
          // higgs_is_ancestor = majorityIsTrue(ancestor_values);  
          
          // Retreive the Higgs boson
          // if (higgs_is_ancestor) {
          higgs_from_bjets = retreiveHiggsFromBjet(bjet);
          // if (!isHiggs(higgs_from_bjets)) {
          //   std::cerr << YELLOW "Warning: " RESET "retreiving Higgs has failed in " << _count << ". iteration." << std::endl;
          // }
          if (isHiggs(higgs_from_bjets)) {
            break;
          } else {
            std::cerr << YELLOW "Warning: " RESET "retreiving Higgs has failed in " << _count << ". iteration." << std::endl;
          }
          // }

          // // If it was found, there is no need to proceed with searching
          // if (higgs_from_bjets.abspid() == PID::HIGGS) {
          //   break;
          // }
        }

        // Validate the Higgs boson
        if (!isHiggs(higgs_from_bjets)) {  //  || !isBottom(higgs_from_bjets.children()[0]) is checked further down
          std::cerr << YELLOW "Warning: " RESET "Higgs was not found, event " << _rawEventCount << " is vetoed!" << std::endl;
          std::cout << YELLOW "Warning: " RESET "Higgs was not found, event " << _rawEventCount << " is vetoed!" << std::endl;
          vetoEvent;
        }
        
        _cutflows->fillnext("Bjets");  // "Higgs Boson from Bjet"

        // Discard all events with too little bjets or #taus != 2
        /// @note cannot use groupfillnext() after filling only "Bjets" once
        /// I'm unsure what happens, but might be undefined behavior
        if (!_cutflows->fillnext("Taus",(taus.size() == 2) && isHiggs(higgs_from_bjets))) {
          std::cerr << YELLOW "WARNING:" RESET " an event is vetoed after Taus fillnext()" << std::endl;
          std::cout << YELLOW "WARNING:" RESET " an event is vetoed after Taus fillnext()" << std::endl;
          vetoEvent;
        };  // "bb$\\tau\\tau$"
        if (!_cutflows->fillnext("Bjets",(taus.size() == 2) && isHiggs(higgs_from_bjets))) {
          std::cerr << YELLOW "WARNING:" RESET " an event is vetoed after Bjets fillnext()" << std::endl;
          std::cout << YELLOW "WARNING:" RESET " an event is vetoed after Bjets fillnext()" << std::endl;
          vetoEvent;
        };  // "bb$\\tau\\tau$"
      }
      else {
        // Discard all events with too little bjets or #taus != 2
        if (!_cutflows->groupfillnext((taus.size() == 2) && (bjets.size() >= 2))) {
          std::cerr << YELLOW "WARNING:" RESET " groupfillnext has been vetoed" << std::endl;
          std::cout << YELLOW "WARNING:" RESET " groupfillnext has been vetoed" << std::endl;
          vetoEvent;
        };  // "bb$\\tau\\tau$"
      }
      
      
      // Calculate all physical quantities that will be used for filling the histograms:

      // Single tau momenta, sorted by pT
      FourMomenta tau_momenta = {taus[0].mom(), taus[1].mom()};
      tau_momenta = sortByPt(tau_momenta);
      // Ditau momentum
      FourMomentum mom_tautau = tau_momenta[0] + tau_momenta[1];
      // Ditau invariant mass
      const double m_tautau = mom_tautau.mass();
      
      // Single b momenta, sorted by pT
      FourMomenta b_momenta;
      // Dibjet momentum
      FourMomentum mom_bb;
      // Dibjet invariant mass
      double m_bb = 0.; // Default value of 0. needed for set_best_mass() function
      
      if (!_trueHFromBjet) {
        /// @note Two options for calculating the bjet mass, toggle comment for switching between them
        
        b_momenta = {bjets[0].mom(), bjets[1].mom()};
        b_momenta = sortByPt(b_momenta);
        
        // // 1st option: Take the first two bjets (sorted by pt):
        // mom_bb = b_momenta[0] + b_momenta[1];
        // m_bb = mom_bb.mass();
        
        // 2nd option: Take the pair of bjets closets to the higgs mass:
        set_best_mass(bjets,mom_bb,m_bb);
      } 
      else {
        // Retreive mom_bb and m_bb from the Higgs boson momentum
        // isHiggs(higgs_from_bjets) was checked above (if _trueHFromBjets)
        
        _outputFileGeneral << "Number of children from the bHiggs: " << higgs_from_bjets.children().size() << ", the first child has PID = " << higgs_from_bjets.children()[0].pid() << std::endl;        
        
        // Check if I got the correct Higgs
        if (higgs_from_bjets.children()[0].abspid() != PID::BQUARK) {
          // Found that in 5 of 2000 events, the Higgs Boson retrieved from bJets is actually belonging to taus. Veto the events for now.
          std::cerr << YELLOW "Warning: " RESET "bH is actually the mother of taus, event " << _rawEventCount << " is vetoed!" << std::endl;
          std::cout << YELLOW "Warning: " RESET "bH is actually the mother of taus, event " << _rawEventCount << " is vetoed!" << std::endl;
          vetoEvent;
        }
        
        _outputFileGeneral << "Momentum check for bs retreived from bH: " << (higgs_from_bjets.children()[0].mom()+higgs_from_bjets.children()[1].mom()) << " = " << higgs_from_bjets.mom() << " ? " << std::endl;
        
        b_momenta = {higgs_from_bjets.children()[0].mom(), higgs_from_bjets.children()[1].mom()};
        b_momenta = sortByPt(b_momenta);

        mom_bb = higgs_from_bjets.momentum();
        m_bb = mom_bb.mass();
      }
      FourMomentum mom_HH = mom_bb + mom_tautau;
      const double m_HH = mom_HH.mass();
      const double pT_HH = mom_HH.pt();
      FourMomenta mom_both_higgses = {mom_bb,mom_tautau};
      mom_both_higgses = sortByPt(mom_both_higgses);
      
      // NEW:
      const double dR_HH = deltaR(mom_both_higgses[0], mom_both_higgses[1]);
      const double dR_bb = deltaR(b_momenta[0], b_momenta[1]);
      const double dR_tautau = deltaR(tau_momenta[0], tau_momenta[1]);
      const double dR_b1tau1 = deltaR(b_momenta[0],tau_momenta[0]);
      const double dR_b2tau2 = deltaR(b_momenta[1],tau_momenta[1]);
      // double HT_Jets = 0.;
      // for (const Jet& _jet: jets) {
      //   HT_Jets += _jet.pT();
      // }
      // const double HT_Jets = sum(jets, Kin::pT, 0.0);  // IntelliSense is seeing something, but this formulation compiles

      double HT_Jets = 0.;
      for (const Jet& _jet: select(jets, Cuts::pT > 30*GeV)) {
        _outputFileGeneral << "jet_pT check: " << _jet.pT() << std::endl;
        HT_Jets += _jet.pT();
      }
      _outputFileGeneral << "HT_Jets = " << HT_Jets << std::endl;

      const double eta_HH = mom_HH.eta();
      const double n_Jet = select(jets,Cuts::pT > 30*GeV).size();
      
      
      // reweighting
      double _reweightingConst = 1.;
      if (_reweighting) {
        // _h["m_HH"].binning().edges<0>();  // w/o overflow bins
        // _h["m_HH"].binning().axis<0>().edges();  // w overflow bins
        // Set the reweighting factor based on the value of m_HH
        doubles _histogramEdges_mHH = _h["m_HH"].binning().axis<0>().edges();
        auto _it_edges_mHH = _histogramEdges_mHH.begin();
        auto _it_values_mHH = _reweightingInputValues_mHH.begin();
        for ( ; _it_edges_mHH+1 != _histogramEdges_mHH.end(); ++_it_edges_mHH, ++_it_values_mHH) {
          if ((*_it_edges_mHH <= m_HH) && (m_HH <= *(_it_edges_mHH+1))) {
            // _reweightingConst = *_it_values_mHH;

            doubles _histogramEdges_pTHH = _h["pT_HH"].binning().axis<0>().edges();
            auto _it_edges_pTHH = _histogramEdges_pTHH.begin();
            auto _it_values_pTHH = _reweightingInputValues_pTHH.begin();
            for ( ; _it_edges_pTHH+1 != _histogramEdges_pTHH.end(); ++_it_edges_pTHH, ++_it_values_pTHH) {
              if ((*_it_edges_pTHH <= pT_HH) && (pT_HH <= *(_it_edges_pTHH+1))) {
                /// @todo how to concentrate them?
                _reweightingConst = (*_it_values_pTHH) * (*_it_values_mHH);
                break;
              }
            }

            break;
          }
        }
      }
      
      
      // Fill the histograms with the two single Higgs boson masses and the mass of the dihiggs system; in GeV
      _h["m_bb"]->fill(m_bb/GeV, _reweightingConst);
      _h["m_tautau"]->fill(m_tautau/GeV, _reweightingConst);
      _h["m_HH_normal"]->fill(m_HH/GeV, _reweightingConst);
      _h["m_HH"]->fill(m_HH/GeV, _reweightingConst);
      // pT_HH
      // pT_H_lead
      // pT_H_sublead
      // n_Jet > 30GeV (gegen soft divergenz)
      _h["pT_HH_normal"]->fill(pT_HH/GeV, _reweightingConst);
      _h["pT_HH"]->fill(pT_HH/GeV, _reweightingConst);
      _h["pT_H_lead"]->fill(mom_both_higgses[0].pt()/GeV, _reweightingConst);
      _h["pT_H_sublead"]->fill(mom_both_higgses[1].pt()/GeV, _reweightingConst);
      _h["n_Jet"]->fill(n_Jet, _reweightingConst);
      
      // NEW:
      _h["dR_HH"]->fill(dR_HH, _reweightingConst);
      _h["dR_bb"]->fill(dR_bb, _reweightingConst);
      _h["dR_tautau"]->fill(dR_tautau, _reweightingConst);
      _h["dR_b1tau1"]->fill(dR_b1tau1, _reweightingConst);
      _h["dR_b2tau2"]->fill(dR_b2tau2, _reweightingConst);
      _h["HT_Jets"]->fill(HT_Jets/GeV, _reweightingConst);
      _h["MET"]->fill(MET/GeV, _reweightingConst);
      _h["eta_HH"]->fill(eta_HH, _reweightingConst);
      if (!no_bjets.empty()) {
        _h["pT_Jet_lead"]->fill(no_bjets[0].pT()/GeV, _reweightingConst);
      } 
      else if (no_bjets.size() > 1) {
        _h["pT_Jet_sublead"]->fill(no_bjets[1].pT()/GeV, _reweightingConst);
      }


      // Fill correlation histograms
      _c["corr_mHH_NJet"]->fill({m_HH, n_Jet}, _reweightingConst);
      _c["corr_mHH_pTHH"]->fill({m_HH, pT_HH}, _reweightingConst);
      _c["corr_pTHH_NJet"]->fill({pT_HH, n_Jet}, _reweightingConst);

      
      
      // book(_h["dR_HH"],                "dR_HH",  60,   0., 50.);
      // book(_h["dR_bb"],                "dR_bb",  60,   0., 50.);
      // book(_h["dR_tautau"],        "dR_tautau",  60,   0., 50.);
      // book(_h["HT_jets"],       "HT_jets", 60,   0., 1000.);
      // book(_h["MET"],       "MET", 60,   0., 1000.);
      // book(_h["eta_HH"],       "eta_HH",  60,  -8, 8);
      // book(_h["pT_Jet_lead"],       "pT_Jet_lead",  60,   0., 500.);
      // book(_h["pT_Jet_sublead"],       "pT_Jet_sublead",  60,   0., 500.);
      // book(_h["dR_b1tau1"],        "dR_b1tau1",  60,   0., 50.);
      // book(_h["dR_b2tau2"],        "dR_b2tau2",  60,   0., 50.);
      /// @todo
      // done



      // dr zwischen bs, taus, leadingb, leading taus, sub...
      // HT
      // MET
      // pt von leading jet (non bjet)
      // pt von subleading jet (non bjet)
      // eta HH  related ptHH, njets
      // dr HH
      // next steps 2d reweighting with njets work in progress
      // 2slides pro WC
      // clonclusion auf die slide
      // kringel malen wo es wichtig ist in den plots
      // generell: möglichst viel Text pro slide, alles schon in details erklären was zu sehen ist.
      // muss dann nächste Woche auch mein Thema final formulieren
      // 


      // benedikt
      // calculate second reweighting factors after first reweighting
      // erst pt_HH dann m_HH weil per kostruktion die zweite am ende richtig ist
      // gröberes binning
      // sinnvollere ratio pannels, eventuell 2
      // 
      if (!(m_bb<=140*GeV && m_bb>=110*GeV)) {
        std::cerr << YELLOW "ERROR: " RESET "m_bb is outside the expected range" YELLOW "!!!" RESET " It has a value of " << m_bb << std::endl;
      }
      _cutflows->fillnext("Taus",(m_tautau<=140*GeV && m_tautau>=110*GeV));  // "110 GeV <= m_tautau <= 140 GeV"
      _cutflows->fillnext("Bjets",(m_bb<=140*GeV && m_bb>=110*GeV));  // "110 GeV <= m_bb <= 140 GeV"

      // Apply a missing-momentum cut
      // if (apply<MissingMomentum>(event, "MET").missingPt() < 30*GeV)  vetoEvent;

    }


    /// Normalise histograms etc., after the run
    void finalize() {
      _outputCSV << "crossSection() " << sumOfWeights() << std::endl;
      _outputCSV << "sumOfWeights() " << crossSection() << std::endl;
      scale(_h, crossSection()/sumOfWeights());
      // normalize(_h, 1);
      
      /// @note By taking the ->path() from _h, the original histogram is replaced with the Estimate one and _e stays empty:
      /// *_e["e_m_HH"] = _h["m_HH"]->mkEstimate(_h["m_HH"]->path(), "stats", true, 1.0);
      /// On the other hand, taking the ->path() from _e would store the new histogram in _e. 
      /// *_e["e_m_HH"] = _h["m_HH"]->mkEstimate(_e["e_m_HH"]->path(), "stats", true, 1.0);
      /// It turns out: the first option does not quite work, though I do not knwo why.
      /// Hence: create one dummy histo for each original histo and store it in the path of _e
      /// Doc: pre last option:  bool:  divbyvol
      ///      last option:     float:  width of the displayed overflowbin (in units of the resp. histogram). Matches the width of the last regular bin.
      for (const auto& [_histo_name, _histo] : _h) {
        const double _width_of_last_bin = _histo.binning().widths<0>().back();
        *_e["e_"s+_histo_name] = _histo->mkEstimate(_e["e_"s+_histo_name]->path(), "stats", true, _width_of_last_bin);
        
        _outputFileGeneral << "histo name: " << _histo_name << std::endl;
        _outputFileGeneral << "histo binning check, widths: " << _histo.binning().widths<0>() << std::endl;
        _outputFileGeneral << "edges: " << _histo.binning().edges<0>() << std::endl;
      }
      
      // for (const auto& [_histo_name, _histo] : _c) {
      //   const doubles _histo_bins2D = _histo.binning().edges<0>();
      //   const double _width = ( _histo_bins2D.back() - _histo_bins2D.front() ) * 0.1;
      //   _outputFileGeneral << "histo name: " << _histo_name << " overflow bin width: " << _width << " is 120 or 1?" << std::endl;
      //   _outputFileGeneral << "histo edges: " << _histo_bins2D << std::endl;
      //   // *_ec["e_"s+_histo_name] = _histo->mkEstimate(_ec["e_"s+_histo_name]->path(), "stats", false, _width);
      // }

      if (_outputFileGeneral.is_open()) {
        for (const auto& [_histo_name, _histo] : _h) {
          _outputCSV << _histo_name << "_integral " << _histo->integral() << std::endl;
        }
      }

      _cutflows->binAt("Taus")->normalizeFirst(_rawEventCount);
      _cutflows->binAt("Bjets")->normalizeFirst(_rawEventCount);
      // MSG_INFO("CUTFLOWS:\n\n" << _cutflows);
      _cutflows->print(_outputCutflow);

      if (_outputFileGeneral.is_open()) _outputFileGeneral.close();
      if (_outputCutflow.is_open()) _outputCutflow.close();
      /// @note closing _outputCSV here also implies that things can only be written to it in the first call of finalize()
      if (_outputCSV.is_open()) _outputCSV.close();
      if (_reweightingInputFile_mHH.is_open()) _reweightingInputFile_mHH.close();
      if (_reweightingInputFile_pTHH.is_open()) _reweightingInputFile_pTHH.close();

    }

    void set_best_mass(const Jets& jets, FourMomentum& best_mom, double& best_mass) {
      if (jets.size() < 2) {
        std::cerr << YELLOW "Error: " RESET "Not enough jets for set_best_mass." << std::endl;
        std::exit(EXIT_FAILURE);
      };
      double m_higgs = 125*GeV;
      double delta_m = 20*TeV;  // starting with very high difference
      for (size_t i = 0; i < jets.size(); i++) {
        for (size_t j = 0; j < i; j++) {
          FourMomentum current_mom = jets[i].mom() + jets[j].mom();
          if (delta_m > std::abs(current_mom.mass()-m_higgs)) {
            best_mass = current_mom.mass();
            best_mom = current_mom;
            delta_m = std::abs(current_mom.mass()-m_higgs);
          }
        }
      }
    }

    void set_best_mass(const Particles& taus, FourMomentum& best_mom, double& best_mass) {
      if (taus.size() < 2) {
        std::cerr << YELLOW "Error: " RESET "Not enough partilces for set_best_mass." << std::endl;
        std::exit(EXIT_FAILURE);
      };
      double m_higgs = 125*GeV;
      double delta_m = 20*TeV;  // starting with very high difference
      for (size_t i = 0; i < taus.size(); i++) {
        for (size_t j = 0; j < i; j++) {
          FourMomentum current_mom = taus[i].mom() + taus[j].mom();
          if (delta_m > std::abs(current_mom.mass()-m_higgs)) {
            best_mass = current_mom.mass();
            best_mom = current_mom;
            delta_m = std::abs(current_mom.mass()-m_higgs);
          }
        }
      }
    }

    double best_mass(const Particles& taus) {
      double m_higgs = 125*GeV;
      double delta_m = 20*TeV;  // starting with very high difference
      double best_mass = 0.;
      for (size_t i = 0; i < taus.size(); i++) {
        for (size_t j = 0; j < i; j++) {
          FourMomentum _mom = taus[i].mom() + taus[j].mom();
          if (delta_m > std::abs(_mom.mass()-m_higgs)) {
            best_mass = _mom.mass();
            delta_m = std::abs(best_mass-m_higgs);
          }
        }
      }
      return best_mass;
    }

    double best_mass(const Jets& bjets) {
      double m_higgs = 125*GeV;
      double delta_m = 20*TeV;  // starting with very high difference
      double best_mass = 0.;
      for (size_t i = 0; i < bjets.size(); i++) {
        for (size_t j = 0; j < i; j++) {
          FourMomentum _mom = bjets[i].mom() + bjets[j].mom();
          if (delta_m > std::abs(_mom.mass()-m_higgs)) {
            best_mass = _mom.mass();
            delta_m = std::abs(best_mass-m_higgs);
          }
        }
      }
      return best_mass;
    }

    bool hasHiggsParent(const Particle& particle, bool isNotTau = false) {
      bool outcome = false;
      for (const Particle& parent : particle.parents()) {
        if (parent.pid() == PID::HIGGS) { // @todo wieso steht hier nur .pid() und nicht .abspid()?
          return true;
        } else if (parent.abspid() == PID::TAU) {
          outcome = hasHiggsParent(parent, isNotTau);
        } else if (isNotTau) {
          outcome = hasHiggsParent(parent, isNotTau);
        }
        if (outcome) return outcome;
      }
      // returns false if the list was empty (i.e. the particle did not have any parents)
      return outcome;
    }

    bool majorityIsTrue(const std::vector<bool>& values) {
      size_t trueCount = std::accumulate(values.begin(), values.end(), 0);
      _outputFileGeneral << "Compare length and trueCount: length: " << values.size() << " count: " << trueCount << std::endl; 
      return trueCount > values.size() / 2;
    }

    Particle retreiveHiggsFromBjet(const Jet& bjet) {
      Particle higgs;
      for (const Particle& constituent : bjet.particles()) {
        // I assume the higgs it self is not part of the bjet particles.
        higgs = findHiggsInAncestors(constituent);
        if (isHiggs(higgs) && isBottom(higgs.children()[0])) {
          break;
        }
      }
      return higgs;
    } 

    Particle findHiggsInAncestors(const Particle& constituent) {
      Particle higgs;  // Needed for the intermediate step and in case the for loop isn't entered (@a parents.size() == 0)
      for (const Particle& parent : constituent.parents()) {
        if (parent.abspid() == PID::HIGGS && isBottom(parent.children()[0])) {
          return parent;
        } else {
          // This intermediate step is needed in case the @a constituent has more than one @a parent(s)
          higgs = findHiggsInAncestors(parent);
        }
        if (higgs.abspid() == PID::HIGGS && isBottom(higgs.children()[0])) {
          return higgs;
        }
      }
      return higgs;
    }

    FourMomentum totalDescendantsMomentum(const Particle& particle, const bool& invisibles) {
      // It is expected that particle has children when calling the function for the first time
      FourMomentum total_mom;

      // Deciding whether to include neutrinos or not
      Cut children_cuts;
      if (invisibles){
        children_cuts = Cuts::NOCUT;
      } else {
        children_cuts = Cuts::abspid != PID::NU_TAU && Cuts::abspid != PID::NU_E && Cuts::abspid != PID::NU_MU;
      }

      // iterate over (visible) children
      for (const Particle& child : particle.children(children_cuts)) {
        // if the child does not have further descendants, add its mom to the total_mom
        // if the descendant is not final, add the momentum of its visible children to the total_mom
        if (child.children().empty()) {
          total_mom += child.momentum();
        } else {
          total_mom += totalDescendantsMomentum(child, invisibles);
        }
      }
      return total_mom;
    }

    FourMomentum totalRadiatedPhotonMomentum(const Particle& particle) {
      FourMomentum photon_mom;
      for (const Particle& parent : particle.parents()) {
        // If the particle has a TAU parent, look for all siblings that are PHOTON and add their momentum to photon_mom
        if (parent.abspid() == PID::TAU) {
          for (const Particle& sibling : parent.children(Cuts::abspid == PID::PHOTON)) {
            photon_mom += sibling.momentum();
          }
          photon_mom += totalRadiatedPhotonMomentum(parent);
        } 
        // Else if particle does not have HIGGS or TAU as parent, it is a problem
        else if (parent.abspid() != PID::HIGGS) {
          std::cerr << YELLOW "Warning: " RESET " Unexpected parent found in tau decay chain!" << std::endl;
        }
      }
      return photon_mom;
    }

    /// @}


    /// @name Histograms
    /// @{
      map<string, Histo1DPtr> _h;
      map<string, Estimate1DPtr> _e;
      map<string, Histo2DPtr> _c;
      // map<string, Estimate2DPtr> _ec;
    // Estimate1DPtr _e;
    CutflowsPtr _cutflows;
    /// @}


  };


  RIVET_DECLARE_PLUGIN(MY_HHBBTT_ANALYSIS);

}
