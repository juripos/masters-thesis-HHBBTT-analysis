theApp.EvtMax = 200  # says how many events to analyse (NOT the number of the last event to analyze)
_test = True

# svcMgr.EventSelector.SkipEventRanges = "1-9000"  # "1-1000,2001-10000"
# svcMgr.EventSelector.SkipEventSequence = [6,9]  # skippes event 6 and 9
# svcMgr.EventSelector.SkipEvents = 2  # skippes the first two events
# theApp.EvtMax = 2

import AthenaPoolCnvSvc.ReadAthenaPool
# LxPlus: '/eos/user/j/jpospiec'
# NEMO2: '/home/fr/fr_jp342'
svcMgr.EventSelector.InputCollections = [ '/home/fr/fr_jp342/events/mc15_13TeV.602744.PhPy8EG_PDF4LHC15_HHbbttHadHad_HEFT_cgghh0p5.evgen.EVNT.e8276/EVNT.35433682._000001.pool.root.1'
                                         ]
# svcMgr.EventSelector.SkipEventRanges = "1-600,901-1200"  # "1-1000,2001-10000"
svcMgr.EventSelector.SkipEvents = 400

from AthenaCommon.AlgSequence import AlgSequence
job = AlgSequence()

from xAODEventInfoCnv.xAODEventInfoCnvConf import xAODMaker__EventInfoCnvAlg
job += xAODMaker__EventInfoCnvAlg()

from Rivet_i.Rivet_iConf import Rivet_i
rivet = Rivet_i()
import os
rivet.AnalysisPath = os.environ['PWD']

analysis_cuts = "FALSE"
analysis_name = 'MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE:MUONS=TRUE:TRUEBH=TRUE:ANALYSISCUTS='+analysis_cuts+':REWEIGHTING=0:IDNR=6027451'
if _test:
    analysis_name += '_test'
rivet.Analyses += [ analysis_name ]
rivet.RunName = ''
output_name = 'MyOutput_HHBBTT_602744_cgghh0p5_'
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
