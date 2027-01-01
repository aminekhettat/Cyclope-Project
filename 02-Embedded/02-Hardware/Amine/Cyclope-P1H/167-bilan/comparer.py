"""Rejeu à charges H155 et résolution identiques."""
from geometrie import *
root=Path.cwd()
archives=Path('../156-distribution').resolve()
sys.path.insert(0,str(archives))
os.chdir(archives)
try:from thermique import check
finally:os.chdir(root)
def read(file):
 with open(file) as f:return list(csv.DictReader(f,delimiter=';'))
def key(r):return r['Reseau'],r['Trajet']
def emit(name,head,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
def sections(board):
 s=defaultdict(list)
 for t in board.GetTracks():
  if isinstance(t,k.PCB_VIA):continue
  thick=35 if t.GetLayer() in (k.F_Cu,k.B_Cu) else 18
  s[t.GetNetname()].append(t.GetWidth()/1e6*thick/1000/.0254**2)
 return {n:min(a) for n,a in s.items()}
sec=[sections(load(Path(d))) for d in ['../155-serigraphie/KiCad','../164-diodes/Renfort']]
ref={key(i):i for i in read(archives/'Convergence.csv')}
new={};extra=set()
for line in read('Surfaces.csv'):
 net=line['Reseau']
 if int(line['Trous_identiques']) and sum(float(i) for i in list(line.values())[1:5])<1e-8:continue
 extra.add(net)
 for r in read(net+'.csv'):
  assert all(r[j]==ref[key(r)][j] for j in ('Source','Charge','Pas_mm'))
  assert float(r['Residu_A'])<1e-7
  resistance=float(r['R_mOhm'])
  assert abs(resistance-sum(float(r[i]) for i in ('F_mW','In1_mW','In2_mW','B_mW','Trous_mW')))<1e-5
  new[key(r)]=resistance
rows=[];thermal=[]
for i in read(archives/'Bilan.csv'):
 net,t=key(i)
 assert (net in extra)==(key(i) in new)
 a=float(ref[key(i)]['R20_mOhm']);b=new.get(key(i),a)
 avg,eff,peak=[float(i[q+'_A155']) for q in ('Moy','Eff','Pic')]
 row=[net,t,i['Source'],i['Charge'],i['Cas'],avg,eff,peak,ref[key(i)]['Pas_mm'],int(net in extra),100*(b/a-1)]
 for idx,res in enumerate((a,b)):
  hot=res*1.1965
  row.extend([res,hot,peak*hot,eff*eff*hot])
  for factor in [1,.8]:
   area=sec[idx][net]*factor
   limit,label=check(area,eff)
   thermal.append([net,t,[155,164][idx],factor,area,eff,limit,None if limit is None else limit-eff,label])
 rows.append(row)
assert len(rows)==27 and len(extra)==11
emit('Comparaison','Net Port Source Charge Profil Moy_A Eff_A Pic_A Pas_mm Reextrait Variation_pct R20_155 R70_155 Pic_mV155 P_mW155 R20_164 R70_164 Pic_mV164 P_mW164',rows)
emit('Thermique','Net Port Rev Section_relative mil2 Eff_A Limite10_A Marge10_A Classe_C',thermal)
for idx in (11,15):
 print('BAT',sum(i[idx] for i in rows if i[1]=='pack'))
print('Plus fortes hausses',sorted((round(i[10],4),i[0],i[1]) for i in rows)[-5:])
