import os,sys
from pathlib import Path
sys.path.insert(0,str(Path('../70-acces-marquage').resolve()))
import projection as h
h.root=h.root.resolve()
os.chdir(sys.argv[1])
h.trial(sys.argv[1])
