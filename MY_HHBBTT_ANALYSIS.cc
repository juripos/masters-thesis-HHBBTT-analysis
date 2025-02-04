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

    std::ofstream outputFileGeneral;
    std::ofstream outputCutflow;

    strings cfheaders_taus;
    strings cfheaders_bjets;
    std::vector<strings> cfnames_taus;
    std::vector<strings> cfnames_bjets;

    int _rawEventCount = 0;
    bool _include_invisibles = false;

    /// @name Analysis methods 
    /// @{

    /// Book histograms and initialise projections before the run
    void init() {

      if ( getOption("INVISIBLES") == "TRUE" ) _include_invisibles = true;  // default: false  // MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE

      if (!outputFileGeneral.is_open()) outputFileGeneral.open("outputGeneral.txt");
      if (!outputCutflow.is_open()) outputCutflow.open("outputCutflow.txt");
      
      // Initialise and register projections

      // The basic final-state projection:
      // all final-state particles within the given eta acceptance
      const FinalState fs;  // Cuts::abseta < 4.9

      // The final-state particles declared above are clustered using FastJet with
      // the anti-kT algorithm and a jet-radius parameter 0.4
      // muons and neutrinos are excluded from the clustering
      FastJets jetfs(fs, JetAlg::ANTIKT, 0.4, JetMuons::NONE, _include_invisibles ? JetInvisibles::ALL : JetInvisibles::NONE);  // @todo ALL or DECAY?
      declare(jetfs, "jets");

      // The taus are not part of the final state, but Rivet can find them automatically
      TauFinder taus(TauDecay::ANY);  // , Cuts::abseta < 4.9
      // // Dress the taus -> does not work just like this, with the "DressedLeptons"
      // FinalState photons(Cuts::abspid == PID::PHOTON);
      // declare(DressedLeptons(photons, taus, 0.1, Cuts::NOCUT), "Taus");
      declare(taus, "Taus");

      // Missing momentum
      // declare(MissingMomentum(fs), "MET");

      // Book two cutflows, one for the Taus, one for the Bjets.
      // Then define the columns for each cutflow.
      cfheaders_taus = {"nTaus=0", "nTaus=1", "nTaus=2", "nTaus=3", "nTaus=4"};
      cfheaders_bjets = {"nbjets=0", "nbjets=1", "nbjets=2", "nbjets=3", "nbjets=4"};
      book(_cutflow_taus, cfheaders_taus);
      book(_cutflow_bjets, cfheaders_bjets);
      const strings cfnames_0T = {"initial", "has higgs as parent", "basic cuts"};
      const strings cfnames_1T = {"initial", "has higgs as parent", "basic cuts"};
      const strings cfnames_2T = {"initial", "has higgs as parent", "basic cuts", "$m_{\\tau\\tau} \\leq 125 GeV$", "m_tautau > 125 GeV"};  // 2 extra lines in the cutflow
      const strings cfnames_3T = {"initial", "has higgs as parent", "basic cuts"};
      const strings cfnames_4T = {"initial", "has higgs as parent", "basic cuts"};
      cfnames_taus = {cfnames_0T, cfnames_1T, cfnames_2T, cfnames_3T, cfnames_4T};
      const strings cfnames_0B = {"initial", "basic cuts"};
      const strings cfnames_1B = {"initial", "basic cuts"};
      const strings cfnames_2B = {"initial", "basic cuts", "m_bb <= 125 GeV", "m_bb > 125 GeV"};
      const strings cfnames_3B = {"initial", "basic cuts"};
      const strings cfnames_4B = {"initial", "basic cuts"};
      cfnames_bjets = {cfnames_0B, cfnames_1B, cfnames_2B, cfnames_3B, cfnames_4B};
      for (size_t i = 0; i < cfheaders_taus.size(); i++) {
        book(_cutflow_taus->bin(i+1), cfheaders_taus[i], cfnames_taus[i]);
      }
      for (size_t i = 0; i < cfheaders_bjets.size(); i++) {
        book(_cutflow_bjets->bin(i+1), cfheaders_bjets[i], cfnames_bjets[i]);
      }
      // book(_cutflows->bin(2), "cuts_2bjets", cfnames_2B);

      // Book histograms
      book(_h["jets_excl"],        "jets_excl",  10, -0.5,  9.5);
      book(_h["bjets_excl"],      "bjets_excl",   5, -0.5,  4.5);
      book(_h["taus_excl"],        "taus_excl",   7, -0.5,  6.5);
      // book(_h["HT_jets"],            "HT_jets", 100,   0., 1000.);
      book(_h["m_2taus"],            "m_2taus",  60,   0., 600.);
      book(_h["m_2bjets"],          "m_2bjets",  60,   0., 600.);
      book(_h["m_HH"],                  "m_HH",  60,   0., 1200.);

    }


    /// Perform the per-event analysis
    void analyze(const Event& event) {
      _cutflow_bjets->groupfillinit();
      _cutflow_taus->groupfillinit();
      _rawEventCount ++;
      outputFileGeneral << "Event: " << _rawEventCount << std::endl;

      // Retrieve clustered jets, sorted by pT, with a minimum pT cut
      Jets jets = apply<FastJets>(event, "jets").jetsByPt();

      // Retrieve taus, sorted by pT
      Particles taus = apply<TauFinder>(event, "Taus").particlesByPt();
      for (size_t i = 0; i < cfheaders_taus.size(); i++) {
        _cutflow_taus->fillnext(cfheaders_taus[i],(taus.size()==i));  // "initial"
      }

      /// filter for the the correct taus
      Particles taus_filtered;
      for (const Particle& tau : taus) {
        if (hasHiggsParent(tau)) {
          taus_filtered.push_back(tau);
        }
      }
      for (size_t i = 0; i < cfheaders_taus.size(); i++) {
        _cutflow_taus->fillnext(cfheaders_taus[i],(taus_filtered.size()==i));  // "has higgs as parent"
      }

      // Find bjets:
      // Select jets ghost-associated to B-hadrons with a certain fiducial selection
      Jets bjets = select(jets, hasBTag());  // hasBTag(Cuts::pT > 5*GeV && Cuts::abseta < 2.5)
      for (size_t i = 0; i < cfheaders_bjets.size(); i++) {
        _cutflow_bjets->fillnext(cfheaders_bjets[i],(bjets.size()==i));  // "initial"
      }

      // apply basic Cuts on taus and bjets:
      bjets = select(bjets, (Cuts::pT > 20*GeV && Cuts::abseta < 2.5) || (Cuts::pT > 30*GeV && Cuts::abseta > 2.5 && Cuts::abseta < 4.5));  // @todo insert correct cuts according to paper
      taus_filtered = select(taus_filtered, Cuts::pT > 20*GeV && Cuts::abseta < 2.5 && !(Cuts::abseta > 1.37 && Cuts::abseta < 1.52));  // @todo insert correct cuts according to paper
      for (size_t i = 0; i < cfheaders_taus.size(); i++) {
        _cutflow_taus->fillnext(cfheaders_taus[i],(taus_filtered.size()==i));  // "basic cuts"
      }
      for (size_t i = 0; i < cfheaders_bjets.size(); i++) {
        _cutflow_bjets->fillnext(cfheaders_bjets[i],(bjets.size()==i));  // "basic cuts"
      }

      // Check how many jets, taus and bjets we found
      _h["taus_excl"]->fill(taus_filtered.size());
      _h["bjets_excl"]->fill(bjets.size());
      _h["jets_excl"]->fill(jets.size());

      // discard all events with too little bjets or #taus != 2
      if (!((taus_filtered.size() == 2) && (bjets.size() >= 2))) vetoEvent;

      /// calculate visible mass from taus:
      // tau momentum
      FourMomentum mom_2taus;
      for (const Particle& tau : taus_filtered) {  // allways exactly 2 taus in taus_filtered
        mom_2taus += totalDescendantsMomentum(tau);
      }
      // tau mass
      const double m_2taus = (mom_2taus).mass();

      /// two options for calculating the bjet mass:
      // // 1. take the first two bjets (sorted by pt):
      // FourMomentum mom_2bjets = bjets[0].mom() + bjets[1].mom();
      // const double m_2bjets = (mom_2bjets).mass();

      // 2. take the pairs of bjets closets to the higgs mass:
      // bjet momentum
      FourMomentum mom_2bjets;
      // bjet mass
      double m_2bjets = 0.;
      set_best_mass(bjets,mom_2bjets,m_2bjets);

      // fill the histograms with the two single higgs masses and the mass of the dihiggs system
      _h["m_2bjets"]->fill(m_2bjets/GeV);
      _h["m_2taus"]->fill(m_2taus/GeV);
      const double m_HH = (mom_2bjets + mom_2taus).mass();
      _h["m_HH"]->fill(m_HH/GeV);

      _cutflow_taus->fillnext("nTaus=2",(m_2taus<=140*GeV && m_2taus>=110*GeV));  // "m_tautau <= 125 GeV"
      _cutflow_taus->fillnext("nTaus=2",(m_2taus>125*GeV));  // "m_tautau > 125 GeV"
      _cutflow_bjets->fillnext("nbjets=2",(m_2bjets<=125*GeV));  // "m_bb <= 125 GeV"
      _cutflow_bjets->fillnext("nbjets=2",(m_2bjets>125*GeV));  // "m_bb > 125 GeV"

      // Apply a missing-momentum cut
      // if (apply<MissingMomentum>(event, "MET").missingPt() < 30*GeV)  vetoEvent;

    }


    /// Normalise histograms etc., after the run
    void finalize() {
      scale(_h, crossSection() / femtobarn  / sumOfWeights());

      for (size_t i = 0; i < cfheaders_taus.size(); i++) {
        _cutflow_taus->binAt(cfheaders_taus[i])->normalizeFirst(_rawEventCount);  // normalize to #events
      }
      for (size_t i = 0; i < cfheaders_bjets.size(); i++) {
        _cutflow_bjets->binAt(cfheaders_bjets[i])->normalizeFirst(_rawEventCount);  // normalize to #events
      }
      // MSG_INFO("CUTFLOWS:\n\n" << _cutflow_taus);
      // MSG_INFO("CUTFLOWS:\n\n" << _cutflow_bjets);
      _cutflow_taus->print(outputCutflow);
      _cutflow_bjets->print(outputCutflow);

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
    bool hasHiggsParent(const Particle& particle) {
      for (const Particle& parent : particle.parents()) {
        if (parent.pid() == PID::HIGGS) {
          return true;
        } else if (parent.abspid() == PID::TAU) {
          return hasHiggsParent(parent);
        }
      }
      return false;
    }
    FourMomentum totalDescendantsMomentum(const Particle& particle) {
      FourMomentum total_mom;

      // Deciding whether to include neutrinos or not
      Cut children_cuts;
      if (_include_invisibles){
        children_cuts = Cuts::NOCUT;
      } else {
        children_cuts =  Cuts::abspid != PID::NU_TAU && Cuts::abspid != PID::NU_E && Cuts::abspid != PID::NU_MU;
        // the latter two are actually not necessary, since pi+/- don't decay within the detectors range
      }

      // @note taus not dressed with photons so far. 
      // Could at this point go up to the taus whos parent is a higgs
      // i.e. the stage at which it is decided whether photons are radiated off (see event 8113 in BM1_had_had file 1)
      
      // iterate over (visible) children
      for (const Particle& child : particle.children(children_cuts)) {
        // if the child does not have further descendants, add its mom to the total_mom
        // if the descendant is not final, add the momentum of its visible children to the total_mom
        if (child.children().empty()) {
          total_mom += child.momentum();
        } else {
          total_mom += totalDescendantsMomentum(child);
        }
      }

      return total_mom;
    }

    /// @}


    /// @name Histograms
    /// @{
    map<string, Histo1DPtr> _h;
    CutflowsPtr _cutflow_taus;
    CutflowsPtr _cutflow_bjets;
    /// @}


  };


  RIVET_DECLARE_PLUGIN(MY_HHBBTT_ANALYSIS);

}
