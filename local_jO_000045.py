theApp.EvtMax = -1

import AthenaPoolCnvSvc.ReadAthenaPool
# LxPlus: '/eos/user/j/jpospiec'
# NEMO2: '/home/fr/fr_jp342'
svcMgr.EventSelector.InputCollections = [ '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_001.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_002.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_003.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_004.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_005.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_006.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_007.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_010.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_011.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_012.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_013.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_014.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_015.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_016.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_017.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_018.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_019.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_020.root',
                                          '/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/events/000045/evgen_cgghh1p0_021.root',
                                         ]
# svcMgr.EventSelector.SkipEventRanges = "1-600,901-1200"  # "1-1000,2001-10000"
svcMgr.EventSelector.SkipEvents = 0

from AthenaCommon.AlgSequence import AlgSequence
job = AlgSequence()

from xAODEventInfoCnv.xAODEventInfoCnvConf import xAODMaker__EventInfoCnvAlg
job += xAODMaker__EventInfoCnvAlg()

from Rivet_i.Rivet_iConf import Rivet_i
rivet = Rivet_i()
import os
rivet.AnalysisPath = os.environ['PWD']

analysis_name = 'MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE:MUONS=TRUE:TRUEBH=TRUE:ANALYSISCUTS=FALSE:REWEIGHTING=0:IDNR=000045'
rivet.Analyses += [ analysis_name ]
rivet.RunName = ''
output_name = 'MyOutput_HHBBTT_MCGen_14TeV_cgghh1p0_fullLocalGen_'
output_name += "T" if  (analysis_name.find("INVISIBLES=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("MUONS=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("TRUEBH=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("ANALYSISCUTS=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += ".yoda.gz"  # (str(theApp.EvtMax) + ".yoda.gz")
rivet.HistoFile = output_name
# rivet.CrossSection = 1.0  # ?
# rivet.IgnoreBeamCheck = True
# rivet.SkipWeights = True
job += rivet
