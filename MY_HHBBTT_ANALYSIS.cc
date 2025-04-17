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



namespace Rivet {


  /// @brief Add a short analysis description here
  class MY_HHBBTT_ANALYSIS : public Analysis {
  public:

    /// Constructor
    RIVET_DEFAULT_ANALYSIS_CTOR(MY_HHBBTT_ANALYSIS);

    std::ofstream _outputFileGeneral;
    std::ofstream _outputCutflow;

    int _rawEventCount = 0;
    bool _includeInvisibles = false;
    bool _includeMuonsInJets = false;
    bool _trueHFromBjet = false;

    /// @name Analysis methods 
    /// @{

    /// Book histograms and initialise projections before the run
    void init() {

      // standard order of the options: INVISIBLES MUONS TRUEBH
      if ( getOption("INVISIBLES") == "TRUE" ) _includeInvisibles = true;  // default: false  // MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE
      if ( getOption("MUONS") == "TRUE" ) _includeMuonsInJets = true;  // default: false  // MY_HHBBTT_ANALYSIS:MUONS=TRUE
      if ( getOption("TRUEBH") == "TRUE" ) _trueHFromBjet = true;  // default: false  // MY_HHBBTT_ANALYSIS:TRUEBH=TRUE

      if (!_outputFileGeneral.is_open()) _outputFileGeneral.open("outputGeneral.txt");
      if (!_outputCutflow.is_open()) _outputCutflow.open("_outputCutflow.txt");
      
      // Initialise and register projections

      // The basic final-state projection:
      // all final-state particles within the given eta acceptance
      const FinalState fs;  // Cuts::abseta < 4.9

      // The final-state particles declared above are clustered using FastJet with
      // the anti-kT algorithm and a jet-radius parameter 0.4
      // muons and neutrinos are excluded from the clustering
      FastJets jetfs(fs, JetAlg::ANTIKT, 0.6, _includeMuonsInJets ? JetMuons::ALL : JetMuons::NONE, _includeInvisibles ? JetInvisibles::ALL : JetInvisibles::NONE);  // @todo ALL or DECAY?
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
      const strings cfheaders = {"Taus", "Bjets"};
      const strings cfnames_Taus = {"Taus and Jets", "Higgs as parent", "Basic cuts", "bb$\\tau\\tau$", "110 GeV $\\leq m_{\\tau\\tau} \\leq 140$ GeV"};
      const strings cfnames_Bjets = {"Taus and Jets", "Bjets", "Basic cuts", "bb$\\tau\\tau$", "110 GeV $\\leq m_\\text{bb} \\leq 140$ GeV"};
      book(_cutflows, cfheaders, {cfnames_Taus, cfnames_Bjets});
      
      // Book histograms
      // book(_h["HT_jets"],       "HT_jets", 100,   0., 1000.);
      book(_h["m_tautau"],      "m_tautau",  60,  _includeInvisibles ? 115. : 0., _includeInvisibles ? 135. : 250);
      book(_h["m_bb"],              "m_bb",  60,   _trueHFromBjet ? 115. : 0., _trueHFromBjet ? 135. : 250);
      book(_h["m_HH"],             "m_HH",  60,   0., 1200.);

    }


    /// Perform the per-event analysis
    void analyze(const Event& event) {
      _cutflows->groupfillinit();
      _rawEventCount ++;
      _outputFileGeneral << "Event: " << _rawEventCount << std::endl;

      // Retrieve clustered jets, sorted by pT, with a minimum pT cut
      Jets jets = apply<FastJets>(event, "jets").jetsByPt();

      // Retrieve taus, sorted by pT
      Particles taus = apply<TauFinder>(event, "Taus").particlesByPt();
      
      if(_cutflows->groupfillnext((taus.size()>0 && jets.size()>0))) vetoEvent;  // "Taus and Jets",
                                                                                 // I'm a bit unsure about the
                                                                                 // logic of the if statement
                                                                                 // here, but it seems to be
                                                                                 // correct.. (see EXAMPLE_CUTFLOW.cc)

      /// filter for the the correct taus descending from a Higgs
      Particles taus_filtered;
      for (const Particle& tau : taus) {
        if (hasHiggsParent(tau)) {
          taus_filtered.push_back(tau);
        }
      }
      _cutflows->fillnext("Taus",taus_filtered.size()>0);  // "Higgs as parent"

      // Find bjets:
      // Select jets ghost-associated to B-hadrons with a certain fiducial selection
      Jets bjets = select(jets, hasBTag());  // hasBTag(Cuts::pT > 5*GeV && Cuts::abseta < 2.5)
      _cutflows->fillnext("Bjets", bjets.size()>0);  // "Bjets"

      // apply basic Cuts on taus and bjets:
      bjets = select(bjets, (Cuts::pT > 20*GeV && Cuts::abseta < 2.5) || (Cuts::pT > 30*GeV && Cuts::abseta > 2.5 && Cuts::abseta < 4.5));  // @todo insert correct cuts according to paper
      taus_filtered = select(taus_filtered, Cuts::pT > 20*GeV && Cuts::abseta < 2.5 && !(Cuts::abseta > 1.37 && Cuts::abseta < 1.52));  // @todo insert correct cuts according to paper
      _cutflows->fillnext("Taus", taus_filtered.size()>0);  // "Basic cuts"
      _cutflows->fillnext("Bjets", bjets.size()>0);  // "Basic cuts"

      if (taus_filtered.size()!=2 && bjets.size()<2)
      {
        _outputFileGeneral << "Found " << taus_filtered.size() << " taus and " << bjets.size() << "bjets" << std::endl;
      }

      // discard all events with too little bjets or #taus != 2
      if (!_cutflows->groupfillnext((taus_filtered.size() == 2) && (bjets.size() >= 2))) vetoEvent;  // "bb$\\tau\\tau$"

      // retreive higgs from bjets, if _trueHFromBjet is true
      Particle higgs_from_bjets;
      if (_trueHFromBjet) {
        for (const Jet& bjet : bjets) {
          Particles bjet_constituents = bjet.particles();
          std::vector<bool> ancestor_values;
          bool higgs_is_ancestor = false;

          // find the bjets with higgs as ancestors
          for (const Particle& constituent : bjet_constituents) {
            ancestor_values.push_back(hasHiggsParent(constituent, true));
          }
          higgs_is_ancestor = majorityIsTrue(ancestor_values);

          // extract the higgs
          if (higgs_is_ancestor) {
            higgs_from_bjets = retreiveHiggsFromBjet(bjet);
          }

          // if it was found, there is no need to proceed with searching
          if (higgs_from_bjets.abspid() == PID::HIGGS) {
            break;
          }
        }
        
        // validate the higgses
        if (higgs_from_bjets.abspid() != PID::HIGGS) {
          std::cerr << YELLOW "Warning: " RESET "Higgs was not found, event " << _rawEventCount << " is vetoed!" << std::endl;
          vetoEvent;
        }
      }

      // tau momentum
      FourMomentum mom_tautau;
      /// calculate (visible) mass from taus:
      // add the (visible) momentum of all descendants from both taus to mom_tautau
      // and add the momentum of all radiated photons from both taus to mom_tautau
      for (const Particle& tau : taus_filtered) {  // allways exactly 2 taus in taus_filtered
        if(tau.children().empty()) {
          mom_tautau += tau.momentum();
          std::cerr << YELLOW "Warning: " RESET "No child descending from the tau lepton. Its momentum was added directly." << std::endl;
        } else {
          mom_tautau += totalDescendantsMomentum(tau);
        }
        mom_tautau += totalRadiatedPhotonMomentum(tau);
      }
      // tau mass
      const double m_tautau = (mom_tautau).mass();

      /// two options for calculating the bjet mass:
      // // 1. take the first two bjets (sorted by pt):
      // FourMomentum mom_bb = bjets[0].mom() + bjets[1].mom();
      // const double m_bb = (mom_bb).mass();

      // 2. take the pairs of bjets closets to the higgs mass:
      // bjet momentum
      FourMomentum mom_bb;
      // bjet mass
      double m_bb = 0.;
      set_best_mass(bjets,mom_bb,m_bb);

      if (_trueHFromBjet) {
        // overwrite mom_bb and m_bb with the higgs mass
        mom_bb = higgs_from_bjets.momentum();
        m_bb = mom_bb.mass();
      }

      // fill the histograms with the two single higgs masses and the mass of the dihiggs system
      _h["m_bb"]->fill(m_bb/GeV);
      _h["m_tautau"]->fill(m_tautau/GeV);
      const double m_HH = (mom_bb + mom_tautau).mass();
      _h["m_HH"]->fill(m_HH/GeV);

      _cutflows->fillnext("Taus",(m_tautau<=140*GeV && m_tautau>=110*GeV));  // "110 GeV <= m_tautau <= 140 GeV"
      _cutflows->fillnext("Bjets",(m_bb<=140*GeV && m_bb>=110*GeV));  // "110 GeV <= m_bb <= 140 GeV"

      // Apply a missing-momentum cut
      // if (apply<MissingMomentum>(event, "MET").missingPt() < 30*GeV)  vetoEvent;

    }


    /// Normalise histograms etc., after the run
    void finalize() {
      // scale(_h, _rawEventCount);
      scale(_h, crossSection() / femtobarn  / sumOfWeights());

      _cutflows->binAt("Taus")->normalizeFirst(_rawEventCount);
      _cutflows->binAt("Bjets")->normalizeFirst(_rawEventCount);
      // MSG_INFO("CUTFLOWS:\n\n" << _cutflow_taus);
      // MSG_INFO("CUTFLOWS:\n\n" << _cutflow_bjets);
      _cutflows->print(_outputCutflow);

      if (_outputFileGeneral.is_open()) _outputFileGeneral.close();
      if (_outputCutflow.is_open()) _outputCutflow.close();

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
        if (higgs.abspid() == PID::HIGGS) {
          break;
        }
      }
      return higgs;
    } 
    
    Particle findHiggsInAncestors(const Particle& constituent) {
      Particle higgs;
      for (const Particle& parent : constituent.parents()) {
        if (parent.abspid() == PID::HIGGS) {
          return parent;
        } else {
          higgs = findHiggsInAncestors(parent);
        }
        if (higgs.abspid() == PID::HIGGS) {
          return higgs;
        }
      }
      return higgs;
    }

    FourMomentum totalDescendantsMomentum(const Particle& particle) {
      // It is expected that particle has children when calling the function for the first time
      FourMomentum total_mom;

      // Deciding whether to include neutrinos or not
      Cut children_cuts;
      if (_includeInvisibles){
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
          total_mom += totalDescendantsMomentum(child);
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
    CutflowsPtr _cutflows;
    /// @}


  };


  RIVET_DECLARE_PLUGIN(MY_HHBBTT_ANALYSIS);

}
