"""Lecture des 192 mesures et comparaison aux limites du modèle indépendant."""
from limites import *
import re,hashlib
text=Path('Perte.txt').read_text()
assert text.splitlines()[0]==hashlib.sha256(Path('Perte.cir').read_bytes()).hexdigest()
assert 'Total elapsed time:' in text
values={}
for j,k,v in re.findall(r'^m(\d+)_(\w+): (.*)$',text,re.M):
 num=v.split(' AT ')[-1] if k=='t90' else v.split('=')[-1].split()[0]
 assert (j,k) not in values
 values[j,k]=float(num)
assert len(values)==192 and all(math.isfinite(x) for x in values.values())
ctrl={float(r['C155_uF']):r for r in read('Court') if float(r['Chute_us'])==2}
tab=[]
for r in read('Conditions'):
 j=r['Cas']
 v,i,d,b,end,t,q,s=[values[j,k] for k in 'depart entree ecart inverse reste t90 retour seuil'.split()]
 assert 1.425<=v<=1.575 and .001<t<.005
 ref=float(ctrl[float(r['C155_uF'])]['Ipic_A']) if r['Profil']=='court' else None
 tab.append([j,r['Profil'],r['Carte'],r['C155_uF'],r['Charge_ohm'],v,i,d,.3-d,b,q*1e6,(t-.001)*1e6,end,s,ref,None if ref is None else 100*(b-ref)/ref])
for profile in ('rapide','lent','fuite','court'):
 a=[r for r in tab if r[1]==profile]
 print(profile,[(min(x[j] for x in a),max(x[j] for x in a)) for j in (7,9,11,13)])
assert len(tab)==24
save('Mesures','Cas Profil Carte C155_uF Charge_ohm DVavant_V VINavant_V EcartMax_V Marge_V RetourPic_A Qapres_uC T90_us DVfin_V VINfin_V PicRC_A EcartRC_pct',tab)
brut=read('Brut')
assert len(brut)==24
for a,b in zip(tab,brut):
 assert float(b['Fin_us'])==5000 and b['Cas']==a[0]
 for x,f in [(5,'DVavant_V'),(7,'EcartMax_V'),(9,'RetourPic_A')]:
  assert abs(float(b[f])-a[x])<1e-7,(a[0],x,b[f],a[x])
events=read('Passage')
assert [r['Cas'] for r in events]==[str(i) for i in range(18,24)]
for r in events:
 i=int(r['Cas'])
 assert float(r['T145_us'])<float(r['Limite_us'])
 assert abs(float(r['C155pic_A'])/tab[i][14]-1)<.025
assert all((r[8]<0)==(r[1]=='court') for r in tab)
print('72 recoupements conformes')
