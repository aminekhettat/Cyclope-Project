"""Empreintes, positions et comparaison exacte des défauts à la référence."""
from inventaire import *
from collections import Counter,defaultdict
import hashlib,json,math
folder=Path('test-reports')
def loadj(n,key):
 return json.loads((folder/n/(key+'.json')).read_text())
def sig(j):
 return Counter((r['type'],r['severity'],r['description'],tuple(sorted(i['uuid'] for i in r['items']))) for r in j['violations'])
def conditions(board):
 return (board.GetCopperLayerCount(),board.GetDesignSettings().GetBoardThickness(),sorted((f.GetReference(),f.GetValue(),f.GetLayer(),f.GetOrientationDegrees(),f.m_Uuid.AsString(),f.GetFPIDAsString(),tuple(sorted((p.GetNumber(),p.GetNetname()) for p in f.Pads()))) for f in board.GetFootprints()),sorted((xy(t.GetStart()),xy(t.GetEnd())) for t in board.GetDrawings() if t.GetLayer()==k.Edge_Cuts),sorted((z.m_Uuid.AsString(),z.GetIsRuleArea(),z.GetNetname()) for z in board.Zones()))
def locations(board):
 return {f.GetReference():tuple(xy(f.GetPosition())) for f in board.GetFootprints()}
def stats(board):
 lengths=defaultdict(float);vias=Counter()
 for net,l,x,y,u,v,*_ in traces(board):
  if l=='via':vias[net]+=1
  else:lengths[net]+=math.hypot(u-x,v-y)
 return lengths,vias
base=conditions(b)
assert base[:2]==(4,1000000) and len(base[2])==166
anchor=locations(b)
ref=sig(loadj('H227','reference'))
assert ref==sig(json.loads((src.parent/'reference.json').read_text())) and sum(ref.values())==96
q,v=stats(b)
assert sum(v.values())==318
rows=[];details=[];changes=[]
for n in ('H227','A','B','C','D'):
 path=src/'Cyclope.kicad_pcb' if n=='H227' else Path(n+'.kicad_pcb')
 board=k.LoadBoard(str(path))
 assert conditions(board)==base
 loc=locations(board)
 moved={p for p in loc if anchor[p]!=loc[p]}
 groups={'A':{'L1','C7'},'B':{'C17','C18'},'C':{'TP7'}}
 assert moved==set().union(*(s for k0,s in groups.items() if n in (k0,'D')))
 for p in sorted(moved):changes.append([n,p,*anchor[p],*loc[p],math.dist(anchor[p],loc[p])])
 length,via=stats(board)
 for net in sorted(set(q)|set(length)):
  if abs(length[net]-q[net])>1e-6 or v[net]!=via[net]:details.append([n,net,q[net],length[net],length[net]-q[net],v[net],via[net]])
 drc=loadj(n,'reference');other=loadj(n,'experimental')
 e=sum(len(t['violations']) for t in loadj(n,'erc')['sheets'])
 assert not e and not any(j['unconnected_items'] or j['schematic_parity'] for j in (drc,other))
 assert sig(drc)==ref and not other['violations'],n
 rows.append([n,' '.join(sorted(moved)),sum(length.values()),sum(length.values())-sum(q.values()),sum(via.values()),len(drc['violations']),len(other['violations']),e,len(drc['unconnected_items']),len(drc['schematic_parity']),hashlib.sha256(path.read_bytes()).hexdigest()])
 print(rows[-1][:10],flush=True)
save('Cartes','Carte Deplaces Longueur_mm Ecart_mm Vias Reference Experimental ERC Ouverts Parite SHA256',rows)
save('Reseaux','Carte Net H227_mm Variante_mm Ecart_mm Vias_H227 Vias',details)
save('Mouvements','Carte Ref X_avant Y_avant X_apres Y_apres Deplacement_mm',changes)
