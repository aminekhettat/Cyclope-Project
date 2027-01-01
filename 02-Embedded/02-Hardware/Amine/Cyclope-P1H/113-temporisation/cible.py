"""Rejeu ouvert avec résistance 100 kΩ, fuite 2 µA et six situations supplémentaires."""
from pathlib import Path
import banc
def modes():
 d=banc.modes()
 p=[(5.05,5.051)]
 rel=[(38,93)]
 d.update({
 'premier_long':([(5.05,37.9),(38.1,70.1)],rel,[]),
 'coince_31ms':(p+[(7,105)],rel,[]),
 'coince_1ms':(p+[(37,105)],rel,[]),
 'trou_long':(p+[(38.1,48.1),(48.2,58.2),(58.3,68.3)],rel,[]),
 'recul_12':(p+[(38.1,70.1)],[(38,48),(50,93)],[]),
 'perte_12_active':(p+[(38.1,70.1)],[(38,67),(68,93)],[])})
 return d
def cases():
 for i,(name,c) in enumerate(banc.product(modes(),(0,1))):
  yield dict(i=i,mode=name,ct='ouvert_100k',coin=c,td_ms=(12,28)[c])
def build():
 s=Path('banc.py').read_text()
 s=s[s.index('def chrono'):s.index("if __name__")]
 s=s.replace('inverseH113','cibleH113').replace('(9900,10100)','(99000,101000)').replace("f'R{i} v{i} k{i}", "f'Ileak{i} k{i} 0 2u',f'R{i} v{i} k{i}")
 ns=dict(vars(banc),cases=cases,modes=modes)
 exec(s,ns)
 ns['build'](True)
if __name__=='__main__':build()
