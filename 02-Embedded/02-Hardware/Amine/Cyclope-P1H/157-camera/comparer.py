"""Contrôle d'identité mécanique et comparaison des entrées électriques."""
from cuivre import *
from collections import defaultdict
src=Path('../156-distribution')
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def emit(p,head,lines):
 with open(p,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head.split());w.writerows(lines)
a,b=[k.LoadBoard(str(p/file)) for p in (src/'Angle',Path('Essai'))]
assert pins(a)==pins(b) and vias(a)==vias(b)
for f in (src/'Angle').rglob('*'):
 if f.is_file() and f.name!=file:assert f.read_bytes()==(Path('Essai')/f.relative_to(src/'Angle')).read_bytes()
def tracks(board):
 return {t.m_Uuid.AsString():(t.GetNetname(),t.GetLayer(),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth()) for t in board.GetTracks() if not isinstance(t,k.PCB_VIA)}
old,new=tracks(a),tracks(b)
assert old.keys()==new.keys()
edits=[key for key,v in old.items() if new[key]!=v]
assert len(edits)==106 and all(old[key][:-1]==new[key][:-1] and old[key][-1]<new[key][-1] for key in edits)
nets={old[key][0] for key in edits}
mass=[]
for n in sorted(nets):
 for i,(before,after) in enumerate(zip(copper(a,n)[0],copper(b,n)[0])):
  diff=after.area-before.area
  mass.append([n,a.GetLayerName(layers[i]),diff,diff*(.035 if i in (0,3) else .018)*8.96])
emit('Masse.csv','Net Couche Delta_mm2 Delta_mg',mass)
print('Gain de masse en mg',sum(x[-1] for x in mass))
ref={(r['Reseau'],r['Trajet']):float(r['R20_mOhm']) for r in read(src/'Convergence.csv')}
meas=defaultdict(list)
for path in Path('Calculs').glob('*.csv'):
 with path.open() as f:
  next(f)
  for r in csv.DictReader(f,delimiter=';'):meas[r['Reseau'],r['Trajet']].append((float(r['Pas_mm']),float(r['R_mOhm'])))
assert len(meas)==7
result=[];bank=Path('banc.cir').read_text()
for key,d in sorted(meas.items()):
 d.sort(reverse=True)
 assert [z[0] for z in d]==[.16,.08,.04]
 R=d[-1][1];delta=abs(1-d[-2][1]/R)
 assert delta<.01 and R<=ref[key]+.001
 result.append([*key,ref[key],R,100*delta,100*(1-R/ref[key]),(ref[key]-R)*.1*1.1965])
 if key[1]!='video':
  token=f'{ref[key]/1000:.9f}'.lstrip('0')
  assert bank.count(token)==1,token
  bank=bank.replace(token,f'{R/1000:.9f}')
emit('Comparaison.csv','Net Port R156_mOhm R157_mOhm Variation_pct Reduction_pct Gain_100mA_70C_mV',result)
Path('elargi.cir').write_text(bank)
# Comparer les pertes efficaces des ports isolés aux mêmes courants.
loss=[]
for r in read(src/'Pertes.csv'):
 key=r['Reseau'],r['Trajet']
 if r['Revision']!='156' or key not in meas:continue
 ratio=min(meas[key])[1]/ref[key]
 p=float(r['P_mW']);v=float(r['Chute_pic_mV'])
 loss.append([*key,r['Profil'],r['Coin'],r['Port_A'],r['Eff_A'],r['Pic_A'],p,p*ratio,v,v*ratio])
assert len(loss)==168
emit('Pertes.csv','Net Port Profil Coin USB_A Eff_A Pic_A P156_mW P157_mW Chute156_mV Chute157_mV',loss)
