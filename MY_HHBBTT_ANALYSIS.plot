BEGIN PLOT /MY_HHBBTT_ANALYSIS/Taus
XMajorTicksAngle=45
LogY=0
YMin=0
YMax=27500
LegendAlign=l
LegendAnchor=upper left
LegendXPos=0.0
LegendYPos=0.7
BottomMargin=3
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/Bjets
XMajorTicksAngle=45
LogY=0
YMin=0
YMax=27500
LegendAlign=l
LegendAnchor=upper left
LegendXPos=0.0
LegendYPos=0.7
BottomMargin=3
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/.*m_.*
LegendAlign=l
LegendAnchor=upper left
LegendXPos=0.0
LegendYPos=0.97
# IncludeOverflows=1
# OverflowWidthFrac=0.03
# UnderflowWidthFrac=0.03
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_.*
LegendAlign=l
LegendAnchor=upper left
LegendXPos=0.0
LegendYPos=0.97
LogY=0
IncludeOverflows=1
OverflowWidthFrac=0.03
UnderflowWidthFrac=0.03
GofLegend=1
GofType=naiveChi2
RatioPlotYMin=0.
RatioPlotYMax=2.
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_.*
LogY=1
# XMin=0
UnderflowWidthFrac=0.001
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/.*m_tautau
Title=Ditau invariant mass spectrum ($\rightarrow m_H$)
# XMinorTickMarks=0
XLabel=$m_{\tau\tau}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{\tau\tau}$ [a.u.]
# LegendAnchor=upper left
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/.*m_bb
Title=Dibjet invariant mass spectrum ($\rightarrow m_H$)
XLabel=$m_{bb}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{\tau\tau}$ [a.u.]
# LegendAnchor=upper left
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/.*m_HH.*
Title=Di-Higgs invariant mass spectrum
XLabel=$m_{HH}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{HH}$ [a.u.]
LegendXPos=0.55
LegendYPos=0.71
# XMin=0
UnderflowWidthFrac=0.001
# LegendAnchor=upper left
# RatioPlot=1
# RatioPlot1=1
# RatioPlot1YMin=0
# RatioPlot1YMax=10
# RatioPlot1LogY=1
# RatioPlotYMin=0
# RatioPlotYMax=10
# RatioPlotLogY=1
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/.*n_Jet
Title=Dibjet invariant mass spectrum ($\rightarrow m_H$)
XLabel=Number of jets
YLabel=[a.u.]
LegendXPos=0.55
LegendYPos=0.71
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_dR_tautau
LegendXPos=0.55
LegendYPos=0.71
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_dR_bb
LegendXPos=0.55
LegendYPos=0.71
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_MET
Title=Missing transverse momentum
XLabel=$p_\text{T}^\text{miss}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}p_\text{T}^\text{miss}$ [events / GeV]
LegendXPos=0.55
LegendYPos=0.71
YMin=0.0
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_HT_Jets
Title=Scalar sum of jet-$p_\text{T} > 30$ GeV
XLabel=$H_\text{T}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}H_\text{T}$ [events / GeV]
LegendXPos=0.55
LegendYPos=0.71
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_H.*
LegendXPos=0.05
LegendYPos=0.58
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_HH
LegendXPos=0.22
LegendYPos=0.97
# YMin=0.0000001
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_HH_normal
LegendXPos=0.0
LegendYPos=0.58
# YMin=0.000001
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_Jet.*
LegendXPos=0.1
LegendYPos=0.58
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_Jet_sublead
LegendXPos=0.0
LegendYPos=0.58
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_cos_theta_star
LegendXPos=0.0
LegendYPos=0.71
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/corr.*
LogY=0
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/corr_pTHH_NJet
Title=Correlation of $p^T_{HH}$ and $N_\mathrm{Jet}$
#": R ="
XLabel=$p^T_{HH}$ [GeV]
YLabel=Number of Jets
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/corr_mHH_pTHH
Title=Correlation of $m_{HH}$ and $p^T_{HH}$
#": R ="
XLabel=$m_{HH}$ [GeV]
YLabel=$p^T_{HH}$ [GeV]
XMin=0
XMax=1600
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/corr_mHH_NJet
Title=Correlation of $m_{HH}$ and $N_\mathrm{Jet}$
#": R ="
XLabel=$m_{HH}$ [GeV]
YLabel=Number of Jets
XMin=0
XMax=1600
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/correlations
XMajorTicksAngle=45
LogY=0
ZMin=-1
ZMax=1
BottomMargin=2
LeftMargin=1.5
END PLOT

BEGIN TEXT /MY_HHBBTT_ANALYSIS/* logo
PlotText=\\fontsize{14pt}{14pt}\\selectfont {\\bfseries \\itshape ATLAS} \\fontsize{12pt}{12pt}\\selectfont Internal \n \\fontsize{10pt}{10pt}\\selectfont $\sqrt{s}$ = 13 TeV, 140 fb$^{-1}$
XPos=0.63
YPos=0.81
# FontSize=14
END TEXT
