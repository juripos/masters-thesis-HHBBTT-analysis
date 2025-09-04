import yoda
import numpy as np

fnames = {"000044": "MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz"}
fnames["000045"] = "MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz"
executable_python_scripts = []
# aos = yoda.read(fname).items()
aos = {"000044": yoda.read(name_000044, patterns=".*_r3D__m_HH__pT_HH__cos_theta_star.*")}
print(aos)
print(type(aos))
print(aos['/MY_HHBBTT_ANALYSIS:ANALYSISCUTS=FALSE:IDNR=000044:INVISIBLES=TRUE:MUONS=TRUE:REWEIGHTING=0:TRUEBH=TRUE/_r3D__m_HH__pT_HH__cos_theta_star'].bins())
