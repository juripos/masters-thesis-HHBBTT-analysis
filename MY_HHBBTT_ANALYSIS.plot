BEGIN PLOT /MY_HHBBTT_ANALYSIS/jets_excl
Title=Exclusive jet multiplicity
XMinorTickMarks=0
XLabel=$N_\text{jets}$
LogY=0
YLabel=$\text{d}\sigma / \text{d} N_\text{jets}$ [fb]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/bjets_excl
Title=Exclusive $b$-jet multiplicity
XMinorTickMarks=0
XLabel=$N_{b\text{-jets}}$
LogY=0
YLabel=$\text{d}\sigma / \text{d} N_{b\text{-jets}}$ [fb]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/Taus
XMajorTicksAngle=45
LogY=0
BottomMargin=3
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/Bjets
XMajorTicksAngle=45
LogY=0
BottomMargin=3
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/taus_excl
Title=Exclusive $\tau$ multiplicity
XMinorTickMarks=0
XLabel=$N_\tau$
LogY=0
YLabel=$\text{d}\sigma / \text{d} N_\tau$ [fb]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/HT_jets
Title=Scalar jet-$p_\text{T}$ sum
XMinorTickMarks=0
XLabel=$H_\text{T}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma / \text{d} H_\text{T}$ [fb / GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/m_tautau
Title=Ditau invariant mass spectrum ($\rightarrow m_H$)
XLabel=$m_{\tau\tau}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{\tau\tau}$ [fb / GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/m_bb
Title=Dib-jet invariant mass spectrum ($\rightarrow m_H$)
XLabel=$m_{bb}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{\tau\tau}$ [fb / GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/m_HH
Title=Dihiggs invariant mass spectrum
XLabel=$m_{HH}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{HH}$ [fb / GeV]
END PLOT


