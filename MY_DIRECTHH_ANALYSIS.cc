// -*- C++ -*-
#include "Rivet/Analysis.hh"
#include "Rivet/Projections/ParticleFinder.hh"
#include "Rivet/Tools/Cutflow.hh"

namespace Rivet {


  /// @brief Add a short analysis description here
  class MY_DIRECTHH_ANALYSIS : public Analysis {
  public:

    /// Constructor
    RIVET_DEFAULT_ANALYSIS_CTOR(MY_DIRECTHH_ANALYSIS);
    bool _writemode = false;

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

      if ( getOption("WMODE") == "TRUE" || getOption("WMODE") == "YES" )  _writemode = true;  // MY_DIRECTHH_ANALYSIS:WMODE=TRUE
      if (!outputFileGeneral.is_open()) outputFileGeneral.open("outputGeneral.txt");
      if (!outputCutflow.is_open()) outputCutflow.open("outputCutflow.txt");
      
      // Initialise and register projections

      // The basic final-state projection:
      // all final-state particles within
      // the given eta acceptance
      const ParticleFinder higgses(Cuts::pid == PID::HIGGS);
      declare(higgses, "Higgses");

      // Book two cutflows, one for the Taus, one for the Bjets.
      // Then define the columns for each cutflow.
      // book(_cutflows, {"Taus","Bjets"});
      // const strings cfnames_T = {"Found2", "discard(taus, bjets, " + std::to_string(_deltaR_TausBjets) + ")", "m_tautau < 110 GeV", "m_tautau > 140 GeV"};  // , "is jet"
      // const strings cfnames_B = {"Btag", "Cuts" "m_bb < 110 GeV", "m_bb > 140 GeV"};
      // book(_cutflows->bin(1), "Taus", cfnames_T);
      // book(_cutflows->bin(2), "Bjets", cfnames_B);

      // Book histograms
      book(_h["higgses_excl"],  "higgses_excl", -0.5,  4.5,     5);
      book(_h["m_H1"],                  "m_H1",   60,   0.,  600.);
      book(_h["m_H2"],                  "m_H2",   60,   0.,  600.);
      book(_h["m_HH"],                  "m_HH",   60,   0.,  600.);

    }


    /// Perform the per-event analysis
    void analyze(const Event& event) {
      // _cutflows->groupfillinit();
      _rawEventCount ++;
      outputFileGeneral << "Event: " << _rawEventCount << std::endl;

      // Retrieve higgses, sorted by pT
      Particles higgses = apply<ParticleFinder>(event, "Higgses").particlesByPt();
      
      _h["higgses_excl"]->fill(higgses.size());

      if (!((higgses.size() >= 2))) vetoEvent;
      // FourMomentum mom_2higgs;
      // FourMomentum mom_2taus;
      // double m_2bjets = 0.;
      // double m_2taus = 0.; 
      // set_best_mass(bjets,mom_2bjets,m_2bjets);
      // set_best_mass(taus,mom_2taus,m_2taus);

      // _h["m_2bjets"]->fill(m_2bjets/GeV);
      // _h["m_2taus"]->fill(m_2taus/GeV);
      // const double m_HH = (mom_2bjets + mom_2taus).mass();
      // _h["m_HH"]->fill(m_HH/GeV);

      // _cutflows->fillnext("Taus",(m_2taus<110*GeV));
      // _cutflows->fillnext("Bjets",(m_2bjets<110*GeV));
      // _cutflows->fillnext("Taus",(m_2taus>140*GeV));
      // _cutflows->fillnext("Bjets",(m_2bjets>140*GeV));
    }


    /// Normalise histograms etc., after the run
    void finalize() {
      scale(_h, crossSection() / femtobarn  / sumOfWeights());

      if (outputFileGeneral.is_open()) outputFileGeneral.close();
      if (outputCutflow.is_open()) outputCutflow.close();
    }

    /// @}


    /// @name Histograms
    /// @{
    map<string, Histo1DPtr> _h;
    CutflowsPtr _cutflows;
    /// @}


  };


  RIVET_DECLARE_PLUGIN(MY_DIRECTHH_ANALYSIS);

}
