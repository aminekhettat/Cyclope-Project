from modele import *
r=[float(c.read(f'Hypothese35-{h}.csv')[0]['R_mOhm']) for h in ['0.04','0.02']]
assert abs(r[0]/r[1]-1)<.01
rows=c.read('Budget.csv')
s=[]
for loop in (40,80):
 for profile in ('Fiche','Capture','Pointe'):
  g=[x for x in rows if float(x['FPC_mOhm'])==loop and x['Profil']==profile]
  assert len(g)==72
  n=[sum(int(x[k]) for x in g) for k in ['Passe_AL1_ideal','Passe_actuel','Passe_section_AL1_80pct']]
  test=sum(float(x['Marge_autres_mV'])>=0 and float(x['AL1_max_20C_mOhm'])>=r[1] for x in g)
  assert n[0]>=test>=n[1]>=n[2]
  s.append([loop,profile,len(g),*n,test])
c.emit('Leviers','FPC_mOhm Profil Total AL1_ideal Actuel Section_80pct AL1_35um',s)
for i,j in zip(c.read(ref/'Domaine.csv'),c.read('Domaine.csv'),strict=True):
 for k in ('Profil','TX','USB_A','Cellule_ohm','Aux_mA','Voc_V','Passe40','Passe80'):assert i[k]==j[k]
for x in c.read('ChargeCPU.csv'):
 if x['Decision'] in ['admis','reprise']:
  assert float(x['Duree_s'])>=5 and float(x['Global_pct'])+float(x['Cout_max_pct'])<70
