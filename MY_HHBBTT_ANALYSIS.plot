# Plotting must be done with AthGeneration 23.6.48 which contains rivet 4.1.0
# the magic values 1.0 1.1 can be used to let mpl autoscale the ratioPlot yaxis, if logarithimc
# RatioPlotYMin=1.0
# RatioPlotYMax=1.1

BEGIN PLOT /MY_HHBBTT_ANALYSIS/Taus
XMajorTicksAngle=45
LogY=1
YMin=10000
YLabel=Events
# YMax=27500
LegendAlign=l
LegendAnchor=upper left
LegendXPos=0.0
LegendYPos=0.7
BottomMargin=3
RatioPlotYMin=0
RatioPlotYMax=1.8
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/Bjets
XMajorTicksAngle=45
LogY=1
YMin=10000
YLabel=Events
# YMax=27500
LegendAlign=l
LegendAnchor=upper left
LegendXPos=0.0
LegendYPos=0.7
BottomMargin=3
RatioPlotYMin=0
RatioPlotYMax=1.8
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/.*m_.*
LegendAlign=l
LegendAnchor=upper left
LegendXPos=0.0
LegendYPos=0.97
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_.*
LegendAlign=l
LegendAnchor=upper left
LegendXPos=0.0
LegendYPos=0.97
LogY=0

# AxisLabelSize=12
# XTickSize=10
# YTickSize=10
# TitleSize=9
# LegendFontSize=12


YLabelSep=-0.12
IncludeOverflows=1
OverflowWidthFrac=0.04
UnderflowWidthFrac=0.04
OverflowLabelColor=none
UnderflowLabelColor=none
GofLegend=1
GofType=naiveChi2
# the magic values Min=1.0 & Max=1.1 lets mpl autoscale the ratioPlot yaxis, if logarithimc
RatioPlotYMin=1
RatioPlotYMax=1.1
RatioPlotLogY=0
# RatioPanelDrawOnly=histo1 histo2
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_.*
LogY=1
# XMin=0
# UnderflowWidthFrac=0.001
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_m_tautau
# Title="Ditau invariant mass spectrum ($m_H$)"
# XMinorTickMarks=0
XLabel=$m_{\tau\tau}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{\tau\tau}$ [events/GeV]
RatioPlotYMax=1.1
RatioPlotYMin=0.9
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_m_bb
# Title=Dibjet invariant mass spectrum ($m_H$)
XLabel=$m_{bb}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}m_{bb}$ [events/GeV]
LogY=0
RatioPlotYMax=1.1
RatioPlotYMin=0.9
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_m_HH
# Title=Di-Higgs invariant mass spectrum
XLabel=$m_{HH}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{HH}$ [events/GeV]
LegendXPos=0.54
LegendYPos=0.70
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
# RatioPlot=1
# RatioPanel2=1
YLabelSep=-0.12
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_m_HH_normal
# Title=Di-Higgs invariant mass spectrum (equidistant bins)
XLabel=$m_{HH}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{HH}$ [events/GeV]
LegendXPos=0.54
LegendYPos=0.70
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
# RatioPlot=1
# RatioPlot1=1
# RatioPlot1YMin=0
# RatioPlot1YMax=10
# RatioPlot1LogY=1
# RatioPlotYMin=0
# RatioPlotYMax=10
# RatioPlotLogY=1
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_m_HH_3Dbinning
# Title=Di-Higgs invariant mass spectrum
XLabel=$m_{HH}$ [GeV]
LogY=0
YLabel=$\text{d}\sigma/\text{d}m_{HH}$ [events/GeV]
LegendXPos=0.54
LegendYPos=0.70
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.0
YLabelSep=-0.12
# XMax=2000
# XMin=250
# YMax=950
# YMin=0
RatioPlotYMin=0.97
RatioPlotYMax=1.195
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_m_HH_highHTCut
# Title=Di-Higgs invariant mass spectrum
XLabel=$m_{HH}$ [GeV]
LogY=1
YLabel=$\text{d}\sigma/\text{d}m_{HH}$ [events/GeV]
LegendXPos=0.54
LegendYPos=0.70
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
YLabelSep=-0.12
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_n_Jet.*
# Title=Jet multiplicity
XLabel=$N_\text{jet}$
#Number of jets
YLabel=$\text{d}\sigma/\text{d}N_\text{jet}$ [events]
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_n_Jet_3
# Title=Jet multiplicity
XLabel=$N_\text{jet}$
#Number of jets
YLabel=$\text{d}\sigma/\text{d}N_\text{jet}$ [events]
LegendXPos=0.0
LegendYPos=0.97
UnderflowWidthFrac=0.06
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_n_Jet_normal
# Title=Jet multiplicity
XLabel=$N_\text{jet}$
#Number of jets
YLabel=$\text{d}\sigma/\text{d}N_\text{jet}$ [events]
LegendXPos=0.54
LegendYPos=0.70
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_dR_tautau
# Title=Angular distance $\Delta R_{\tau\tau}$
XLabel=$\Delta R_{\tau\tau}$
YLabel=$\text{d}\sigma/\text{d}\Delta R_{\tau\tau}$ [events]
LegendXPos=0.54
LegendYPos=0.70
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_dR_bb
# Title=Angular distance $\Delta R_{bb}$
XLabel=$\Delta R_{bb}$
YLabel=$\text{d}\sigma/\text{d}\Delta R_{bb}$ [events]
LegendXPos=0.54
LegendYPos=0.70
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_MET
# Title=Missing transverse momentum
XLabel=$E_\text{T}^\text{miss}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}E_\text{T}^\text{miss}$ [events / GeV]
LegendAnchor=lower left
LegendXPos=0.0
LegendYPos=0.01
LogY=1
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_HT_Jets
# Title=Scalar sum of jet-$p_\text{T}$
#  > 30 GeV
XLabel=$H_\text{T}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}H_\text{T}$ [events / GeV]
LogY=1
LegendAnchor=lower left
LegendXPos=0.0
LegendYPos=0.01
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_HT_Jets_4Dbinning
# Title=Scalar sum of jet-$p_\text{T}$
#  > 30 GeV
XLabel=$H_\text{T}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}H_\text{T}$ [events / GeV]
LogY=1
LegendAnchor=lower left
LegendXPos=0.0
LegendYPos=0.01
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_H.*
LegendXPos=0.05
LegendYPos=0.58
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_H_lead
# Title=Transverse momentum of the leading Higgs Boson
XLabel=$p_{\text{T},H}^\text{lead}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}p_{\text{T},H}$ [events/GeV]
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
BottomMargin=1.2
YLabelSep=-0.13
LegendAnchor=lower left
LegendXPos=0.0
LegendYPos=0.01
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_H_sublead
# Title=Transverse momentum of the sub-leading Higgs Boson
XLabel=$p_{\text{T},H}^\text{sub-lead}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}p_{\text{T},H}$ [events/GeV]
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
BottomMargin=1.2
YLabelSep=-0.13
LegendAnchor=lower left
LegendXPos=0.0
LegendYPos=0.01
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_HH.*
# Title=Transverse momentum of the Di-Higgs system
XLabel=$p_{\text{T},HH}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}p_{\text{T},HH}$ [events/GeV]
LegendXPos=0.22
LegendYPos=0.97
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_HH_normal
# Title=Transverse momentum of the Di-Higgs system (equidistant bins)
LegendAnchor=lower left
LegendXPos=0.0
LegendYPos=0.01
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_HH_3
# Title=Transverse momentum of the Di-Higgs system (equidistant bins)
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
LegendAnchor=lower left
LegendXPos=0.0
LegendYPos=0.01
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_HH_highHTCut
# Title=Transverse momentum of the Di-Higgs system
XLabel=$p_{\text{T},HH}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}p_{\text{T},HH}$ [events/GeV]
LegendXPos=0.22
LegendYPos=0.50
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_Jet.*
LegendXPos=0.1
LegendYPos=0.58
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_Jet_lead
# Title=Leading jet transverse momentum
XLabel=$p_\text{T, jet}^\text{lead}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}p_\text{T, jet}$ [events/GeV]
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
BottomMargin=1.2
YLabelSep=-0.13
LegendAnchor=lower left
LegendXPos=0.0
LegendYPos=0.01
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_pT_Jet_sublead
# Title=Sub-leading jet transverse momentum
XLabel=$p_\text{T, jet}^\text{sub-lead}$ [GeV]
YLabel=$\text{d}\sigma/\text{d}p_\text{T, jet}$ [events/GeV]
LegendXPos=0.0
LegendYPos=0.58
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
BottomMargin=1.2
YLabelSep=-0.13
LegendAnchor=lower left
LegendXPos=0.0
LegendYPos=0.01
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_cos_theta_star
# Title=Di-Higgs decay orientation
# # Title=Orientation of the Di-Higgs decay
XLabel=$|cos(\theta^*)|$
YLabel=$\text{d}\sigma/\text{d}|\cos(\theta^*)|$ [events]
LeftMargin=1.2
# YMax=1200000
YMin=0
IncludeOverflows=0
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_cos_theta_star_highHTCut
XLabel=$|cos(\theta^*)|$
YLabel=$\text{d}\sigma/\text{d}|\cos(\theta^*)|$ [events]
LeftMargin=1.2
LogY=1
# YMin=0
IncludeOverflows=0
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_dR_HH
# Title=Angular distance $\Delta R_{HH}$
XLabel=$\Delta R_{HH}$
YLabel=$\text{d}\sigma/\text{d}\Delta R_{HH}$ [events]
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_dR_b1tau1
# Title=Angular distance of leading $b$ and $\tau$
XLabel=$\Delta R({b_\text{lead},\tau_\text{lead}})$
YLabel=$\text{d}\sigma/\text{d}\Delta R$ [events]
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_dR_b2tau2
# Title=Angular distance of sub-leading $b$ and $\tau$
XLabel=$\Delta R({b_\text{sub-lead},\tau_\text{sub-lead}})$
YLabel=$\text{d}\sigma/\text{d}\Delta R$ [events]
UnderflowWidthFrac=0.0
OverflowWidthFrac=0.06
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_eta_HH
# Title=Pseudorapidity of the Di-Higgs system
XLabel=$\eta_{HH}$
YLabel=$\text{d}\sigma/\text{d}\eta_{HH}$ [events]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_eta_Hbb
# Title=Pseudorapidity of the $H\to bb$ system
XLabel=$\eta_{H}^{bb}$
YLabel=$\text{d}\sigma/\text{d}\eta_{H}^{bb}$ [events]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/e_eta_Htautau
# Title=Pseudorapidity of the $H\to \tau\tau$ system
XLabel=$\eta_{H}^{\tau\tau}$
YLabel=$\text{d}\sigma/\text{d}\eta_{H}^{\tau\tau}$ [events]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/corr.*
LogY=0
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/corr_pTHH_NJet
# Title=Correlation of $p_{\text{T},HH}$ and $N_\mathrm{jet}$
XLabel=$p_{\text{T},HH}$ [GeV]
YLabel=Number of Jets
XMin=0
XMax=400
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/corr_mHH_pTHH
# Title=Correlation of $m_{HH}$ and $p_{\text{T},HH}$
XLabel=$m_{HH}$ [GeV]
YLabel=$p_{\text{T},HH}$ [GeV]
XMin=0
XMax=1600
YMin=0
YMax=400
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/corr_mHH_NJet
# Title=Correlation of $m_{HH}$ and $N_\mathrm{jet}$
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
ZLabel=Pearson correlation coefficient
BottomMargin=2.2
LeftMargin=1.55
RightMargin=0.985
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights1D
# Title=Event weights
XLabel=Event weights
YLabel=Number of events
LogY=1
XMajorTicksAngle=45
XCustomMajorTicks=-40000	alibi1	0	label2	40000	label3
BottomMargin=1.7
XLabelSep=-0.44
LegendXPos=0.54
LegendYPos=0.70
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights_280_30_0p125
# Title=Event weights in bin 280 30 0p125
XLabel=Event weights
YLabel=Number of events
LogY=1
XMajorTicksAngle=45
XCustomMajorTicks=-40000	alibi1	0	label2	40000	label3
BottomMargin=1.4
XLabelSep=-0.34
LegendXPos=0.60
LegendYPos=0.70
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights_0p0_0p25
# Title=2D slice for $0\leq|cos(\theta^*)|<0.25$: Reweighting factors
LogY=1
LogX=1
LogZ=1
ZMin=1
ZMax=1200
XMin=250.
XMax=5000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights_0p25_0p5
# Title=2D slice for $0.25\leq|cos(\theta^*)|<0.5$: Reweighting factors
LogY=1
LogX=1
LogZ=1
ZMin=1
ZMax=1200
XMin=250.
XMax=5000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights_0p5_0p75
# Title=2D slice for $0.5\leq|cos(\theta^*)|<0.75$: Reweighting factors
LogY=1
LogX=1
LogZ=1
ZMin=1
ZMax=1200
XMin=250.
XMax=5000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights_0p75_1p0
# Title=2D slice for $0.75\leq|cos(\theta^*)|\leq 1.0$: Reweighting factors
LogY=1
LogX=1
LogZ=1
ZMin=1
ZMax=1200
XMin=250.
XMax=5000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights_rel_errors_0p0_0p25
# Title=2D slice for $0\leq|cos(\theta^*)|<0.25$: Relative errors on reweighting factors
LogY=1
LogX=1
LogZ=1
ZMin=0.01
ZMax=0.05
XMin=250.
XMax=5000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights_rel_errors_0p25_0p5
# Title=2D slice for $0.25\leq|cos(\theta^*)|<0.5$: Relative errors on reweighting factors
LogY=1
LogX=1
LogZ=1
ZMin=0.01
ZMax=0.05
XMin=250.
XMax=5000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights_rel_errors_0p5_0p75
# Title=2D slice for $0.5\leq|cos(\theta^*)|<0.75$: Relative errors on reweighting factors
LogY=1
LogX=1
LogZ=1
ZMin=0.01
ZMax=0.05
XMin=250.
XMax=5000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/weights_rel_errors_0p75_1p0
# Title=2D slice for $0.75\leq|cos(\theta^*)|\leq 1.0$: Relative errors on reweighting factors
LogY=1
LogX=1
LogZ=1
ZMin=0.01
ZMax=0.05
XMin=250.
XMax=5000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/number_of_entries.*
# Title=2D slice for $...$: Number of entries in each bin
LogY=1
LogX=1
LogZ=1
ZMin=0.8
ZMax=8000
# ZMin=200
# ZMax=200000
XMin=250.
XMax=2000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/number_of_entries_0p0_0p25
# Title=2D slice for $0\leq|cos(\theta^*)|<0.25$: Number of entries in each bin
LogY=1
LogX=1
LogZ=1
ZMin=0.8
ZMax=8000
# ZMin=200
# ZMax=200000
XMin=250.
XMax=2000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/number_of_entries_0p25_0p5
# Title=2D slice for $0.25\leq|cos(\theta^*)|<0.5$: Number of entries in each bin
LogY=1
LogX=1
LogZ=1
ZMin=0.8
ZMax=8000
# ZMin=200
# ZMax=200000
XMin=250.
XMax=2000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/number_of_entries_0p5_0p75
# Title=2D slice for $0.5\leq|cos(\theta^*)|<0.75$: Number of entries in each bin
LogY=1
LogX=1
LogZ=1
ZMin=0.8
ZMax=8000
# ZMin=200
# ZMax=200000
XMin=250.
XMax=2000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN PLOT /MY_HHBBTT_ANALYSIS/number_of_entries_0p75_1p0
# Title=2D slice for $0.75\leq|cos(\theta^*)|\leq 1.0$: Number of entries in each bin
LogY=1
LogX=1
LogZ=1
ZMin=0.8
ZMax=8000
# ZMin=200
# ZMax=200000
XMin=250.
XMax=2000.
YMin=1.
YMax=4000.
YLabel=$p_{\text{T},HH}$ [GeV]
XLabel=$m_{HH}$ [GeV]
END PLOT

BEGIN TEXT /MY_HHBBTT_ANALYSIS/* logo
PlotText=Simulation
XPos=0.63
YPos=0.85
FontSize=17
END TEXT

BEGIN TEXT /MY_HHBBTT_ANALYSIS/* logo1
PlotText=$\sqrt{s}$ = 14 TeV, 3 ab$^{-1}$
XPos=0.63
YPos=0.77
FontSize=11
END TEXT
