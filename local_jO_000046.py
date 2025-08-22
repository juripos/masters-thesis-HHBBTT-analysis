theApp.EvtMax = -1
_test = False

import AthenaPoolCnvSvc.ReadAthenaPool
import subprocess
# LxPlus: '/eos/user/j/jpospiec'
# NEMO2: '/home/fr/fr_jp342'
svcMgr.EventSelector.InputCollections = [ '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_001.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_002.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_003.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_004.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_005.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_006.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_007.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_010.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_011.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_012.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_013.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_014.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_015.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_016.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_017.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_018.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_019.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_020.root',
                                          '/work/classic/fr_jp342-shared_fr_jp342_fr_yw1020/14TeV/hh_mc_gghh/events/000046/evgen_cgghhm0p5_021.root',
                                         ]
# svcMgr.EventSelector.SkipEventRanges = "1-600,901-1200"  # "1-1000,2001-10000"

from AthenaCommon.AlgSequence import AlgSequence
job = AlgSequence()

from xAODEventInfoCnv.xAODEventInfoCnvConf import xAODMaker__EventInfoCnvAlg
job += xAODMaker__EventInfoCnvAlg()

from Rivet_i.Rivet_iConf import Rivet_i
rivet = Rivet_i()
import os
rivet.AnalysisPath = os.environ['PWD']

analysis_name = 'MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE:MUONS=TRUE:TRUEBH=TRUE:ANALYSISCUTS=FALSE:REWEIGHTING=0:IDNR=000046'
if _test:
    analysis_name += '_test'
rivet.Analyses += [ analysis_name ]
rivet.RunName = ''
output_name = 'MyOutput_HHBBTT_MCGen_14TeV_cgghhm0p5_'
output_name += "T" if  (analysis_name.find("INVISIBLES=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("MUONS=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("TRUEBH=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("ANALYSISCUTS=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
if _test:
    output_name += "_test.yoda.gz"
else:
    output_name += ".yoda.gz"  # (str(theApp.EvtMax) + ".yoda.gz")
# subprocess.run(["cp", output_name, output_name+".last"])
rivet.HistoFile = output_name
# rivet.CrossSection = 1.0  # ?
# rivet.IgnoreBeamCheck = True
# rivet.SkipWeights = True
job += rivet
