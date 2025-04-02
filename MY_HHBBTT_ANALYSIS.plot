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

BEGIN PLOT /MY_HHBBTT_ANALYSIS/m*
LegendAlign=l
LegendAnchor=upper left
LegendXPos=0.0
LegendYPos=0.97
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/m_tautau
Title=Ditau invariant mass spectrum ($\rightarrow m_H$)
# XMinorTickMarks=0
XLabel=$m_{\tau\tau}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{\tau\tau}$ [fb / GeV]
# LegendAnchor=upper left
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/m_bb
Title=Dib-jet invariant mass spectrum ($\rightarrow m_H$)
XLabel=$m_{bb}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{\tau\tau}$ [fb / GeV]
# LegendAnchor=upper left
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/m_HH
Title=Dihiggs invariant mass spectrum
XLabel=$m_{HH}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{HH}$ [fb / GeV]
# LegendAnchor=upper left
END PLOT

BEGIN TEXT /MY_HHBBTT_ANALYSIS/* logo
PlotText=\\fontsize{14pt}{14pt}\\selectfont {\\bfseries \\itshape ATLAS} \\fontsize{12pt}{12pt}\\selectfont Preliminary \n \\fontsize{10pt}{10pt}\\selectfont $\sqrt{s}$ = 13 TeV, 139 fb$^{-1}$
XPos=0.57
YPos=0.81
# FontSize=14
END TEXT

