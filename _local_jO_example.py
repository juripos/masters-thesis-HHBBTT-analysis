theApp.EvtMax = -1  # -1 = all events in input file will be processed

import AthenaPoolCnvSvc.ReadAthenaPool  # enable reading files in AthenaPOOL format
svcMgr.EventSelector.InputCollections = [ '/eos/atlas/atlascerngroupdisk/phys-gener/examples/rivet/EVNT.root' ]  # specifies the input file as EVNT.root, which contains the generated events to process

from AthenaCommon.AlgSequence import AlgSequence  # Defines the sequence of algorithms to be executed during the job
job = AlgSequence()  # AlgSequence() creates a list-like container to which algorithms are added.

from xAODEventInfoCnv.xAODEventInfoCnvConf import xAODMaker__EventInfoCnvAlg
job += xAODMaker__EventInfoCnvAlg()  # Adds the xAODMaker__EventInfoCnvAlg algorithm to the job sequence.
                                     # Converts event information from the input format to the xAOD format for use in subsequent steps.

from Rivet_i.Rivet_iConf import Rivet_i
rivet = Rivet_i()
import os
rivet.AnalysisPath = os.environ['PWD']  # Sets the analysis path to the current working directory

rivet.Analyses += [ 'MC_JETS' ]  # MC_JETS is one of the predefined rivet analysis
# rivet.Analyses += [ 'ATLAS_2019_I1724098:MODE=TW' ]  # other example
rivet.RunName = ''
rivet.HistoFile = 'MyOutput.yoda.gz'
rivet.CrossSection = 1.0
#rivet.IgnoreBeamCheck = True
#rivet.SkipWeights = True
job += rivet
