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

namespace Rivet {


  /// @brief Add a short analysis description here
  class MY_HHBBTT_ANALYSIS : public Analysis {
  public:

    /// Constructor
    RIVET_DEFAULT_ANALYSIS_CTOR(MY_HHBBTT_ANALYSIS);
    bool _writemode = false;
    std::ofstream outputFile1tau;
    std::ofstream outputFile3tau;
    std::ofstream outputFile4tau;
    std::ofstream outputFile0bjet;
    std::ofstream outputFile1bjet;
    std::ofstream outputFile3bjet;
    std::ofstream outputFile4bjet;
    std::ofstream outputFileGeneral;
    std::ofstream outputCutflow;

    int _rawEventCount = 0;
    std::string _sample;
    size_t _deltaR_TausBjets;

    /// @name Analysis methods 
    /// @{

    /// Book histograms and initialise projections before the run
    void init() {

      _sample = getOption("SAMPLE");  // use this to name outputs differently for different samples

      if ( getOption("WMODE") == "TRUE" || getOption("WMODE") == "YES" )  _writemode = true;  // MY_HHBBTT_ANALYSIS:WMODE=TRUE
      if (_writemode && !outputFile1tau.is_open()) outputFile1tau.open("eventsWith1tau.txt");
      if (_writemode && !outputFile3tau.is_open()) outputFile3tau.open("eventsWith3tau.txt");
      if (_writemode && !outputFile4tau.is_open()) outputFile4tau.open("eventsWith4tau.txt");
      if (_writemode && !outputFile0bjet.is_open()) outputFile0bjet.open("eventsWith0bjet.txt");
      if (_writemode && !outputFile1bjet.is_open()) outputFile1bjet.open("eventsWith1bjet.txt");
      if (_writemode && !outputFile3bjet.is_open()) outputFile3bjet.open("eventsWith3bjet.txt");
      if (_writemode && !outputFile4bjet.is_open()) outputFile4bjet.open("eventsWith4bjet.txt");
      if (!outputFileGeneral.is_open()) outputFileGeneral.open("outputGeneral.txt");
      if (!outputCutflow.is_open()) outputCutflow.open("outputCutflow.txt");
      
      // Initialise and register projections

      // The basic final-state projection:
      // all final-state particles within
      // the given eta acceptance
      const FinalState fs(Cuts::abseta < 4.9);
      // const FinalState positrons(Cuts::pid == PID::POSITRON);
      // declare(positrons, "positrons");

      // The final-state particles declared above are clustered using FastJet with
      // the anti-kT algorithm and a jet-radius parameter 0.4
      // muons and neutrinos are excluded from the clustering
      FastJets jetfs(fs, JetAlg::ANTIKT, 0.4, Cuts::abseta < 4.5 && Cuts::pT > 10*GeV, JetMuons::NONE, JetInvisibles::NONE);  // , Cuts::abseta < 4.5 && Cuts::pT > 10*GeV # after the 0.4
      declare(jetfs, "jets");

      // // FinalState of direct photons and bare muons and electrons in the event
      // DirectFinalState photons(Cuts::abspid == PID::PHOTON);
      // DirectFinalState bare_leps(Cuts::abspid == PID::MUON || Cuts::abspid == PID::ELECTRON);

      // // Dress the bare direct leptons with direct photons within dR < 0.1,
      // // and apply some fiducial cuts on the dressed leptons
      // Cut lepton_cuts = Cuts::abseta < 2.5 && Cuts::pT > 20*GeV;
      // LeptonFinder dressed_leps(bare_leps, photons, 0.1, lepton_cuts);
      // declare(dressed_leps, "leptons");

      TauFinder taus(TauDecay::ANY, Cuts::abseta < 4.9);  // , Cuts::abseta < 4.9
      declare(taus, "Taus");
      _deltaR_TausBjets = 0.2;

      // Missing momentum
      // declare(MissingMomentum(fs), "MET");

      // Book two cutflows, one for the Taus, one for the Bjets.
      // Then define the columns for each cutflow.
      book(_cutflows, {"cuts_2taus","cuts_2bjets"});
      const strings cfnames_2T = {"retreived taus", "discard taus intersectig with bjets if taus.size() > 2", "m_tautau <= 125 GeV", "m_tautau > 125 GeV"};  // , "is jet"
      const strings cfnames_2B = {"has Btag", "m_bb <= 125 GeV", "m_bb > 125 GeV"};
      book(_cutflows->bin(1), "cuts_2taus", cfnames_2T);
      book(_cutflows->bin(2), "cuts_2bjets", cfnames_2B);

      // Book histograms
      book(_h["jets_excl"],        "jets_excl",  10, -0.5,  9.5);
      book(_h["bjets_excl"],      "bjets_excl",   5, -0.5,  4.5);
      book(_h["taus_excl"],        "taus_excl",   7, -0.5,  6.5);
      // book(_h["HT_jets"],            "HT_jets", 100,   0., 1000.);
      book(_h["m_2taus"],            "m_2taus",  60,   0., 600.);
      book(_h["m_2bjets"],          "m_2bjets",  60,   0., 600.);
      book(_h["m_HH"],                  "m_HH",  60,   0., 600.);

    }


    /// Perform the per-event analysis
    void analyze(const Event& event) {
      _cutflows->groupfillinit();
      _rawEventCount ++;
      outputFileGeneral << "Event: " << _rawEventCount << std::endl;

      // // find all eplus in the final state of event #13
      // if (_rawEventCount == 13){
      //   Particles eplus = apply<FinalState>(event, "positrons").particles();
      //   outputFileGeneral << "event " << _rawEventCount << " contains " << eplus.size() << " positrons" << std::endl;
      // }

      // Retrieve clustered jets, sorted by pT, with a minimum pT cut
      Jets jets = apply<FastJets>(event, "jets").jetsByPt();
      _h["jets_excl"]->fill(jets.size());

      // Retrieve taus, sorted by pT
      Particles taus = apply<TauFinder>(event, "Taus").particlesByPt();
      _cutflows->fillnext("cuts_2taus",(taus.size()==2));
      
      // // Retrieve all dressed leptons to remove the jets within dR < 0.2 of a dressed lepton -> there are no prompt leptos in PhPy8EG_PDF4LHC15_HHbbttHadHad_HEFT_BM1
      // Particles leptons = apply<LeptonFinder>(event, "leptons").particlesByPt();
      // idiscardIfAnyDeltaRLess(jets, leptons, 0.2);

      // A measure for the amount of hadronic activity in the event
      // const double HT_jets = sum(jets, Kin::pT, 0.0);
      // _h["HT_jets"]->fill(HT_jets/GeV);

      // Find bjets:
      // Select jets ghost-associated to B-hadrons with a certain fiducial selection
      Jets bjets = select(jets, hasBTag(Cuts::pT > 5*GeV));  // hasBTag(Cuts::pT > 5*GeV && Cuts::abseta < 2.5)
      _cutflows->fillnext("cuts_2bjets",(bjets.size()==2));

      if (taus.size() == 1 && outputFile1tau.is_open()){
        outputFile1tau << _rawEventCount << std::endl;
      }
      if (taus.size() == 3 && outputFile3tau.is_open()){
        outputFile3tau << _rawEventCount << std::endl;
      }
      if (taus.size() == 4 && outputFile4tau.is_open()){
        outputFile4tau << _rawEventCount << std::endl;
      }
      if (bjets.size() == 0 && outputFile0bjet.is_open()){
        outputFile0bjet << _rawEventCount << std::endl;
      }
      if (bjets.size() == 1 && outputFile1bjet.is_open()){
        outputFile1bjet << _rawEventCount << std::endl;
      }
      if (bjets.size() == 3 && outputFile3bjet.is_open()){
        outputFile3bjet << _rawEventCount << std::endl;
      }
      if (bjets.size() == 4 && outputFile4bjet.is_open()){
        outputFile4bjet << _rawEventCount << std::endl;
      }

      if ( taus.size() > 2 ) {
        idiscardIfAnyDeltaRLess(taus, bjets, _deltaR_TausBjets);  // remove all taus that come from a bjet
      }
      _cutflows->fillnext("cuts_2taus",(taus.size()==2));

      // Check how many jets, taus and bjets we found
      _h["taus_excl"]->fill(taus.size());
      _h["bjets_excl"]->fill(bjets.size());

      if (!((taus.size() >= 2) && (bjets.size() >= 2))) vetoEvent;

      // outputFileGeneral << "# bjets = " << bjets.size() << std::endl;
      // double _m_higgs = 125*GeV;
      // for (size_t i = 0; i < bjets.size(); i++) {
      //   for (size_t j = 0; j < i; j++) {
      //     FourMomentum _mom = bjets[i].mom() + bjets[j].mom();
      //     const double _mass = _mom.mass();
      //     outputFileGeneral << "m_"<<i<<j<<" = " << _mass/GeV << " (delta_m = "<<std::abs(_mom.mass()-_m_higgs)/GeV<<")" << std::endl;
      //   }
      // }
      // outputFileGeneral << "Best Mass: " << best_mass(bjets) << std::endl;

      // take the first two taus (sorted by pt):
      FourMomentum mom_2taus = taus[0].mom() + taus[1].mom();  
      FourMomentum mom_2bjets = bjets[0].mom() + bjets[1].mom();
      const double m_2bjets = (mom_2bjets).mass();
      const double m_2taus = (mom_2taus).mass();

      // // take the pairs of taus and bjets closets to the higgs mass:
      // FourMomentum mom_2bjets;
      // FourMomentum mom_2taus;
      // double m_2bjets = 0.;
      // double m_2taus = 0.; 
      // set_best_mass(bjets,mom_2bjets,m_2bjets);
      // set_best_mass(taus,mom_2taus,m_2taus);
      // // outputFileGeneral << "check:" << (m_2bjets == 0.) << (m_2taus == 0.)
      // //                               << (0. == best_mass(bjets)) << (0. == best_mass(taus))
      // //                               << (m_2bjets == best_mass(bjets)) << (m_2taus == best_mass(taus)) << std::endl;

      _h["m_2bjets"]->fill(m_2bjets/GeV);
      _h["m_2taus"]->fill(m_2taus/GeV);
      const double m_HH = (mom_2bjets + mom_2taus).mass();
      _h["m_HH"]->fill(m_HH/GeV);

      _cutflows->fillnext("cuts_2taus",(m_2taus<=125*GeV));
      _cutflows->fillnext("cuts_2bjets",(m_2bjets<=125*GeV));
      _cutflows->fillnext("cuts_2taus",(m_2taus>125*GeV));
      _cutflows->fillnext("cuts_2bjets",(m_2bjets>125*GeV));

      // Apply a missing-momentum cut
      // if (apply<MissingMomentum>(event, "MET").missingPt() < 30*GeV)  vetoEvent;

    }


    /// Normalise histograms etc., after the run
    void finalize() {
      // scale(_h, crossSection()/sumW());  // check this and the corresponding in local_jO.py
      scale(_h, crossSection() / femtobarn  / sumOfWeights());

      _cutflows->binAt("cuts_2taus")->normalizeFirst(1);
      _cutflows->binAt("cuts_2bjets")->normalizeFirst(1);
      // MSG_INFO("CUTFLOWS:\n\n" << _cutflows);
      _cutflows->print(outputCutflow);

      if (outputFile1tau.is_open()) outputFile1tau.close();
      if (outputFile3tau.is_open()) outputFile3tau.close();
      if (outputFile4tau.is_open()) outputFile4tau.close();
      if (outputFile0bjet.is_open()) outputFile0bjet.close();
      if (outputFile1bjet.is_open()) outputFile1bjet.close();
      if (outputFile3bjet.is_open()) outputFile3bjet.close();
      if (outputFile4bjet.is_open()) outputFile4bjet.close();
      if (outputFileGeneral.is_open()) outputFileGeneral.close();
      if (outputCutflow.is_open()) outputCutflow.close();

    }

    void set_best_mass(const Jets& jets, FourMomentum& best_mom, double& best_mass) {
      if (jets.size() < 2) return;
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
      if (taus.size() < 2) return;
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

    /// @}


    /// @name Histograms
    /// @{
    map<string, Histo1DPtr> _h;
    CutflowsPtr _cutflows;
    /// @}


  };


  RIVET_DECLARE_PLUGIN(MY_HHBBTT_ANALYSIS);

}
