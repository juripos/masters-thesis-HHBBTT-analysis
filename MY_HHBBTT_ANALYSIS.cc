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
#define CODE_CHECK std::cerr << YELLOW "Code check" RESET "event nr.: " << _tmpEventCount << std::endl



namespace Rivet {


  /// @brief Add a short analysis description here
  class MY_HHBBTT_ANALYSIS : public Analysis {
  public:

    /// Constructor
    RIVET_DEFAULT_ANALYSIS_CTOR(MY_HHBBTT_ANALYSIS);


    /// @name Analysis methods 
    /// @{

    /// Book histograms and initialise projections before the run
    void init() {
      if ( _validation14TeV ) {
        std::cout << YELLOW "WARNING:" RESET " running in _validation14TeV = true mode" << std::endl;
        std::cerr << YELLOW "WARNING:" RESET " running in _validation14TeV = true mode" << std::endl;
      }

      // standard order of the options: INVISIBLES MUONS TRUEBH ANALYSISCUTS REWEIGHTING REWEIGHTINGVARS IDNR (e.g. MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE:MUONS=TRUE:TRUEBH=TRUE:IDNR=xyz)
      /// @note [old] IDNR must be last, so that the _test option in local_jO.py works, which appends a '_test' flag to IDNR
      _analysisCuts = getOption("ANALYSISCUTS",false);
      _includeInvisibles = getOption("INVISIBLES",!_analysisCuts);
      _includeMuonsInJets = getOption("MUONS",true);
      _trueH = getOption("TRUEBH",true);
      _reweightingNr = getOption<size_t>("REWEIGHTING",0);
      _reweighting = _reweightingNr;
      std::string _reweightingVariablesInput;
      _reweightingVariablesInput = getOption<std::string>("REWEIGHTINGVARS","");
      _dataIdNr = getOption("IDNR");
      if (_dataIdNr.empty()) {
        std::cerr << YELLOW "Error: " RESET "The analysis identification number was not provided." << std::endl;
        std::cerr << YELLOW "Error: " RESET "It is required and can be provided by the Analysis Option IDNR." << std::endl;
        std::exit(EXIT_FAILURE);
      }
      
      // Logic check
      if (_analysisCuts && _includeInvisibles) {
        std::cerr << YELLOW "Error: " RESET "You tried to include invisibles while using the analysis cuts." << std::endl;
        std::cerr << YELLOW "       " RESET "I don't think this makes sense. Exiting.." << std::endl;
        std::exit(EXIT_FAILURE);
      } else if (!_analysisCuts && !_trueH) {
        // analysis cuts w/ or w/o trueH is allowed
        // !analysis cuts is only allowed w/ trueH
        std::cerr << YELLOW "Error: " RESET "The analysis is not intended to run w/o ANALYSISCUTS <and> w/o TRUEBH." << std::endl;
        std::exit(EXIT_FAILURE);
      } else if (!_trueH && _reweighting) {
        std::cerr << YELLOW "Error: " RESET "Reweighting can only be run with TRUEBH turned on." << std::endl;
        std::exit(EXIT_FAILURE);
      }

      // Determine the luminosity
      const strings _R2_IDS = {"600459", "602744", "602745", "602746", "602747", "602748", "602749"};
      // whether run2 samples are considered or not
      bool _R2;
      const strings _HL_IDS = {"000459", "000044", "000045", "000046", "000047", "000048", "000049", "000091", "000093"};
      if (std::find(_R2_IDS.begin(), _R2_IDS.end(), _dataIdNr.substr(0, 6)) != _R2_IDS.end()) {
        _luminosity = _run2Luminosity;
        _R2 = true;
      }
      else if (std::find(_HL_IDS.begin(), _HL_IDS.end(), _dataIdNr.substr(0, 6)) != _HL_IDS.end()) {
        _luminosity = _HLLHCLuminosity;
        _R2 = false;
      }
      else {
        std::cerr << "Error:" RESET " Failed to determine the luminosity" << std::endl;
        std::exit(EXIT_FAILURE);
      }

      // If reweighting should be performed, check first if the current dataset is the SM (which schould always be the one that is reweighted)
      if (_reweighting && (_dataIdNr.substr(0, 6) != "600459" && _dataIdNr.substr(0, 6) != "000459")) {
        std::cerr << YELLOW "Warning: " RESET "You tried to reweight a non SM sample." << std::endl;
        std::cerr <<        "         "       "-> This will be ignored!" << std::endl;
        _reweighting = false;
      }

      // Open CSV output file
      std::stringstream _fileName;
      _fileName << "./plotting_outputs/plotting_output_" << _dataIdNr;
      if (_reweighting) _fileName << "_" << _reweightingNr;
      _fileName << ".csv";
      if (!_outputCSV.is_open()) _outputCSV.open(_fileName.str());
      if (!_outputCSV.is_open()) {
        std::cerr << YELLOW "Error: " RESET "The file '" << _fileName.str() << "' could not be opened." << std::endl;
        std::exit(EXIT_FAILURE);
      }

      // Open the reweighting input file, if applicable
      if (_reweighting) {
        // Extract all reweighting variables
        _reweightingVariableNames = splitString(_reweightingVariablesInput, "__");
        
        // Open and read the reweighting files
        // size_t j = 0;
        for (const std::string& _variableName : _reweightingVariableNames) {
          // _outputFileGeneral << "check given reweighting histogram names: ("<< ++j << ") " << _variableName << std::endl;

          std::ifstream _inputFile;
          std::stringstream _inputFileName;
          _inputFileName << "/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_inputs/" << _reweightingNr << "_" << _variableName << ".txt";
          _inputFile.open(_inputFileName.str());
          if (!_inputFile.is_open()) {
            std::cerr << YELLOW "Error: " RESET "The " << _reweightingNr << "_" << _variableName << ".txt reweighting input file could not be opened." << std::endl;
            std::exit(EXIT_FAILURE);
          }

          // Reading the reweighting file to the std::vector<double> _reweightingInputValues
          if ( _variableName == "3D_EFT" || 
               _variableName == "3D_EFT_14TeV" || 
               _variableName == "3D_EFT_14TeV_nJet" || 
               _variableName == "3D_EFT_14TeV_wcuts" || 
               _variableName == "4D_EFT_14TeV"
            ) {
            string key;
            double value;
            while (_inputFile >> key >> value ) {
              _reweightingInputPairs[key] = value;
            }
          } 
          else if (_variableName == "3D_EFT_14TeV_perHist") {
            string key;
            double value;
            double valueErr;
            double relativeErr;
            while (_inputFile >> key >> value >> valueErr >> relativeErr ) {
              _3DreweightingInput14TeV[key] = {value, valueErr, relativeErr};
              _reweightingInputPairs[key] = value;
            }
          } 
          else if (!_R2) {
            string key;  // is only used to match the format of the input file
            double value;
            doubles _inputValues;
            while (_inputFile >> key >> value ) {
              _inputValues.push_back(value);
            }
            _reweightingInputValues.push_back(_inputValues);
          }
          else {
            double i;
            doubles _inputValues;
            while (_inputFile >> i) {
              _inputValues.push_back(i);
            }
            _reweightingInputValues.push_back(_inputValues);
          }

          _inputFile.close();
        }
      }


      // Initialise and register projections
      if (_analysisCuts) {
        el_cut = ( Cuts::pT > 7*GeV && ( Cuts::absetaIn(0., 1.37) || Cuts::absetaIn(1.52, 2.47) ) );
        mu_cut = ( Cuts::pT > 7*GeV && Cuts::abseta < 2.7 );
        jet_cut = (Cuts::pT > 20*GeV && Cuts::abseta < 2.5) || 
                  (Cuts::pT > 30*GeV && Cuts::absetaIn(2.5, 4.5));
        tau_cut = (Cuts::pT > 20*GeV && ( Cuts::absetaIn(0., 1.37) || Cuts::absetaIn(1.52, 2.5) ));
      }
      
      // The basic final-state projection:
      // all final-state particles
      /// @todo include overall eta acceptance? (Cuts::abseta < 4.9)
      const FinalState fs;
      declare(fs, "final_state");

      // The final-state particles declared above are clustered using FastJet with
      // the anti-kT algorithm and a jet-radius parameter 0.4 (from JHEP07(2023)040)
      // muons and neutrinos are included or excluded based on the respective Analysis Options INVISIBLES and MUONS
      /// @todo ALL or DECAY?
      const double jet_radius = 0.4;  // standard is 0.4
      FastJets jetfs(fs, JetAlg::ANTIKT, jet_radius, _includeMuonsInJets ? JetMuons::DECAY : JetMuons::NONE, _includeInvisibles ? JetInvisibles::ALL : JetInvisibles::NONE);  
      declare(jetfs, "jets");

      // The taus are not part of the final state, but Rivet can find them automatically
      // The taus are not dressed with photons in this step.
      // Instead this is done later using the truth level information.
      /// @todo include overall eta acceptance? (Cuts::abseta < 4.9)
      TauFinder taus(TauDecay::HADRONIC);
      declare(taus, "Taus");

      // Find electrons and muons. Important when applying analysis cuts
      PromptFinalState bare_els(Cuts::abspid == PID::ELECTRON);
      PromptFinalState bare_mus(Cuts::abspid == PID::MUON);
      PromptFinalState photons(Cuts::abspid == PID::PHOTON);
      const double photon_radius = 0.1;
      LeptonFinder dressed_els(bare_els, photons, photon_radius);
      LeptonFinder dressed_mus(bare_mus, photons, photon_radius);
      declare(dressed_els, "dressed_electrons");
      declare(dressed_mus, "dressed_muons");

      /// @todo MET could be used later
      // Missing momentum
      declare(MissingMomentum(fs), "MET");

      // Book two cutflows, one for the Taus, one for the Bjets.
      const strings cfheaders = {"Taus", "Bjets"};
      // Define the columns for each cutflow.
      // !!  The Cutflow does not work since implementation of the analysis cuts  !!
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
      const strings cfnames_Taus = {"large weight removal", "tau cuts", "overlap removal 1", "overlap removal 2", "overlap removal 3", "overlap removal 4", 
                                    "overlap removal 5", "overlap removal 6", "finding bjets", "containing bbtautau", "containing prompt e or mu"};
      // const strings cfnames_Bjets_trueH = {"Taus and Jets", "Bjets", "bb$\\tau\\tau$", "Basic cuts (JHEP07(2023)040)", "110 GeV $\\leq m_\\text{bb} \\leq 140$ GeV"};  // "Higgs Boson from Bjet",
      const strings cfnames_Bjets = {"large weight removal", "found two Higgs bosons"};
      book(_cutflows, cfheaders, {cfnames_Taus, cfnames_Bjets});  // _trueH ? cfnames_Bjets_trueH : cfnames_Bjets

      // Book histograms
      if (_trueH) {
        book(_h["m_tautau"],         "m_tautau",  {122.5, 123.5, 124.5, 125.5, 126.5, 127.5});
        book(_h["m_bb"],                 "m_bb",  {122.5, 123.5, 124.5, 125.5, 126.5, 127.5});
      } else {
        book(_h["m_tautau"],         "m_tautau",  39,  0., 250.);
        book(_h["m_bb"],                 "m_bb",  39,  0., 250.);
      }

      const doubles bins3D_mHH = {250., 270., 290., 310., 330., 350., 370., 390., 410., 430., 450., 490., 530., 570., 610., 650., 700., 750., 800., 850., 900., 1000., 1200., 1400., 8000.};

      if ((! _reweightingVariablesInput.empty() && _R2 && _reweightingVariablesInput.substr(0, 6) != "3D_EFT") || _validation14TeV) {
        // (This was the latest from my previous 1D-3D studies)
        book(_h["m_HH"],                 "m_HH",  {0., 240., 260., 290., 330., 360.0, 380.0, 400.0, 420., 440., 460., 480., 500., 530., 560., 600., 650., 710., 770., 850., 920., 970., 1060., 1150., 1250., 1350., 1450., 1575., 1700.});
        book(_h["pT_HH"],               "pT_HH",  {0.0, 3., 6., 9., 12., 15., 18., 21., 24., 27., 30.0, 35., 40.0, 50.0, 60.0, 70.0, 87.0, 110.0, 140.0, 170.0, 230.0, 300.0, 400.0, 500.0, 650.0});  // , 600.0,.. , 700.0, 800.0, 900.0, 1000.});

        // print a warning about this behavior
        std::cerr << YELLOW "Warning:" RESET " old Binning is used" << std::endl;
      } else {
        book(_h["m_HH"],                 "m_HH",  doubles(bins3D_mHH.begin(),bins3D_mHH.end()-1));
        book(_h["pT_HH"],               "pT_HH",  {0., 20., 40., 70., 100., 140., 200., 290., 2500.});
      }
      const doubles bins3D_pT = {0., 20., 40., 70., 100., 140., 200., 290., 420., 4000.};  // added the new binedge at 420.,
      const doubles bins3D_cos = {0., 0.25, 0.5, 0.75, 1.0};
      const doubles bins4D_HT = {0., 2200., 10000.};
      book(_h["m_HH_3Dbinning"],                     "m_HH_3Dbinning",  bins3D_mHH);
      book(_h["pT_HH_3Dbinning"],                   "pT_HH_3Dbinning",  bins3D_pT );
      book(_h["pT_HH_3"],                                   "pT_HH_3",  doubles(bins3D_pT.begin(),bins3D_pT.end()-1) );
      book(_h["cos_theta_star_3Dbinning"], "cos_theta_star_3Dbinning",  bins3D_cos);
      book(_h["HT_Jets_4Dbinning"],               "HT_Jets_4Dbinning",  bins4D_HT );
      book(_r["_3D__m_HH__pT_HH__cos_theta_star"],  "_3D__m_HH__pT_HH__cos_theta_star", bins3D_mHH
                                                                                      , bins3D_pT
                                                                                      , bins3D_cos);
      book(_h["cos_theta_star"],   "cos_theta_star",  {0., 0.25, 0.5, 0.75, 1.0});

      const doubles bins3D_nJet = {-0.5, 3.5, 4.5, 5.5, 6.5, 7.5, 30.5};  // meged (0 & 1 &) 2 & 3 jets into one bin
      const doubles bins3D_pT_nJet = {0., 20., 40., 70., 100., 140., 200., 290., 4000.};  // removed bin edge at 420.
      book(_h["n_Jet_3Dbinning"],         "n_Jet_3Dbinning",  bins3D_nJet);
      book(_h["n_Jet_3"],                         "n_Jet_3",  doubles(bins3D_nJet.begin()+1,bins3D_nJet.end()-1) );
      book(_h["pT_HH_3DnJetbinning"], "pT_HH_3DnJetbinning",  bins3D_pT_nJet );
      book(_h["pT_HH_3nJet"],                 "pT_HH_3nJet",  doubles(bins3D_pT_nJet.begin(),bins3D_pT_nJet.end()-1) );
      book(_r["_3D__m_HH__pT_HH__n_Jet"],  "_3D__m_HH__pT_HH__n_Jet", bins3D_mHH
                                                                    , bins3D_pT_nJet
                                                                    , bins3D_nJet);

      book(_r["_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__bin1"],  "_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__bin1", bins3D_mHH
                                                                                                                    , bins3D_pT
                                                                                                                    , bins3D_cos);
      book(_r["_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__bin2"],  "_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__bin2", bins3D_mHH
                                                                                                                    , {0., 4000.}
                                                                                                                    , {0., 1.0});
      book(_h["m_HH_highHTCut"],                       "m_HH_highHTCut",  doubles(bins3D_mHH.begin(), bins3D_mHH.end()-1) );
      book(_h["pT_HH_highHTCut"],                     "pT_HH_highHTCut",  doubles(bins3D_pT.begin(),  bins3D_pT.end() -1) );
      book(_h["cos_theta_star_highHTCut"],   "cos_theta_star_highHTCut",  bins3D_cos );


      if (_R2 || _validation14TeV) {
        std::cout <<     "m_HH_normal bins: " << makeBinsExp(100., 1400., 25, 0.1) << " exponent: 0.1" << std::endl;
        book(_h["m_HH_normal"],   "m_HH_normal", makeBinsExp(100., 1400., 25, 0.1));

        std::cout <<     "pT_HH_normal bins: "<< makeBinsExp(1.,  800., 15, 0.3) << " exponent: 0.3" << std::endl;
        book(_h["pT_HH_normal"], "pT_HH_normal", makeBinsExp(1.,  800., 15, 0.3));
        
        std::cout <<       "pT_H_lead bins: " << makeBinsExp(1.,  800., 13, 0.3) << " exponent: 0.3" << std::endl;
        book(_h["pT_H_lead"],       "pT_H_lead", makeBinsExp(1.,  800., 13, 0.3));

        std::cout <<    "pT_H_sublead bins: " << makeBinsExp(1.,  800., 13, 0.3) << " exponent: 0.3" << std::endl;
        book(_h["pT_H_sublead"], "pT_H_sublead", makeBinsExp(1.,  800., 13, 0.3));
        
        book(_h["dR_bb"],                "dR_bb",  18,   0., 4.5);
        book(_h["dR_tautau"],        "dR_tautau",  18,   0., 4.5);
        
        // std::cout <<         "HT_Jets bins: " << makeBinsExp(1., 2500., 12, 0.5) << " exponent: 0.5" << std::endl;
        book(_h["HT_Jets"],          "HT_Jets",  {0., 30., 90., 180., 310., 470., 670., 900., 1170., 1470., 1810., 2200., 2580., 3020., 3490., 4000. });
        
        std::cout <<             "MET bins: " << makeBinsExp(1.,  500., 10, 0.5) << " exponent: 0.5" << std::endl;
        book(_h["MET"],                  "MET",  makeBinsExp(1.,  500., 10, 0.5));
        
        std::cout <<     "pT_Jet_lead bins: " << makeBinsExp(20.,  800., 13, 0.2) << " exponent: 0.2" << std::endl;
        book(_h["pT_Jet_lead"],   "pT_Jet_lead", makeBinsExp(20.,  800., 13, 0.2));
        
        std::cout <<      "pT_Jet_sublead bins: " << makeBinsExp(20.,  800., 13, 0.2) << " exponent: 0.2" << std::endl;
        book(_h["pT_Jet_sublead"], "pT_Jet_sublead", makeBinsExp(20.,  800., 13, 0.2));
        
        book(_h["dR_b1tau1"],        "dR_b1tau1",  25,   0., 5.);
        book(_h["eta_Hbb"],           "eta_Hbb",  30,  -5, 5);
        book(_h["eta_Htautau"],   "eta_Htautau",  30,  -5, 5);
        book(_h["n_Jet_normal"], "n_Jet_normal",  12,  0.5, 12.5);
      } else {
        std::cout <<     "m_HH_normal bins: " << makeBinsExp(100., 1400., 25, 0.1) << " exponent: 0.1" << std::endl;
        book(_h["m_HH_normal"],   "m_HH_normal", makeBinsExp(100., 1400., 25, 0.1));

        std::cout <<     "pT_HH_normal bins: "<< makeBinsExp(1.,  800., 15, 0.3) << " exponent: 0.3" << std::endl;
        book(_h["pT_HH_normal"], "pT_HH_normal", makeBinsExp(1.,  800., 15, 0.3));
        
        std::cout <<       "pT_H_lead bins: " << makeBinsExp(1.,  1500., 15, 0.2) << " exponent: 0.2" << std::endl;
        book(_h["pT_H_lead"],       "pT_H_lead", makeBinsExp(1.,  1500., 15, 0.2));

        std::cout <<    "pT_H_sublead bins: " << makeBinsExp(1.,  1500., 15, 0.2) << " exponent: 0.2" << std::endl;
        book(_h["pT_H_sublead"], "pT_H_sublead", makeBinsExp(1.,  1500., 15, 0.2));
        
        book(_h["dR_bb"],                "dR_bb",  20,   0., 4.5);
        book(_h["dR_tautau"],        "dR_tautau",  20,   0., 4.5);
        
        std::cout <<         "HT_Jets bins: " << makeBinsExp(1., 4000., 15, 0.5) << " exponent: 0.5" << std::endl;
        book(_h["HT_Jets"],          "HT_Jets",  makeBinsExp(1., 4000., 15, 0.5));
        
        std::cout <<             "MET bins: " << makeBinsExp(1.,  800., 10, 0.5) << " exponent: 0.5" << std::endl;
        book(_h["MET"],                  "MET",  makeBinsExp(1.,  800., 10, 0.5));
        
        std::cout <<     "pT_Jet_lead bins: " << makeBinsExp(20.,  1500., 15, 0.2) << " exponent: 0.2" << std::endl;
        book(_h["pT_Jet_lead"],   "pT_Jet_lead", makeBinsExp(20.,  1500., 15, 0.2));
        
        std::cout <<      "pT_Jet_sublead bins: " << makeBinsExp(20.,  1500., 15, 0.2) << " exponent: 0.2" << std::endl;
        book(_h["pT_Jet_sublead"], "pT_Jet_sublead", makeBinsExp(20.,  1500., 15, 0.2));
        
        book(_h["dR_b1tau1"],        "dR_b1tau1",  30,   0., 6.);
        book(_h["eta_Hbb"],           "eta_Hbb",  40,  -6.5, 6.5);
        book(_h["eta_Htautau"],   "eta_Htautau",  40,  -6.5, 6.5);
        book(_h["n_Jet_normal"], "n_Jet_normal",  15,  0.5, 15.5);
      }

      book(_h["eta_HH"],             "eta_HH",  40,  -6.5, 6.5);
      book(_h["n_Jet"],               "n_Jet",   9,  1.5, 10.5);
      book(_h["dR_HH"],                "dR_HH",  30,   0., 6.);
      book(_h["dR_b2tau2"],        "dR_b2tau2",  30,   0., 6.);
      book(_w["weights1D"],         "weights1D", {-40000.,-4.,-2.,-1.,0.,1.,2.,3.,4.,6.,10.,40.,100.,500.,2000.,10000.,40000.});
      book(_w["weights_280_30_0p125"], "weights_280_30_0p125", {-40000.,-4.,-2.,-1.,0.,1.,2.,3.,4.,6.,10.,40.,100.,500.,2000.,10000.,40000.});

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

      // Book counters and other things
      book(_eventCount, "_eventCount");

    }
    
    
    /// Perform the per-event analysis
    void analyze(const Event& event) {
      
      _wasAnalyzed = true;
      _tmpEventCount ++;
      _cutflows->groupfillinit();
      
      if (event.weights()[0] > 100.) {
        vetoEvent;
      }
      _cutflows->fillnext("Taus");  // "large weight removal"
      _cutflows->fillnext("Bjets");  // "large weight removal"

      
      // Retreive MET
      const double MET = apply<MissingMomentum>(event, "MET").missingEt();
      
      // Retrieve clustered jets, sorted by pT
      Jets jets = apply<FastJets>(event, "jets").jetsByPt(jet_cut);
      

      // Retrieve taus, sorted by pT
      Particles taus = apply<TauFinder>(event, "Taus").particlesByPt();
      
      // Filter for the correct taus that are descending from a Higgs Boson
      if ( !_analysisCuts && _trueH ) {
        iselect(taus, hasHiggsParent);
      }
      
      // Calculate the momentum and dress visible or invisible taus based on the Analysis Option INVISIBLES
      for (Particle& tau : taus) {
        FourMomentum correct_tau_momentum;
        // Throw a warning if the Tau has no descending partilces. I've never seen this happen, but the code is more robust like this.
        if(tau.children().empty()) {
          correct_tau_momentum += tau.momentum();
          std::cerr << YELLOW "Warning: " RESET "No child descending from the tau lepton. Its momentum was added directly. event nr.:" << _tmpEventCount << std::endl;
        } 
        else {
          // Sum up the momentum of all descendants
          correct_tau_momentum += totalDescendantsMomentum(tau, _includeInvisibles);
        }
        // Add the momentum of all radiated photons
        correct_tau_momentum += totalRadiatedPhotonMomentum(tau);
        tau.setMomentum(correct_tau_momentum);
      }
      iselect(taus, tau_cut);
      _cutflows->fillnext("Taus", taus.size() > 1);  // "tau cuts"


      // Retrive electrons
      Particles electrons = apply<LeptonFinder>(event, "dressed_electrons").particlesByPt(el_cut);
      // Retrive muons
      Particles muons = apply<LeptonFinder>(event, "dressed_muons").particlesByPt(mu_cut);

      /// @note: Brian: wäre nicht nötig gewesen, nur für overlap removal. aber schadet nicht, und irgend eine art overlap removal ist auf jeden fall sinnvoll.
      // Apply analysis cuts. (Bullit points 1. - 9. from legacy analysis)
      if (_analysisCuts) {
        // idiscardIfAnyDeltaRLess ist für Jets gedacht, ich nehme also an dass es DeltaR_y verwendet, wie für üblich für massive Jets
        // 2. (1)
        idiscardIfAnyDeltaRLess(taus, electrons, 0.2);
        idiscardIfAnyDeltaRLess(taus, muons, 0.2);
        _cutflows->fillnext("Taus", taus.size() > 1);  // "overlap removal 1"
        
        // 4. (2)
        idiscardIfAnyDeltaRLess(jets, electrons, 0.2);
        _cutflows->fillnext("Taus", taus.size() > 1);  // "overlap removal 2"
        
        // 5. (3)
        idiscardIfAnyDeltaRLess(electrons, jets, 0.4);
        _cutflows->fillnext("Taus", taus.size() > 1);  // "overlap removal 3"
        
        // 6. (4)
        idiscard(jets, [](const Jet& _jet){ return _jet.particles().size() < 3; });
        _cutflows->fillnext("Taus", taus.size() > 1);  // "overlap removal 4"
        
        // 7. (5)
        idiscardIfAnyDeltaRLess(muons, jets, 0.4);
        _cutflows->fillnext("Taus", taus.size() > 1);  // "overlap removal 5"
        
        // 8. (6)
        idiscardIfAnyDeltaRLess(jets, taus, 0.2);
        _cutflows->fillnext("Taus", taus.size() > 1);  // "overlap removal 6"
      }

      
      // Find bjets:
      // Select jets ghost-associated to B-hadrons with a certain fiducial selection
      Jets bjets = select(jets, hasBTag());
      _cutflows->fillnext("Taus", taus.size() > 1 && bjets.size() > 1); // "finding bjets"

      // Make sure enough particles are present
      if (_analysisCuts) {
        if ( ! ((taus.size() == 2) && (bjets.size() == 2)) ) {
          std::cout << YELLOW "WARNING:" RESET " Event vetoed: too little taus or b-jets. Event: " << _tmpEventCount << ", Sample: " << _dataIdNr << std::endl;
          vetoEvent;
        }
      }
      _cutflows->fillnext("Taus", (taus.size() == 2) && (bjets.size() == 2));  // "containing bbtautau"
      if (_analysisCuts) {
        if ( ! ((electrons.size() == 0) && (muons.size() == 0)) ) {
          std::cerr << YELLOW "Error:" RESET " Event vetoed: too many electrons or muons in event: " << _tmpEventCount << ", Sample: " << _dataIdNr << std::endl;
          vetoEvent;
        }
      }
      _cutflows->fillnext("Taus", (taus.size() == 2) && (bjets.size() == 2));  // "containing prompt e or mu"
      
      // Retreive the true Higgs from the bjets based on the Analysis Option TRUEBH
      Particle higgs_from_bjets;
      if (_trueH) {
        size_t _count = 0;
        for (const Jet& bjet : bjets) {
          ++ _count;
          higgs_from_bjets = retreiveHiggsFromBjet(bjet);
          if (isHiggs(higgs_from_bjets)) {
            break;
          }
        }

        // Validate the Higgs boson
        if (!isHiggs(higgs_from_bjets)) {
          const Particles fs = apply<FinalState>(event, "final_state").particlesByPt();
          higgs_from_bjets = retrieveHiggsBBFromFS(fs);

          // If still not found, veto the event
          if (!isHiggs(higgs_from_bjets)) {
            std::cerr << YELLOW "Warning: " RESET "HiggsBB was not found, event " << _tmpEventCount << " is vetoed! (Sample nr.: " << _dataIdNr << ")" << std::endl;
            vetoEvent;
          }
        }

        // Check if the Higgs is the correct one
        if (higgs_from_bjets.children()[0].abspid() != PID::BQUARK) {
          std::cerr << YELLOW "Warning: " RESET "bH is actually the mother of taus, event " << _tmpEventCount << " is vetoed! (Sample nr.: " << _dataIdNr << ")" << std::endl;
          vetoEvent;
        }
        
      }

      // Retreive the true Higgs from the taus, based on the Analysis Option TRUEBH
      Particle higgs_from_taus;
      if (_trueH) {
        for (const Particle& tau : taus) {
          higgs_from_taus = findHiggsTauTauInAncestors(tau);
        }

        // Validate the Higgs boson
        if (!isHiggs(higgs_from_taus)) {
          const Particles fs = apply<FinalState>(event, "final_state").particlesByPt();
          higgs_from_taus = retrieveHiggsTauTauFromFS(fs);

          // If still not found, veto the event
          if (!isHiggs(higgs_from_taus)) {
            std::cerr << YELLOW "Warning: " RESET "HiggsTauTau was not found, event " << _tmpEventCount << " is vetoed! (Sample nr.: " << _dataIdNr << ")" << std::endl;
            vetoEvent;
          }
        }

        // Check if the Higgs is the correct one
        if (higgs_from_taus.children()[0].abspid() != PID::TAU) {
          std::cerr << YELLOW "Warning: " RESET "HTauTau is actually the mother of bb, event " << _tmpEventCount << " is vetoed! (Sample nr.: " << _dataIdNr << ")" << std::endl;
          vetoEvent;
        }
        
      }

      
      // Single tau momenta, sorted by pT
      const FourMomenta tau_momenta = _trueH ? sortByPt(FourMomenta({higgs_from_taus.children()[0].mom(), higgs_from_taus.children()[1].mom()})) 
                                             : sortByPt(FourMomenta({taus[0].mom(), taus[1].mom()})) ;
      const FourMomentum mom_tautau = tau_momenta[0] + tau_momenta[1];
      const double m_tautau = mom_tautau.mass();
      
      // Single b momenta, sorted by pT
      const FourMomenta b_momenta = _trueH ? sortByPt(FourMomenta({higgs_from_bjets.children()[0].mom(), higgs_from_bjets.children()[1].mom()})) 
                                           : sortByPt(FourMomenta({bjets[0].mom(), bjets[1].mom()})) ;;
      const FourMomentum mom_bb = b_momenta[0] + b_momenta[1];
      const double m_bb = mom_bb.mass();
      
      /// @note Obsolete:
      // // The Default value of 0. needed for set_best_mass() function
      // if (!_trueH) {
      //   /// @note Two options for calculating the bjet mass, toggle comment for switching between them
        
      //   b_momenta = {bjets[0].mom(), bjets[1].mom()};
      //   b_momenta = sortByPt(b_momenta);
        
      //   // // 1st option: Take the first two bjets (sorted by pt):
      //   // mom_bb = b_momenta[0] + b_momenta[1];
      //   // m_bb = mom_bb.mass();
        
      //   // 2nd option: Take the pair of bjets closets to the higgs mass:
      //   set_best_mass(bjets,mom_bb,m_bb);
      // } 
      // else {
      //   // Retreive b_momenta from the Higgs boson children
      //   b_momenta = {higgs_from_bjets.children()[0].mom(), higgs_from_bjets.children()[1].mom()};
      //   b_momenta = sortByPt(b_momenta);
        
      //   // Retreive mom_bb and m_bb from the Higgs boson momentum
      //   mom_bb = higgs_from_bjets.momentum();
      //   m_bb = mom_bb.mass();
      // }

      // Fourmomentum of the Di-Higgs system
      const FourMomentum mom_HH = mom_bb + mom_tautau;
      const double m_HH = mom_HH.mass();
      const double pT_HH = mom_HH.pt();
      const FourMomenta mom_both_higgses_by_pT = sortByPt(FourMomenta({mom_bb,mom_tautau}));
      const double dR_HH = deltaR(mom_both_higgses_by_pT[0], mom_both_higgses_by_pT[1]);
      const double dR_bb = deltaR(b_momenta[0], b_momenta[1]);
      const double dR_tautau = deltaR(tau_momenta[0], tau_momenta[1]);
      const double dR_b1tau1 = deltaR(b_momenta[0],tau_momenta[0]);
      const double dR_b2tau2 = deltaR(b_momenta[1],tau_momenta[1]);
      // The following version is anoying because of VS-Code IntelliSense, but it works and would be the cleaner Rivet-way of doing:
      // const double HT_Jets = sum(select(jets, Cuts::pT > 20*GeV), Kin::pT, 0.0);
      double HT_Jets = 0.;
      for (const Jet& _jet: jets) {
        HT_Jets += _jet.pT();
      }
      const double eta_HH = mom_HH.eta();
      const double eta_Hbb = mom_bb.eta();
      const double eta_Htautau = mom_tautau.eta();
      const double n_Jet = jets.size();


      // LorentzTransform boost_to_HH_frame = LorentzTransform::mkFrameTransformFromBeta(mom_HH.betaVec());
      LorentzTransform boost_to_HH_COM = LorentzTransform::mkFrameTransform(mom_HH);
      // FourMomentum beam_direction = beams().first.mom();
      // FourMomentum beam_antidirection = beams().second.mom();
      FourMomentum mom_bb_HH_COM = boost_to_HH_COM.transform(mom_bb);
      // FourMomentum mom_tautau_HH_COM = boost_to_HH_COM.transform(mom_tautau);
      FourVector z_dir(0,0,0,1);
      // FourVector z_light(1,0,0,1);
      // FourVector z_antidir(0,0,0,-1);
      // FourMomentum beam_direction_HH_COM = boost_to_HH_COM.transform(beam_direction);
      // FourMomentum beam_antidirection_HH_COM = boost_to_HH_COM.transform(beam_antidirection);
      FourVector z_dir_HH_COM = boost_to_HH_COM.transform(z_dir);
      // FourVector z_light_HH_COM = boost_to_HH_COM.transform(z_light);
      // FourVector z_antidir_HH_COM = boost_to_HH_COM.transform(z_antidir);
      const double theta_star = angle(z_dir_HH_COM, mom_bb_HH_COM);
      const double cos_theta_star = std::abs(cos(theta_star));

      
      // Reweighting
      double _reweightingConst = 1.;
      if (_reweighting) {
        auto _name = _reweightingVariableNames.begin();
        if (*_name == "3D_EFT") {
          _reweightingConst = getReweightingConst(m_HH, pT_HH, cos_theta_star, _reweightingInputPairs);
          if (_reweightingConst == 9999.) {              
            std::cerr << YELLOW "Error: " RESET "some correct bin could not be found in event " << _tmpEventCount << ". m_HH = " << m_HH << " Sample: " << _dataIdNr;
            _reweightingConst = 1.;
            std::cerr << YELLOW " The Event is vetoed!" RESET << std::endl;
            vetoEvent;
          }
          ++_name;
        }
        else if (*_name == "3D_EFT_14TeV"  || *_name == "3D_EFT_14TeV_wcuts") {
          _reweightingConst = getReweightingConst3D(m_HH, pT_HH, cos_theta_star, _reweightingInputPairs);  // _3DreweightingInput14TeV
          if (_reweightingConst == 9999.) {              
            std::cerr << YELLOW "Error: " RESET "some correct bin could not be found in event " << _tmpEventCount << ". m_HH = " << m_HH << " Sample: " << _dataIdNr;
            _reweightingConst = 1.;
            std::cerr << YELLOW " The Event is vetoed!" RESET << std::endl;
            vetoEvent;
          }
          ++_name;
        }
        else if (*_name == "3D_EFT_14TeV_nJet") {
          _reweightingConst = getReweightingConst3D_nJet(m_HH, pT_HH, n_Jet, _reweightingInputPairs);  // _3DreweightingInput14TeV
          if (_reweightingConst == 9999.) {              
            std::cerr << YELLOW "Error: " RESET "some correct bin could not be found in event " << _tmpEventCount << ". m_HH = " << m_HH << " Sample: " << _dataIdNr;
            _reweightingConst = 1.;
            std::cerr << YELLOW " The Event is vetoed!" RESET << std::endl;
            vetoEvent;
          }
          ++_name;
        }
        else if (*_name == "4D_EFT_14TeV") {
          _reweightingConst = getReweightingConst4D(m_HH, pT_HH, n_Jet, HT_Jets, _reweightingInputPairs);  // _3DreweightingInput14TeV
          if (_reweightingConst == 9999.) {              
            std::cerr << YELLOW "Error: " RESET "some correct bin could not be found in event " << _tmpEventCount << ". m_HH = " << m_HH << " Sample: " << _dataIdNr;
            _reweightingConst = 1.;
            std::cerr << YELLOW " The Event is vetoed!" RESET << std::endl;
            vetoEvent;
          }
          ++_name;
        }
        auto _values = _reweightingInputValues.begin();
        for ( ; _name != _reweightingVariableNames.end(); ++_name, ++_values) {
          if (_h.count(*_name) != 1) {
            std::cerr << YELLOW "ERROR:" RESET " name of a reweighting variable did not fit any histogram! Check the spelling.";
            std::exit(EXIT_FAILURE);
          }
          if      (*_name ==          "m_HH" ) _reweightingConst *= getReweightingConst(*_name,  m_HH, *_values);
          else if (*_name ==          "pT_HH") _reweightingConst *= getReweightingConst(*_name, pT_HH, *_values);
          else if (*_name ==          "n_Jet") _reweightingConst *= getReweightingConst(*_name, n_Jet, *_values);
          else if (*_name == "cos_theta_star") _reweightingConst *= getReweightingConst(*_name, cos_theta_star, *_values);
          else if (*_name == "m_HH_3Dbinning") _reweightingConst *= getReweightingConst1D14TeV(*_name,  m_HH, *_values);
        }
      }
      
      
      // Fill the histograms with the two single Higgs boson masses and the mass of the dihiggs system; in GeV
      _h["m_bb"]->fill(m_bb/GeV, _reweightingConst);
      _kinematic_variables["m_bb"].push_back(m_bb);
      _h["m_tautau"]->fill(m_tautau/GeV, _reweightingConst);
      _kinematic_variables["m_tautau"].push_back(m_tautau);
      _h["m_HH_normal"]->fill(m_HH/GeV, _reweightingConst);
      _h["m_HH"]->fill(m_HH/GeV, _reweightingConst);
      _kinematic_variables["m_HH"].push_back(m_HH);
      // pT_HH
      // pT_H_lead
      // pT_H_sublead
      // n_Jet > 20GeV (gegen soft divergenz)
      _h["pT_HH_normal"]->fill(pT_HH/GeV, _reweightingConst);
      _h["pT_HH"]->fill(pT_HH/GeV, _reweightingConst);
      _kinematic_variables["pT_HH"].push_back(pT_HH);
      _h["cos_theta_star"]->fill(cos_theta_star, _reweightingConst);
      _kinematic_variables["cos_theta_star"].push_back(cos_theta_star);
      _h["pT_H_lead"]->fill(mom_both_higgses_by_pT[0].pt()/GeV, _reweightingConst);
      _kinematic_variables["pT_H_lead"].push_back(mom_both_higgses_by_pT[0].pt()/GeV);
      _h["pT_H_sublead"]->fill(mom_both_higgses_by_pT[1].pt()/GeV, _reweightingConst);
      _kinematic_variables["pT_H_sublead"].push_back(mom_both_higgses_by_pT[1].pt()/GeV);
      _h["n_Jet_normal"]->fill(n_Jet, _reweightingConst);
      _h["n_Jet"]->fill(n_Jet, _reweightingConst);
      _kinematic_variables["n_Jet"].push_back(n_Jet);
      _h["eta_Hbb"]->fill(eta_Hbb, _reweightingConst);
      _kinematic_variables["eta_Hbb"].push_back(eta_Hbb);
      _h["eta_Htautau"]->fill(eta_Htautau, _reweightingConst);
      _kinematic_variables["eta_Htautau"].push_back(eta_Htautau);
      _h["dR_HH"]->fill(dR_HH, _reweightingConst);
      _kinematic_variables["dR_HH"].push_back(dR_HH);
      _h["dR_bb"]->fill(dR_bb, _reweightingConst);
      _kinematic_variables["dR_bb"].push_back(dR_bb);
      _h["dR_tautau"]->fill(dR_tautau, _reweightingConst);
      _kinematic_variables["dR_tautau"].push_back(dR_tautau);
      _h["dR_b1tau1"]->fill(dR_b1tau1, _reweightingConst);
      _kinematic_variables["dR_b1tau1"].push_back(dR_b1tau1);
      _h["dR_b2tau2"]->fill(dR_b2tau2, _reweightingConst);
      _kinematic_variables["dR_b2tau2"].push_back(dR_b2tau2);
      _h["HT_Jets"]->fill(HT_Jets/GeV, _reweightingConst);
      _kinematic_variables["HT_Jets"].push_back(HT_Jets);
      _h["MET"]->fill(MET/GeV, _reweightingConst);
      _kinematic_variables["MET"].push_back(MET);
      _h["eta_HH"]->fill(eta_HH, _reweightingConst);
      _kinematic_variables["eta_HH"].push_back(eta_HH);
      if (!jets.empty()) {
        _h["pT_Jet_lead"]->fill(jets[0].pT()/GeV, _reweightingConst);
      } 
      if (jets.size() > 1) {
        _h["pT_Jet_sublead"]->fill(jets[1].pT()/GeV, _reweightingConst);
      }
      _h["m_HH_3Dbinning"]->fill(m_HH, _reweightingConst);
      _h["pT_HH_3Dbinning"]->fill(pT_HH, _reweightingConst);
      _h["pT_HH_3nJet"]->fill(pT_HH, _reweightingConst);
      _h["pT_HH_3"]->fill(pT_HH, _reweightingConst);
      _h["cos_theta_star_3Dbinning"]->fill(cos_theta_star, _reweightingConst);
      _h["HT_Jets_4Dbinning"]->fill(HT_Jets, _reweightingConst);
      _h["n_Jet_3Dbinning"]->fill(n_Jet, _reweightingConst);
      _h["n_Jet_3"]->fill(n_Jet, _reweightingConst);
      _h["pT_HH_3DnJetbinning"]->fill(pT_HH, _reweightingConst);
      
      // 3D reweighting histogram
      _r["_3D__m_HH__pT_HH__cos_theta_star"]->fill({m_HH, pT_HH, cos_theta_star}, _reweightingConst);
      _r["_3D__m_HH__pT_HH__n_Jet"]->fill({m_HH, pT_HH, n_Jet}, _reweightingConst);

      // 4D reweighting histogram
      if (HT_Jets < 2200.) {
        _r["_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__bin1"]->fill({m_HH, pT_HH, cos_theta_star}, _reweightingConst);
      } else {
        _r["_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__bin2"]->fill({m_HH, pT_HH, cos_theta_star}, _reweightingConst);
        _h["m_HH_highHTCut"]->fill(m_HH, _reweightingConst);
        _h["pT_HH_highHTCut"]->fill(pT_HH, _reweightingConst);
        _h["cos_theta_star_highHTCut"]->fill(cos_theta_star, _reweightingConst);
      }
      
      // Fill weights histogram
      const Weight _weight = event.weights()[0];  // * _reweightingConst
      _w["weights1D"]->fill(_weight, 1 / _weight);
      // mHH = {250., 270., 290., 310., 330., 350., 370., 390., 410., 430., 450., 490., 530., 570., 610., 650., 700., 750., 800., 850., 900., 1000., 1200., 1400., 8000.};
      // pT = {0., 20., 40., 70., 100., 140., 200., 290., 420., 4000.};  // added the new binedge at 420.,
      // cos = {0., 0.25, 0.5, 0.75, 1.0};
      if (m_HH >= 270. && m_HH < 290. && pT_HH >= 20. && pT_HH < 40. && cos_theta_star >= 0. && cos_theta_star < 0.25) {
        _w["weights_280_30_0p125"]->fill(_weight, 1 / _weight);
      }
      // _w3["_w3D__m_HH__pT_HH__cos_theta_star"]->fill({m_HH, pT_HH, cos_theta_star}, 1/_weight);

      // Fill correlation histograms
      _c["corr_mHH_NJet"]->fill({m_HH, n_Jet}, _reweightingConst);
      _c["corr_mHH_pTHH"]->fill({m_HH, pT_HH}, _reweightingConst);
      _c["corr_pTHH_NJet"]->fill({pT_HH, n_Jet}, _reweightingConst);
      // // Direct calculation of the Pearson correlation coefficient 
      // _list_m_HH.push_back(m_HH);
      // _list_n_Jet.push_back(n_Jet);
      // _list_pT_HH.push_back(pT_HH);


      // 
      // if (!(m_bb<=140*GeV && m_bb>=110*GeV)) {
      //   std::cout << YELLOW "Warning: " RESET "m_bb is outside the expected range" YELLOW "!!!" RESET " It has a value of " << m_bb << std::endl;
      // }
      // _cutflows->fillnext("Taus",(m_tautau<=140*GeV && m_tautau>=110*GeV));  // "110 GeV <= m_tautau <= 140 GeV"
      // _cutflows->fillnext("Bjets",(m_bb<=140*GeV && m_bb>=110*GeV));  // "110 GeV <= m_bb <= 140 GeV"

      // Fill the eventCount for later normalizing the weight histograms
      _eventCount->fill();

      _cutflows->fillnext("Bjets", mom_both_higgses_by_pT.size() == 2);  // "large weight removal"

    }


    /// Normalise histograms etc., after the run
    void finalize() {
      if ( _validation14TeV ) _nominalWeight = false;
      
      // scale(_h, crossSection()/sumOfWeights());
      if ( _validation14TeV ) normalize(_h, 1.);
      else scale(_h, _luminosity*crossSection()/sumOfWeights());
      scale(_r, _luminosity*crossSection()/sumOfWeights());
      normalize(_c, 1);
      normalize(_w, dbl(*_eventCount)/sumOfWeights()*(_eventCount->numEntries()));
      // normalize(_w3, dbl(*_eventCount)/sumOfWeights()*(_eventCount->numEntries()));
      std::cout << YELLOW "Event count: " RESET << dbl(*_eventCount)/sumOfWeights()*(_eventCount->numEntries()) << std::endl;

      if (_nominalWeight) {  // true
        doubles _xedges = _r["_3D__m_HH__pT_HH__cos_theta_star"]->xEdges();
        doubles _yedges = _r["_3D__m_HH__pT_HH__cos_theta_star"]->yEdges();
        doubles _zedges = _r["_3D__m_HH__pT_HH__cos_theta_star"]->zEdges();
        book(_pr3["_number_of_entries"], "_number_of_entries", _xedges, _yedges, _zedges);

        for ( auto bin : _r["_3D__m_HH__pT_HH__cos_theta_star"]->bins()) {
          const double _entries = bin.numEntries();
          if (_entries < 10.) {
            std::cout << "In sample " << _dataIdNr << ": the bin at m_HH, pT_hh, cos = " << bin.xMid() << ", " << bin.yMid() << ", " << bin.zMid() << " has only " << _entries << " entries." << std::endl;
          }
          _pr3["_number_of_entries"]->fill({ bin.xMid(), bin.yMid(), bin.zMid(), _entries});
          // bin.errW
        }
        
        book(_pr2_n["number_of_entries_0p0_0p25"], "number_of_entries_0p0_0p25", _xedges, _yedges);
        book(_pr2_n["number_of_entries_0p25_0p5"], "number_of_entries_0p25_0p5", _xedges, _yedges);
        book(_pr2_n["number_of_entries_0p5_0p75"], "number_of_entries_0p5_0p75", _xedges, _yedges);
        book(_pr2_n["number_of_entries_0p75_1p0"], "number_of_entries_0p75_1p0", _xedges, _yedges);
        
        auto _slices_pr2_n = _pr3["_number_of_entries"]->mkProfiles<2>();  // along the 3rd axis (#2)
        auto _it_sl_pr2_n = _slices_pr2_n.begin();
        for ( auto& [_name, _profile] : _pr2_n) {
          *_profile = *_it_sl_pr2_n;
          ++_it_sl_pr2_n;
        }

        
        // -------------------------------------------------
        // number of events for n_Jet rw
        // -------------------------------------------------
        doubles _xedges_n_Jet = _r["_3D__m_HH__pT_HH__n_Jet"]->xEdges();
        doubles _yedges_n_Jet = _r["_3D__m_HH__pT_HH__n_Jet"]->yEdges();
        doubles _zedges_n_Jet = _r["_3D__m_HH__pT_HH__n_Jet"]->zEdges();
        book(_pr3["_number_of_entries_n_Jet"], "_number_of_entries_n_Jet", _xedges_n_Jet, _yedges_n_Jet, _zedges_n_Jet);

        for ( auto bin : _r["_3D__m_HH__pT_HH__n_Jet"]->bins()) {
          const double _entries = bin.numEntries();
          if (_entries < 10.) {
            std::cout << "In sample " << _dataIdNr << ": the bin at m_HH, pT_hh, n_Jet = " << bin.xMid() << ", " << bin.yMid() << ", " << bin.zMid() << " has only " << _entries << " entries." << std::endl;
          }
          _pr3["_number_of_entries_n_Jet"]->fill({ bin.xMid(), bin.yMid(), bin.zMid(), _entries});
          // bin.errW
        }
        
        // Jet = {-0.5, 3.5, 4.5, 5.5, 6.5, 7.5, 30.5};  // 9,  1.5, 10.5
        book(_pr2_n_n_Jet["number_of_entries_n_Jet_2_3"], "number_of_entries_n_Jet_2_3", _xedges_n_Jet, _yedges_n_Jet);
        book(_pr2_n_n_Jet["number_of_entries_n_Jet_4"],     "number_of_entries_n_Jet_4", _xedges_n_Jet, _yedges_n_Jet);
        book(_pr2_n_n_Jet["number_of_entries_n_Jet_5"],     "number_of_entries_n_Jet_5", _xedges_n_Jet, _yedges_n_Jet);
        book(_pr2_n_n_Jet["number_of_entries_n_Jet_6"],     "number_of_entries_n_Jet_6", _xedges_n_Jet, _yedges_n_Jet);
        book(_pr2_n_n_Jet["number_of_entries_n_Jet_7"],     "number_of_entries_n_Jet_7", _xedges_n_Jet, _yedges_n_Jet);
        book(_pr2_n_n_Jet["number_of_entries_n_Jet_15"],   "number_of_entries_n_Jet_15", _xedges_n_Jet, _yedges_n_Jet);
        
        auto _slices_pr2_n_n_Jet = _pr3["_number_of_entries_n_Jet"]->mkProfiles<2>();  // along the 3rd axis (#2)
        auto _it_sl_pr2_n_n_Jet = _slices_pr2_n_n_Jet.begin();
        for ( auto& [_name, _profile] : _pr2_n_n_Jet) {
          *_profile = *_it_sl_pr2_n_n_Jet;
          ++_it_sl_pr2_n_n_Jet;
        }
        
        
        // weight histograms for _3D__m_HH__pT_HH__cos_theta_star
        book(_pr3["_weights"]           , "_weights"           , _xedges, _yedges, _zedges);
        book(_pr3["_weights_rel_errors"], "_weights_rel_errors", _xedges, _yedges, _zedges);

        book(_pr2_w["weights_0p0_0p25"]               , "weights_0p0_0p25" , _xedges, _yedges);
        book(_pr2_w["weights_0p25_0p5"]               , "weights_0p25_0p5" , _xedges, _yedges);
        book(_pr2_w["weights_0p5_0p75"]               , "weights_0p5_0p75" , _xedges, _yedges);
        book(_pr2_w["weights_0p75_1p0"]               , "weights_0p75_1p0" , _xedges, _yedges);
        book(_pr2_wrerr["weights_rel_errors_0p0_0p25"], "weights_rel_errors_0p0_0p25", _xedges, _yedges);
        book(_pr2_wrerr["weights_rel_errors_0p25_0p5"], "weights_rel_errors_0p25_0p5", _xedges, _yedges);
        book(_pr2_wrerr["weights_rel_errors_0p5_0p75"], "weights_rel_errors_0p5_0p75", _xedges, _yedges);
        book(_pr2_wrerr["weights_rel_errors_0p75_1p0"], "weights_rel_errors_0p75_1p0", _xedges, _yedges);


        if (_reweighting && !_3DreweightingInput14TeV.empty()) {
          for ( auto bin : _r["_3D__m_HH__pT_HH__cos_theta_star"]->bins()) {

            string _key = makeString( {bin.xMid(), bin.yMid(), bin.zMid()}, "__");

            if (_3DreweightingInput14TeV.count(_key) == 1) {  // Use this to be sure that no new elements are inserted into the map.
              double _weight = _3DreweightingInput14TeV[_key][0];  // 0th position is weight
              double _rel_err = _3DreweightingInput14TeV[_key][2];  // 2nd position is relative error
              _pr3["_weights"]->fill(            { bin.xMid(), bin.yMid(), bin.zMid(),  _weight} );
              _pr3["_weights_rel_errors"]->fill( { bin.xMid(), bin.yMid(), bin.zMid(), _rel_err} );
            } 
            else {
              std::cerr << YELLOW "Error: " RESET "The key did not exist! key = " << _key << "." << std::endl;
              std::exit(EXIT_FAILURE);
            }
          }

          auto _slices_pr2_w = _pr3["_weights"]->mkProfiles<2>();  // along the 3rd axis (#2)
          auto _it_sl_pr2_w = _slices_pr2_w.begin();
          for ( auto& [_name, _profile] : _pr2_w) {
            *_profile = *_it_sl_pr2_w;
            ++_it_sl_pr2_w;
          }

          auto _slices_pr2_wrerr = _pr3["_weights_rel_errors"]->mkProfiles<2>();  // along the 3rd axis (#2)
          auto _it_sl_pr2_wrerr = _slices_pr2_wrerr.begin();
          for ( auto& [_name, _profile] : _pr2_wrerr) {
            *_profile = *_it_sl_pr2_wrerr;
            ++_it_sl_pr2_wrerr;
          }
        }
      }

      /// @note Pearson correlation can only be computed with the full run information, 
      /// since all values of the _kinematic_variables["xx"] must to be available.
      /// Also: Only the nominal weight can be computed, since _kinematic_variables does not contain any weights / there is not event weight in 'void finalize()'
      if (_wasAnalyzed && _nominalWeight) {  // true

        book(_p["correlations"], "correlations", _kinematic_variables.size(), 0.5, _kinematic_variables.size()+0.5
                                               , _kinematic_variables.size(), 0.5, _kinematic_variables.size()+0.5 );

        auto _it_map1 = _kinematic_variables.begin();
        double _counter1 = 0;
        for ( ; _it_map1 != _kinematic_variables.end(); ++_it_map1) {
          ++_counter1;
          _outputCSV << "variable_name " << _it_map1->first << std::endl;
          double _counter2 = 0;
          auto _it_map2 = _kinematic_variables.begin();
          for ( ; _it_map2 != _kinematic_variables.end(); ++_it_map2) {
            ++_counter2;
            const auto& [variable_name1, values1] = *_it_map1;
            const auto& [variable_name2, values2] = *_it_map2;
            _outputCSV << "corr_" << variable_name1 << "_" << variable_name2 << " " << pearsonCorrelation(values1, values2) << std::endl;
            _p["correlations"]->fill({_counter1, _counter2, pearsonCorrelation(values1, values2)});
          }
        }
        if (_outputCSV.is_open()) _outputCSV.close();
      }

      // Generate estimates that contain the overflow bins:
      /// @note By taking the ->path() from _h, the original histogram is replaced with the Estimate one and _e stays empty:
      /// *_e["e_m_HH"] = _h["m_HH"]->mkEstimate(_h["m_HH"]->path(), "stats", true, 1.0);
      /// On the other hand, taking the ->path() from _e would store the new histogram in _e. 
      /// *_e["e_m_HH"] = _h["m_HH"]->mkEstimate(_e["e_m_HH"]->path(), "stats", true, 1.0);
      /// It turns out: the first option does not quite work, though I do not knwo why.
      /// Hence: create one dummy histo for each original histo and store it in the path of _e
      /// Doc: second last option:   bool:  divbyvol
      ///             last option:  float:  width of the displayed overflowbin (in units of the resp. histogram). Matches the width of the last regular bin.
      for (const auto& [_histo_name, _histo] : _h) {
        const double _width_of_last_bin = _histo.binning().widths<0>().back();
        *_e["e_"s+_histo_name] = _histo->mkEstimate(_e["e_"s+_histo_name]->path(), "stats", true, _width_of_last_bin);
        /// might want to rescale the underflow bin of all regular histograms to the width of the first instead of last bin:
        // _e["e_"s+_histo_name]->bin( _e["e_"s+_histo_name]->binning().overflowBins()[0] ).scale( _width_of_first_bin/_width_of_last_bin );
      }

      // create 2D slices out of the 3D weights histogram
      /// @note assuming here, that the dimension of axis 3 (cos_theta_star) is the same as the length of 'map<string, Histo2DPtr> _w2',
      /// meaning, that the cos_theta_star axis has 4 bins, and 4 histograms are booked for the 2D weight histograms _w2
      // auto _slices_w2 = _w3["_w3D__m_HH__pT_HH__cos_theta_star"]->mkHistos<2>();
      // auto _it_sl = _slices_w2.begin();
      // for ( auto& [_weightH2_name, _weightH2] : _w2) {
      //   *_weightH2 = *_it_sl;
      //   ++_it_sl;
      // }

      _cutflows->binAt("Taus")->normalizeFirst(dbl(*_eventCount)/sumOfWeights()*(_eventCount->numEntries()));
      _cutflows->binAt("Bjets")->normalizeFirst(dbl(*_eventCount)/sumOfWeights()*(_eventCount->numEntries()));
      // MSG_INFO("CUTFLOWS:\n\n" << _cutflows);
      
      _nominalWeight = false;  // is true by default, and set to false after first execution of 'void finalize()'
    }

    /// @}

  private:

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

    static bool hasHiggsParent(const Particle& particle) {
      bool outcome = false;  // reject the partilce
      for (const Particle& parent : particle.parents()) {
        if (parent.pid() == PID::HIGGS) {
          return true;  // don't reject
        } else if (parent.pid() == particle.pid() ) {
          outcome = hasHiggsParent(parent);
        }
        if (outcome) return outcome;
      }
      // returns false if the list was empty (last recursion step, no Higgs found)
      return outcome;
    }

    Particle retrieveHiggsTauTauFromFS(const Particles& _particles) {
      for (const Particle& p : _particles) {
        const Particle higgs = findHiggsTauTauInAncestors(p);
        if (higgs.abspid() == PID::HIGGS && !higgs.children().empty() && isTau(higgs.children()[0])) {
          return higgs;
        }
      }
      return Particle();  // Return an empty particle if no Higgs found
    }

    Particle findHiggsTauTauInAncestors(const Particle& _particle) {
      for (const Particle& parent : _particle.parents()) {
        if (parent.abspid() == PID::HIGGS && isTau(parent.children()[0])) {
          return parent;
        }
        const Particle higgs = findHiggsTauTauInAncestors(parent);
        if (higgs.abspid() == PID::HIGGS && isTau(higgs.children()[0])) {
          return higgs;
        }
      }
      return Particle();  // Return an empty particle if no Higgs found
    }

    Particle retreiveHiggsFromBjet(const Jet& bjet) {
      for (const Particle& constituent : bjet.particles()) {
        // I assume the higgs it self is not part of the bjet particles.
        const Particle higgs = findHiggsBBInAncestors(constituent);
        if (isHiggs(higgs) && isBottom(higgs.children()[0])) {
          break;
        }
      }
      return Particle();
    } 

    Particle retrieveHiggsBBFromFS(const Particles& _particles) {
      for (const Particle& p : _particles) {
        const Particle higgs = findHiggsBBInAncestors(p);
        if (higgs.abspid() == PID::HIGGS && !higgs.children().empty() && isBottom(higgs.children()[0])) {
          return higgs;
        }
      }
      return Particle();  // Return an empty particle if no Higgs found
    }

    Particle findHiggsBBInAncestors(const Particle& constituent) {
      for (const Particle& parent : constituent.parents()) {
        if (parent.abspid() == PID::HIGGS && isBottom(parent.children()[0])) {
          return parent;
        }
        const Particle higgs = findHiggsBBInAncestors(parent);
        if (higgs.abspid() == PID::HIGGS && isBottom(higgs.children()[0])) {
          return higgs;
        }
      }
      return Particle();  // Return an empty particle if no Higgs found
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
      }
      return photon_mom;
    }

    /// @note naming of the following functions is quite bad, but I will leave it for now:
    /// getReweightingConst: overloaded: 1) for 1D rw, 2) for 3D rw with "3D_EFT" (13 TeV)
    /// getReweightingConst1D14TeV: for 1D reweighting with the 14 TeV code setup (e.g. excluding overflow bins)
    /// getReweightingConst3D: for 3D rw with "3D_EFT_14TeV"  || "3D_EFT_14TeV_wcuts"
    /// getReweightingConst3D_nJet: for 3D rw with "3D_EFT_14TeV_nJet"
    /// getReweightingConst4D: for 4D rw with "4D_EFT_14TeV"
    double getReweightingConst(const std::string& _variableName, const double& _variableValue, const doubles& _inputValues) {
      // _h[_variableName].binning().edges<0>();  // w/o overflow bins
      // _h[_variableName].binning().axis<0>().edges();  // w overflow bins
      // Set the reweighting factor based on the _variableValue
      double _reweightingConst = 1.;
      doubles _histogramEdges = _h[_variableName].binning().axis<0>().edges();
      // since underflow bins are not plotted anymore (because they are empty), so no rw-factor can be extracted
      _histogramEdges = doubles(_histogramEdges.begin()+1, _histogramEdges.end());

      // Check if the dimensions are correct, and if not throw an error
      if (_histogramEdges.size()-1 != _inputValues.size()) {
        std::cerr << YELLOW "Error:" RESET " the dimension of the x axis and the number of reweighting values did not match!" << std::endl;
        std::cerr << "_histogramEdges = " << _histogramEdges << " size: " << _histogramEdges.size() << std::endl;
        std::cerr << "_inputValues = " << _inputValues << " size: " << _inputValues.size() << std::endl;
        std::exit(EXIT_FAILURE); 
      }
      auto _it_edges = _histogramEdges.begin();
      auto _it_values = _inputValues.begin();
      for ( ; _it_edges+1 != _histogramEdges.end(); ++_it_edges, ++_it_values) {
        if ((*_it_edges <= _variableValue) && (_variableValue <= *(_it_edges+1))) {
          _reweightingConst = *_it_values;
          break;
        }
      }
      return _reweightingConst;
    }

    double getReweightingConst1D14TeV(const std::string& _variableName, const double& _variableValue, const doubles& _inputValues) {
      // _h[_variableName].binning().edges<0>();  // w/o overflow bins
      // _h[_variableName].binning().axis<0>().edges();  // w overflow bins
      // Set the reweighting factor based on the _variableValue
      double _reweightingConst = 1.;
      doubles _histogramEdges = _h[_variableName].binning().edges<0>();

      // Check if the dimensions are correct, and if not throw an error
      if (_histogramEdges.size()-1 != _inputValues.size()) {
        std::cerr << YELLOW "Error:" RESET " the dimension of the x axis and the number of reweighting values did not match!" << std::endl;
        std::cerr << "_histogramEdges = " << _histogramEdges << " size: " << _histogramEdges.size() << std::endl;
        std::cerr << "_inputValues = " << _inputValues << " size: " << _inputValues.size() << std::endl;
        std::exit(EXIT_FAILURE); 
      }
      auto _it_edges = _histogramEdges.begin();
      auto _it_values = _inputValues.begin();
      for ( ; _it_edges+1 != _histogramEdges.end(); ++_it_edges, ++_it_values) {
        if ((*_it_edges <= _variableValue) && (_variableValue <= *(_it_edges+1))) {
          _reweightingConst = *_it_values;
          break;
        }
      }
      return _reweightingConst;
    }

    /// Returns 9999. if unsuccessfull
    double getReweightingConst(double _m_HH_value, double _pT_HH_value, double _cos_theta_star_value, std::map<string,double> _inputValues) {

      // _h[_variableName].binning().edges<0>();  // w/o overflow bins
      // _h[_variableName].binning().axis<0>().edges();  // w overflow bins
      // Set the reweighting factor based on the _variableValue
      double _reweightingConst = 1.;
      doubles _histogramEdges_m_HH = _h["m_HH"].binning().edges<0>();
      doubles _histogramEdges_pT_HH = _h["pT_HH"].binning().edges<0>();
      doubles _histogramEdges_cos_theta_star = _h["cos_theta_star"].binning().edges<0>();

      // std::cout << "check bin edges m_HH" << _histogramEdges_m_HH << std::endl;
      // std::cout << "check bin edges pT_HH" << _histogramEdges_pT_HH << std::endl;
      // std::cout << "check bin edges cos_theta_star" << _histogramEdges_cos_theta_star << std::endl;

      string _midpoint_m_HH;
      string _midpoint_pT_HH;
      string _midpoint_cos_theta_star;

      auto _it_edges_m_HH = _histogramEdges_m_HH.begin();
      if (_m_HH_value > _histogramEdges_m_HH.back()) {
        _m_HH_value = _histogramEdges_m_HH.back();
      }
      for ( ; _it_edges_m_HH+1 != _histogramEdges_m_HH.end(); ++_it_edges_m_HH) {
        if ((*_it_edges_m_HH <= _m_HH_value) && (_m_HH_value <= *(_it_edges_m_HH+1))) {
          std::stringstream _midpoint_m_HH_stream;
          _midpoint_m_HH_stream << std::fixed << std::setprecision(3) << (*_it_edges_m_HH + *(_it_edges_m_HH+1))/2;
          _midpoint_m_HH = _midpoint_m_HH_stream.str();
          break;
        }
      }

      auto _it_edges_pT_HH = _histogramEdges_pT_HH.begin();
      if (_pT_HH_value > _histogramEdges_pT_HH.back()) {
        _pT_HH_value = _histogramEdges_pT_HH.back();
      }
      for ( ; _it_edges_pT_HH+1 != _histogramEdges_pT_HH.end(); ++_it_edges_pT_HH) {
        if ((*_it_edges_pT_HH <= _pT_HH_value) && (_pT_HH_value <= *(_it_edges_pT_HH+1))) {
          std::stringstream _midpoint_pT_HH_stream;
          _midpoint_pT_HH_stream << std::fixed << std::setprecision(3) << (*_it_edges_pT_HH + *(_it_edges_pT_HH+1))/2;
          _midpoint_pT_HH = _midpoint_pT_HH_stream.str();
          break;
        }
      }

      auto _it_edges_cos_theta_star = _histogramEdges_cos_theta_star.begin();
      if (_cos_theta_star_value > _histogramEdges_cos_theta_star.back()) {
        _cos_theta_star_value = _histogramEdges_cos_theta_star.back();
      }
      for ( ; _it_edges_cos_theta_star+1 != _histogramEdges_cos_theta_star.end(); ++_it_edges_cos_theta_star) {
        if ((*_it_edges_cos_theta_star <= _cos_theta_star_value) && (_cos_theta_star_value <= *(_it_edges_cos_theta_star+1))) {
          std::stringstream _midpoint_cos_theta_star_stream;
          _midpoint_cos_theta_star_stream << std::fixed << std::setprecision(3) << (*_it_edges_cos_theta_star + *(_it_edges_cos_theta_star+1))/2;
          _midpoint_cos_theta_star = _midpoint_cos_theta_star_stream.str();
          break;
        }
      }

      if (_midpoint_m_HH.empty() || _midpoint_pT_HH.empty() || _midpoint_cos_theta_star.empty()) {
        std::cerr << "variable values: m_HH " << _m_HH_value << " pthh " << _pT_HH_value << " costhetastar " << _cos_theta_star_value << std::endl;
        std::cerr << "midpoints: m_HH " << _midpoint_m_HH << " pthh " << _midpoint_pT_HH << " costhetastar " << _midpoint_cos_theta_star << std::endl;
        return 9999.;
      }

      std::stringstream _key;
      _key << _midpoint_m_HH << "__" << _midpoint_pT_HH << "__" << _midpoint_cos_theta_star;
      // Use this to be sure that no new elements are inserted into the map.
      // It seemed like using 'const std::map<string,double>&' for the _inputValues is more complicated.
      if (_inputValues.count(_key.str()) == 1) {
        _reweightingConst = _inputValues[_key.str()];
      } 
      else {
        std::cerr << "The key did not exist! key = " << _key.str() << "." << std::endl;
        return 9999.;
      }

      return _reweightingConst;
    }

    /// Returns 9999. if unsuccessfull
    double getReweightingConst3D(double _m_HH_value, double _pT_HH_value, double _cos_theta_star_value, std::map<string,double> _inputValues) {

      // _h[_variableName].binning().edges<0>();  // w/o overflow bins
      // _h[_variableName].binning().axis<0>().edges();  // w overflow bins
      // Set the reweighting factor based on the _variableValue
      double _reweightingConst = 1.;
      doubles _histogramEdges_m_HH = _r["_3D__m_HH__pT_HH__cos_theta_star"].binning().edges<0>();
      doubles _histogramEdges_pT_HH = _r["_3D__m_HH__pT_HH__cos_theta_star"].binning().edges<1>();
      doubles _histogramEdges_cos_theta_star = _r["_3D__m_HH__pT_HH__cos_theta_star"].binning().edges<2>();

      // std::cout << "check bin edges m_HH" << _histogramEdges_m_HH << std::endl;
      // std::cout << "check bin edges pT_HH" << _histogramEdges_pT_HH << std::endl;
      // std::cout << "check bin edges cos_theta_star" << _histogramEdges_cos_theta_star << std::endl;

      string _midpoint_m_HH;
      string _midpoint_pT_HH;
      string _midpoint_cos_theta_star;

      auto _it_edges_m_HH = _histogramEdges_m_HH.begin();
      if (_m_HH_value > _histogramEdges_m_HH.back()) {
        _m_HH_value = _histogramEdges_m_HH.back();
      }
      for ( ; _it_edges_m_HH+1 != _histogramEdges_m_HH.end(); ++_it_edges_m_HH) {
        if ((*_it_edges_m_HH <= _m_HH_value) && (_m_HH_value <= *(_it_edges_m_HH+1))) {
          std::stringstream _midpoint_m_HH_stream;
          _midpoint_m_HH_stream << std::fixed << std::setprecision(3) << (*_it_edges_m_HH + *(_it_edges_m_HH+1))/2;
          _midpoint_m_HH = _midpoint_m_HH_stream.str();
          break;
        }
      }

      auto _it_edges_pT_HH = _histogramEdges_pT_HH.begin();
      if (_pT_HH_value > _histogramEdges_pT_HH.back()) {
        _pT_HH_value = _histogramEdges_pT_HH.back();
      }
      for ( ; _it_edges_pT_HH+1 != _histogramEdges_pT_HH.end(); ++_it_edges_pT_HH) {
        if ((*_it_edges_pT_HH <= _pT_HH_value) && (_pT_HH_value <= *(_it_edges_pT_HH+1))) {
          std::stringstream _midpoint_pT_HH_stream;
          _midpoint_pT_HH_stream << std::fixed << std::setprecision(3) << (*_it_edges_pT_HH + *(_it_edges_pT_HH+1))/2;
          _midpoint_pT_HH = _midpoint_pT_HH_stream.str();
          break;
        }
      }

      auto _it_edges_cos_theta_star = _histogramEdges_cos_theta_star.begin();
      if (_cos_theta_star_value > _histogramEdges_cos_theta_star.back()) {
        _cos_theta_star_value = _histogramEdges_cos_theta_star.back();
      }
      for ( ; _it_edges_cos_theta_star+1 != _histogramEdges_cos_theta_star.end(); ++_it_edges_cos_theta_star) {
        if ((*_it_edges_cos_theta_star <= _cos_theta_star_value) && (_cos_theta_star_value <= *(_it_edges_cos_theta_star+1))) {
          std::stringstream _midpoint_cos_theta_star_stream;
          _midpoint_cos_theta_star_stream << std::fixed << std::setprecision(3) << (*_it_edges_cos_theta_star + *(_it_edges_cos_theta_star+1))/2;
          _midpoint_cos_theta_star = _midpoint_cos_theta_star_stream.str();
          break;
        }
      }

      if (_midpoint_m_HH.empty() || _midpoint_pT_HH.empty() || _midpoint_cos_theta_star.empty()) {
        std::cerr << "variable values: m_HH " << _m_HH_value << " pthh " << _pT_HH_value << " costhetastar " << _cos_theta_star_value << std::endl;
        std::cerr << "midpoints: m_HH " << _midpoint_m_HH << " pthh " << _midpoint_pT_HH << " costhetastar " << _midpoint_cos_theta_star << std::endl;
        return 9999.;
      }

      std::stringstream _key;
      _key << _midpoint_m_HH << "__" << _midpoint_pT_HH << "__" << _midpoint_cos_theta_star;
      // Use this to be sure that no new elements are inserted into the map.
      // It seemed like using 'const std::map<string,double>&' for the _inputValues is more complicated.
      if (_inputValues.count(_key.str()) == 1) {
        _reweightingConst = _inputValues[_key.str()];
      } 
      else {
        std::cerr << "The key did not exist! key = " << _key.str() << "." << std::endl;
        return 9999.;
      }

      return _reweightingConst;
    }

    /// Returns 9999. if unsuccessfull
    double getReweightingConst3D_nJet(double _m_HH_value, double _pT_HH_value, double _n_Jet_value, std::map<string,double> _inputValues) {

      // _h[_variableName].binning().edges<0>();  // w/o overflow bins
      // _h[_variableName].binning().axis<0>().edges();  // w overflow bins
      // Set the reweighting factor based on the _variableValue
      double _reweightingConst = 1.;
      doubles _histogramEdges_m_HH = _r["_3D__m_HH__pT_HH__n_Jet"].binning().edges<0>();
      doubles _histogramEdges_pT_HH = _r["_3D__m_HH__pT_HH__n_Jet"].binning().edges<1>();
      doubles _histogramEdges_n_Jet = _r["_3D__m_HH__pT_HH__n_Jet"].binning().edges<2>();

      // std::cout << "check bin edges m_HH" << _histogramEdges_m_HH << std::endl;
      // std::cout << "check bin edges pT_HH" << _histogramEdges_pT_HH << std::endl;
      // std::cout << "check bin edges n_Jet" << _histogramEdges_n_Jet << std::endl;

      string _midpoint_m_HH;
      string _midpoint_pT_HH;
      string _midpoint_n_Jet;

      auto _it_edges_m_HH = _histogramEdges_m_HH.begin();
      if (_m_HH_value > _histogramEdges_m_HH.back()) {
        _m_HH_value = _histogramEdges_m_HH.back();
      }
      for ( ; _it_edges_m_HH+1 != _histogramEdges_m_HH.end(); ++_it_edges_m_HH) {
        if ((*_it_edges_m_HH <= _m_HH_value) && (_m_HH_value <= *(_it_edges_m_HH+1))) {
          std::stringstream _midpoint_m_HH_stream;
          _midpoint_m_HH_stream << std::fixed << std::setprecision(3) << (*_it_edges_m_HH + *(_it_edges_m_HH+1))/2;
          _midpoint_m_HH = _midpoint_m_HH_stream.str();
          break;
        }
      }

      auto _it_edges_pT_HH = _histogramEdges_pT_HH.begin();
      if (_pT_HH_value > _histogramEdges_pT_HH.back()) {
        _pT_HH_value = _histogramEdges_pT_HH.back();
      }
      for ( ; _it_edges_pT_HH+1 != _histogramEdges_pT_HH.end(); ++_it_edges_pT_HH) {
        if ((*_it_edges_pT_HH <= _pT_HH_value) && (_pT_HH_value <= *(_it_edges_pT_HH+1))) {
          std::stringstream _midpoint_pT_HH_stream;
          _midpoint_pT_HH_stream << std::fixed << std::setprecision(3) << (*_it_edges_pT_HH + *(_it_edges_pT_HH+1))/2;
          _midpoint_pT_HH = _midpoint_pT_HH_stream.str();
          break;
        }
      }

      auto _it_edges_n_Jet = _histogramEdges_n_Jet.begin();
      if (_n_Jet_value > _histogramEdges_n_Jet.back()) {
        _n_Jet_value = _histogramEdges_n_Jet.back();
      }
      for ( ; _it_edges_n_Jet+1 != _histogramEdges_n_Jet.end(); ++_it_edges_n_Jet) {
        if ((*_it_edges_n_Jet <= _n_Jet_value) && (_n_Jet_value <= *(_it_edges_n_Jet+1))) {
          std::stringstream _midpoint_n_Jet_stream;
          _midpoint_n_Jet_stream << std::fixed << std::setprecision(3) << (*_it_edges_n_Jet + *(_it_edges_n_Jet+1))/2;
          _midpoint_n_Jet = _midpoint_n_Jet_stream.str();
          break;
        }
      }

      if (_midpoint_m_HH.empty() || _midpoint_pT_HH.empty() || _midpoint_n_Jet.empty()) {
        std::cerr << "variable values: m_HH " << _m_HH_value << " pthh " << _pT_HH_value << " costhetastar " << _n_Jet_value << std::endl;
        std::cerr << "midpoints: m_HH " << _midpoint_m_HH << " pthh " << _midpoint_pT_HH << " costhetastar " << _midpoint_n_Jet << std::endl;
        return 9999.;
      }

      std::stringstream _key;
      _key << _midpoint_m_HH << "__" << _midpoint_pT_HH << "__" << _midpoint_n_Jet;
      // Use this to be sure that no new elements are inserted into the map.
      // It seemed like using 'const std::map<string,double>&' for the _inputValues is more complicated.
      if (_inputValues.count(_key.str()) == 1) {
        _reweightingConst = _inputValues[_key.str()];
      } 
      else {
        std::cerr << "The key did not exist! key = " << _key.str() << "." << std::endl;
        return 9999.;
      }

      return _reweightingConst;
    }

    /// Returns 9999. if unsuccessfull
    /// used for the 4D reweighting, based on m_HH, pT_HH, cos_theta_star, HT_Jets
    double getReweightingConst4D(double _m_HH_value, double _pT_HH_value, double _cos_theta_star_value, double _HT_Jets_value, std::map<string,double> _inputValues) {

      string _HT_Jets_bin = (_HT_Jets_value < 2200.) ? "bin1" : "bin2";
      
      // _h[_variableName].binning().edges<0>();  // w/o overflow bins
      // _h[_variableName].binning().axis<0>().edges();  // w overflow bins
      // Set the reweighting factor based on the _variableValue
      double _reweightingConst = 1.;
      doubles _histogramEdges_m_HH = _r["_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__"s+_HT_Jets_bin].binning().edges<0>();
      doubles _histogramEdges_pT_HH = _r["_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__"s+_HT_Jets_bin].binning().edges<1>();
      doubles _histogramEdges_cos_theta_star = _r["_3D__m_HH__pT_HH__cos_theta_star__HT_Jets__"s+_HT_Jets_bin].binning().edges<2>();

      // std::cout << "check bin edges m_HH" << _histogramEdges_m_HH << std::endl;
      // std::cout << "check bin edges pT_HH" << _histogramEdges_pT_HH << std::endl;
      // std::cout << "check bin edges cos_theta_star" << _histogramEdges_cos_theta_star << std::endl;

      string _midpoint_m_HH;
      string _midpoint_pT_HH;
      string _midpoint_cos_theta_star;

      auto _it_edges_m_HH = _histogramEdges_m_HH.begin();
      if (_m_HH_value > _histogramEdges_m_HH.back()) {
        _m_HH_value = _histogramEdges_m_HH.back();
      }
      for ( ; _it_edges_m_HH+1 != _histogramEdges_m_HH.end(); ++_it_edges_m_HH) {
        if ((*_it_edges_m_HH <= _m_HH_value) && (_m_HH_value <= *(_it_edges_m_HH+1))) {
          std::stringstream _midpoint_m_HH_stream;
          _midpoint_m_HH_stream << std::fixed << std::setprecision(3) << (*_it_edges_m_HH + *(_it_edges_m_HH+1))/2;
          _midpoint_m_HH = _midpoint_m_HH_stream.str();
          break;
        }
      }

      auto _it_edges_pT_HH = _histogramEdges_pT_HH.begin();
      if (_pT_HH_value > _histogramEdges_pT_HH.back()) {
        _pT_HH_value = _histogramEdges_pT_HH.back();
      }
      for ( ; _it_edges_pT_HH+1 != _histogramEdges_pT_HH.end(); ++_it_edges_pT_HH) {
        if ((*_it_edges_pT_HH <= _pT_HH_value) && (_pT_HH_value <= *(_it_edges_pT_HH+1))) {
          std::stringstream _midpoint_pT_HH_stream;
          _midpoint_pT_HH_stream << std::fixed << std::setprecision(3) << (*_it_edges_pT_HH + *(_it_edges_pT_HH+1))/2;
          _midpoint_pT_HH = _midpoint_pT_HH_stream.str();
          break;
        }
      }

      auto _it_edges_cos_theta_star = _histogramEdges_cos_theta_star.begin();
      if (_cos_theta_star_value > _histogramEdges_cos_theta_star.back()) {
        _cos_theta_star_value = _histogramEdges_cos_theta_star.back();
      }
      for ( ; _it_edges_cos_theta_star+1 != _histogramEdges_cos_theta_star.end(); ++_it_edges_cos_theta_star) {
        if ((*_it_edges_cos_theta_star <= _cos_theta_star_value) && (_cos_theta_star_value <= *(_it_edges_cos_theta_star+1))) {
          std::stringstream _midpoint_cos_theta_star_stream;
          _midpoint_cos_theta_star_stream << std::fixed << std::setprecision(3) << (*_it_edges_cos_theta_star + *(_it_edges_cos_theta_star+1))/2;
          _midpoint_cos_theta_star = _midpoint_cos_theta_star_stream.str();
          break;
        }
      }

      if (_midpoint_m_HH.empty() || _midpoint_pT_HH.empty() || _midpoint_cos_theta_star.empty()) {
        std::cerr << "variable values: m_HH " << _m_HH_value << " pthh " << _pT_HH_value << " costhetastar " << _cos_theta_star_value << " HTJets bin: " << _HT_Jets_bin << std::endl;
        std::cerr << "midpoints: m_HH " << _midpoint_m_HH << " pthh " << _midpoint_pT_HH << " costhetastar " << _midpoint_cos_theta_star << " HTJets bin: " << _HT_Jets_bin << std::endl;
        return 9999.;
      }

      std::stringstream _key;
      _key << _midpoint_m_HH << "__" << _midpoint_pT_HH << "__" << _midpoint_cos_theta_star << "__" << _HT_Jets_bin;
      // Use this to be sure that no new elements are inserted into the map.
      // It seemed like using 'const std::map<string,double>&' for the _inputValues is more complicated.
      if (_inputValues.count(_key.str()) == 1) {
        _reweightingConst = _inputValues[_key.str()];
      } 
      else {
        std::cerr << "The key did not exist! key = " << _key.str() << "." << std::endl;
        return 9999.;
      }

      return _reweightingConst;
    }


    strings splitString(std::string& input_string, const std::string& delimiter) {
      strings result;
      size_t pos = 0;
      std::string token;
      while ((pos = input_string.find(delimiter)) != std::string::npos) {
        token = input_string.substr(0, pos);
        result.push_back(token);
        input_string.erase(0, pos + delimiter.size());
      }
      // append last portion, that was behind the last delimiter
      result.push_back(input_string);
      return result;
    }

    string makeString(const doubles& input, const std::string& delimiter) {
      std::ostringstream oss;
      oss << std::fixed << std::setprecision(3);  // fixed format, always 3 digits
  
      for (size_t i = 0; i < input.size(); ++i) {
          oss << input[i];
          if (i + 1 < input.size()) {  // making sure the delimiter is not added to the end of the output string
              oss << delimiter;
          }
      }
  
      return oss.str();
    }

    doubles makeBinsExp(const double& _start, const double& _stop, const size_t& _n_steps, const double& exponent) {
      // exponent should be between 0 and 1, 1 = linear, the smaller the more log-like
      if (_start <= 0) {
        std::cerr << YELLOW "Warning: " RESET "you should not use values <= 0 as starting point in the makeBinsExp() method" << std::endl;
        return makeBinsExp((_start + 1.), _stop, _n_steps, exponent);
      } else {
        const function<double(double)> _func    = [exponent](double x) { return pow(x, exponent);   }; 
        const function<double(double)> _invfunc = [exponent](double x) { return pow(x, 1/exponent); };
        doubles _bins = fnspace(_n_steps, _start, _stop, _func, _invfunc);
        for ( auto _it = _bins.begin(); _it != _bins.end(); ++_it ) {
          long int _valby10 = round( (*_it / 10.) );
          // std::cerr << round(*_it) << " < rounded, long int rounded / 10 >" << _valby10 << std::endl;
          *_it = _valby10 * 10.;
        }
        return _bins;
      }
    }

    double pearsonCorrelation(const doubles& x, const doubles& y) {
      size_t n = x.size();

      double mean_x = std::accumulate(x.begin(), x.end(), 0.0) / n;
      double mean_y = std::accumulate(y.begin(), y.end(), 0.0) / n;

      double numerator = 0.0;
      double sum_dx2 = 0.0;
      double sum_dy2 = 0.0;

      for (size_t i = 0; i < n; ++i) {
          double dx = x[i] - mean_x;
          double dy = y[i] - mean_y;
          numerator += dx * dy;
          sum_dx2 += dx * dx;
          sum_dy2 += dy * dy;
      }

      double denominator = std::sqrt(sum_dx2 * sum_dy2);
      if (denominator == 0.0) return 0.0;  // avoid division by zero

      return numerator / denominator;
    }

    /// @name Histograms
    /// @{

    map<string, Histo1DPtr> _h;
    map<string, Histo1DPtr> _w;
    // map<string, Histo2DPtr> _w2;
    // map<string, Histo3DPtr> _w3;
    map<string, Histo3DPtr> _r;
    map<string, Profile2DPtr> _pr2_n;
    map<string, Profile2DPtr> _pr2_n_n_Jet;
    map<string, Profile2DPtr> _pr2_w;
    map<string, Profile2DPtr> _pr2_wrerr;
    map<string, Profile3DPtr> _pr3;
    map<string, Estimate1DPtr> _e;
    map<string, Histo2DPtr> _c;
    map<string, Profile2DPtr> _p;
    CutflowsPtr _cutflows;

    /// @}

    /// @name Variables
    /// @{

    // Output file for debugging
    std::ofstream _outputFileGeneral;
    // Output file for storing information relevant for plotting. 
    // Layout:
    // name1 value value value ... [newline]
    // name2 value value value ... [newline]
    std::ofstream _outputCSV;
    // Output file for the cutflow, could be removed later on; The Cutflow is better observed in the histograms
    std::ofstream _outputCutflow;
    // Vector of input files with the reweighting factors
    std::vector<doubles> _reweightingInputValues;  // std::vector<doubles>
    std::map<string,double> _reweightingInputPairs;
    bool _reweighting;
    // will be filled with {value, valueErr, relativeErr};
    std::map<string,doubles> _3DreweightingInput14TeV;
    // For the correlations:
    // doubles _list_m_HH;
    // doubles _list_n_Jet;
    // doubles _list_pT_HH;
    std::map<string, doubles> _kinematic_variables;
    
    int _tmpEventCount = 0;
    CounterPtr _eventCount;
    double _run2Luminosity = 140070.0;
    double _HLLHCLuminosity = 3000000.0;
    double _luminosity;
    bool _wasAnalyzed = false;
    bool _nominalWeight = true;

    bool _validation14TeV = false;

    // Analysis Option INVISIBLES: whether to include invisible final state particles (neutrinos) or not
    bool _includeInvisibles = false;
    // Analysis Option MUONS: whether to include Muons in jet reco or not; could be removed and instead included by default
    bool _includeMuonsInJets = false;
    // Analysis Option TRUEBH: whether to calculate with the real Higgs momentum instead of the invariant dibjet momentum
    /// @note I will now be using TRUEBH more in the sense of TRUEH, not only applying the option to bjets, but also to taus.
    /// Renaiming seemed to complicated for now, might do this later
    bool _trueH = false;
    // Analysis Option ANALYSISCUTS: whether to make kinematic cuts, based on JHEP07(2023)040
    bool _analysisCuts = false;
    // Analysis Option REWEIGHTING: whether  to apply weights (bool) and to which sample (size_t). 
    //                              Designed for a reweighting of the SM sample to some EFT sample w.r.t. some kinematic variable for which a histogram exists.
    size_t _reweightingNr;
    // Analysis Option REWEIGHTINGVARS: names of all histograms in the correct order that are used for the reweighting,
    //                                  "__" should be used as delimiter (e.g. 3D_EFT__m_HH__pT_HH)
    ///                                 @note 3D_EFT or 3D_EFT_14TeV always need to be first, if applied
    ///                                       Options: 3D_EFT, 3D_EFT_14TeV, 3D_EFT_14TeV_wcuts, 3D_EFT_14TeV_nJet, m_HH, pT_HH, cos_theta_star, n_Jet
    strings _reweightingVariableNames;
    // Analysis Option IDNR: get the analyzed datasets identification number. 
    //                       Required for the output file naming: expect either "123456" or "123456_test"
    std::string _dataIdNr;

    // Declare some Cut objets
    Cut el_cut =  Cuts::NOCUT;
    Cut mu_cut =  Cuts::NOCUT;
    Cut jet_cut = Cuts::pT > 20*GeV;  // Default minimum jet pT
    Cut tau_cut = Cuts::NOCUT;
    /// @}

  };


  RIVET_DECLARE_PLUGIN(MY_HHBBTT_ANALYSIS);

}
