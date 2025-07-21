theApp.EvtMax = -1
_test = True

import AthenaPoolCnvSvc.ReadAthenaPool
import subprocess
# LxPlus: '/home/fr/fr_jp342'
# NEMO2: '/eos/user/j/jpospiec'
svcMgr.EventSelector.InputCollections = ['/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evgen1.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evgen2.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evgen3.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evgen4.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evgen5.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evgen6.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evgen7.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evgen8.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evgen9.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evge10.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evge11.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evge12.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evge13.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evge14.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evge15.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evge16.root',
                                         '/home/fr/fr_jp342/generation/hh_mc_gghh/MCGeneration/2/evge17.root',
                                         ]

from AthenaCommon.AlgSequence import AlgSequence
job = AlgSequence()

from xAODEventInfoCnv.xAODEventInfoCnvConf import xAODMaker__EventInfoCnvAlg
job += xAODMaker__EventInfoCnvAlg()

from Rivet_i.Rivet_iConf import Rivet_i
rivet = Rivet_i()
import os
rivet.AnalysisPath = os.environ['PWD']

analysis_name = 'MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE:MUONS=TRUE:TRUEBH=TRUE:REWEIGHTING=0:IDNR=6027481'
if _test:
    analysis_name += '_test'
rivet.Analyses += [ analysis_name ]
rivet.RunName = ''
output_name = 'MyOutput_HHBBTT_MCGen_'
output_name += "T" if  (analysis_name.find("INVISIBLES=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("MUONS=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
output_name += "T" if  (analysis_name.find("TRUEBH=TRUE") != -1) else "F"  # .find() returns -1 if the pattern was not found
if _test:
    output_name += "_test.yoda.gz"
else:
    output_name += (str(theApp.EvtMax) + ".yoda.gz")
subprocess.run(["cp", output_name, output_name+".last"])
rivet.HistoFile = output_name
# rivet.CrossSection = 1.0  # ?
# rivet.IgnoreBeamCheck = True
# rivet.SkipWeights = True
job += rivet
