theApp.EvtMax = 20000

import AthenaPoolCnvSvc.ReadAthenaPool
import subprocess
# LxPlus: '/eos/user/j/jpospiec'
# NEMO2: '/home/fr/fr_jp342'
svcMgr.EventSelector.InputCollections = [ 'input_files' ]
svcMgr.EventSelector.SkipEvents = 0

from AthenaCommon.AlgSequence import AlgSequence
job = AlgSequence()

from xAODEventInfoCnv.xAODEventInfoCnvConf import xAODMaker__EventInfoCnvAlg
job += xAODMaker__EventInfoCnvAlg()

from Rivet_i.Rivet_iConf import Rivet_i
rivet = Rivet_i()
import os
rivet.AnalysisPath = os.environ['PWD']

analysis_name = 'MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE:MUONS=TRUE:TRUEBH=TRUE:ANALYSISCUTS=FALSE:REWEIGHTING=0:IDNR=IDENTIFYERNR'
rivet.Analyses += [ analysis_name ]
rivet.RunName = ''
output_name = '/work/classic/fr_jp342-event_generation/athena_run/IDENTIFYERNR/MyOutput_HHBBTT_MCGen_14TeV_IDENTIFYERNR_'+str(svcMgr.EventSelector.SkipEvents)+'_'
output_name += "T" if  (analysis_name.find("INVISIBLES=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("MUONS=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("TRUEBH=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("ANALYSISCUTS=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += ".yoda.gz"  # (str(theApp.EvtMax) + ".yoda.gz")
# subprocess.run(["cp", output_name, output_name+".last"])
rivet.HistoFile = output_name
# rivet.CrossSection = 1.0  # ?
# rivet.IgnoreBeamCheck = True
# rivet.SkipWeights = True
job += rivet
