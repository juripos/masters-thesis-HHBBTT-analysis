theApp.EvtMax = -1

import AthenaPoolCnvSvc.ReadAthenaPool
svcMgr.EventSelector.InputCollections = ['/eos/user/j/jpospiec/events/mc15_13TeV.602744.PhPy8EG_PDF4LHC15_HHbbttHadHad_HEFT_cgghh0p5.evgen.EVNT.e8276/EVNT.35433682._000001.pool.root.1',
                                         '/eos/user/j/jpospiec/events/mc15_13TeV.602744.PhPy8EG_PDF4LHC15_HHbbttHadHad_HEFT_cgghh0p5.evgen.EVNT.e8276/EVNT.35433682._000002.pool.root.1']

from AthenaCommon.AlgSequence import AlgSequence
job = AlgSequence()

from xAODEventInfoCnv.xAODEventInfoCnvConf import xAODMaker__EventInfoCnvAlg
job += xAODMaker__EventInfoCnvAlg()

from Rivet_i.Rivet_iConf import Rivet_i
rivet = Rivet_i()
import os
rivet.AnalysisPath = os.environ['PWD']

# # Get today's date
# from datetime import datetime
# today = datetime.today()
# # Format the date as a string
# date_string = today.strftime("%Y-%m-%d")  # Format: 'YYYY-MM-DD'

rivet.Analyses += [ 'MY_TRUEHH_ANALYSIS:INVISIBLES=TRUE:MUONS=TRUE' ]
rivet.RunName = ''
rivet.HistoFile = 'MyOutput_TRUEHH_602744.yoda.gz'  # could include: 'rivet-output/' and '+date_string+'
# rivet.CrossSection = 1.0  # braucht es irgendwie damit das richtige raus kommt
# rivet.IgnoreBeamCheck = True
# rivet.SkipWeights = True
job += rivet
