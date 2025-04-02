theApp.EvtMax = -1

import AthenaPoolCnvSvc.ReadAthenaPool
svcMgr.EventSelector.InputCollections = ['',
                                         '']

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

rivet.Analyses += [ 'MY_HHBBTT_ANALYSIS:INVISIBLES=TRUE' ]
rivet.RunName = ''
rivet.HistoFile = 'rivet-output/MyOutput_HHBBTT_6027_c.yoda.gz'  # could include: 'rivet-output/' and '+date_string+'
# rivet.CrossSection = 1.0  # braucht es irgendwie damit das richtige raus kommt
# rivet.IgnoreBeamCheck = True
# rivet.SkipWeights = True
job += rivet
