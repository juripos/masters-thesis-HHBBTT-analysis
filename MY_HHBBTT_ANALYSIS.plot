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
GofLegend=0
GofType=naiveChi2
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_.*
LogY=1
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

BEGIN PLOT /MY_HHBBTT_ANALYSIS/.*m_HH
Title=Di-Higgs invariant mass spectrum
XLabel=$m_{HH}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{HH}$ [a.u.]
# LegendAnchor=upper left
RatioPlot1=1
# RatioPlotYMin=0
# RatioPlotYMax=10
# RatioPlotLogY=1
RatioPlot2=1
RatioPlot2YMin=0
RatioPlot2YMax=10
RatioPlot2LogY=1
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_m_HH
LogY=0
# RatioPlot=1
# RatioPlot1=1
# RatioPlot2=1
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
LegendXPos=0.55
LegendYPos=0.71
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/corr.*
LogY=0
END PLOT

BEGIN TEXT /MY_HHBBTT_ANALYSIS/* logo
PlotText=\\fontsize{14pt}{14pt}\\selectfont {\\bfseries \\itshape ATLAS} \\fontsize{12pt}{12pt}\\selectfont Internal \n \\fontsize{10pt}{10pt}\\selectfont $\sqrt{s}$ = 13 TeV, 139 fb$^{-1}$
XPos=0.63
YPos=0.81
# FontSize=14
END TEXT
