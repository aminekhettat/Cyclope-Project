"""Reprend les charges H158 à cuivre caméra inchangé et plans H159."""
import sys
sys.path.insert(0,'../158-retours')
import charges as c
from functools import lru_cache
from pathlib import Path
src=Path('../158-retours')
@lru_cache(None)
def matrix(net,rev,fine):
 path=Path('.') if net in ('GND','V33') else src
 num=159 if path!=src else (157 if net=='DOVDD' else 156)
 files=sorted(path.glob(f'{num}-{net}-*.csv'))
 assert len(files)==2
 vals=c.read(files[0 if fine else 1])
 return {r['Port']:{k['Port']:float(r[k['Port']])/1000 for k in vals} for r in vals}
c.matrix=matrix
