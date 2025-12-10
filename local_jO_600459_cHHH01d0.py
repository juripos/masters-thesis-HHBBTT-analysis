theApp.EvtMax = -1
_test = False

import AthenaPoolCnvSvc.ReadAthenaPool
import subprocess
# LxPlus: '/home/fr/fr_jp342'
# NEMO2: '/eos/user/j/jpospiec'
svcMgr.EventSelector.InputCollections = ['/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441139._000042.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441139._000012.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441139._000013.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441139._000020.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441139._000024.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441139._000027.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441521._000007.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441521._000030.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441521._000047.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441521._000049.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441521._000064.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441521._000069.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441837._000004.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441837._000016.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441837._000023.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441837._000050.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441837._000056.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441837._000066.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441837._000075.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441837._000088.pool.root.1','/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441837._000091.pool.root.1',
                                         '/home/fr/fr_jp342/events/mc15_13TeV.600459.PhPy8EG_PDF4LHC15_HHbbttHadHad_cHHH01d0.evgen.EVNT.e8273/EVNT.23441521._000070.pool.root.1']

from AthenaCommon.AlgSequence import AlgSequence
job = AlgSequence()

from xAODEventInfoCnv.xAODEventInfoCnvConf import xAODMaker__EventInfoCnvAlg
job += xAODMaker__EventInfoCnvAlg()

from Rivet_i.Rivet_iConf import Rivet_i
rivet = Rivet_i()
import os
rivet.AnalysisPath = os.environ['PWD']

# MY_HHBBTT_ANALYSIS:INVISIBLES=$INVISIBLES:MUONS=$MUONS:TRUEBH=$TRUEBH:ANALYSISCUTS=$ANALYSISCUTS:REWEIGHTING=$REWEIGHTING:REWEIGHTINGVARS=$REWEIGHTINGVARS:IDNR=${id%%_*}
analysis_cuts = "FALSE"
reweightingVars = ""
rvvinput = ':REWEIGHTINGVARS='+reweightingVars if reweightingVars else ''
analysis_name = 'MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE:MUONS=TRUE:TRUEBH=TRUE:ANALYSISCUTS='+analysis_cuts+rvvinput+':IDNR=600459'
if _test:
    analysis_name += '_test'
rivet.Analyses += [ analysis_name ]
rivet.RunName = ''
output_name = 'MyOutput_HHBBTT_600459_cHHH01d0_'
output_name += "T" if  (analysis_name.find("INVISIBLES=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("MUONS=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("TRUEBH=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("ANALYSISCUTS=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
if _test:
    output_name += "_test.yoda.gz"
elif reweightingVars:
    output_name += "__customRwBins.yoda.gz"
else:
    output_name += "_14TeVvalidation.yoda.gz"
# subprocess.run(["cp", output_name, output_name+".last"])
rivet.HistoFile = output_name
# rivet.CrossSection = 1.0  # ?
# rivet.IgnoreBeamCheck = True
# rivet.SkipWeights = True
job += rivet
