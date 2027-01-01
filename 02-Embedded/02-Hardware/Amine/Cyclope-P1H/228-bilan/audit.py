from pathlib import Path
import csv,re,subprocess
def lire(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
for rev in range(179,228):
 doc,=Path('..').glob(f'{rev}-*/README.md')
 for link in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
  if not link.startswith('http'):assert (doc.parent/link.split('#')[0]).exists(),(rev,link)
assert not subprocess.check_output(['git','diff','--name-only','b6ee286','--','../154-chgled','../155-serigraphie','../156-distribution/Angle'])
assert len(lire('../187-bilan/Comparaison.csv'))==27
assert all(r['Identique']=='1' for r in lire('../156-distribution/Identite.csv') if 'Cu.' in r['Fichier'])
v=lire('../187-bilan/Vias.csv')
assert [sum(int(r[k]) for r in v) for k in ('H155','H182')]==[319,318]
t=lire('../189-dates/Temps.csv')
for rev,n in [('168',780),('189',0)]:
 assert len(t)==1000 and sum(min(int(r['H'+rev+'_'+s]) for s in ('IO_AV','AV_DV'))<6000 for r in t)==n
t=lire('../190-cycle/Cycles.csv')
assert len(t)==35 and sum(int(r['Confirme']) for r in t)==1
assert sorted(int(r['Masque_final']) for r in t if int(r['Masque_final']))==[1,2,4]
assert len(lire('../191-secours/Cas.csv'))==192
t=lire('../192-repli/Repli.csv')
assert len(t)==48
for r in t:
 if int(r['Pannes']):
  assert int(r['Erreurs'])>0
  assert int(r['Actif_avec'])==(int(r['Pannes']) if r['Mode'] in ('2','3') else 0)
t=lire('../193-transfert/Maintien.csv')
assert len(t)==36 and sum(float(r['DV_VFmax_V'])>3 for r in t)==14
t=lire('../194-reservoir/Module.csv')
assert len(t)==324
s=[r for r in t if float(r['Pic_V'])>1.575 and int(r['Charge_nom_mA'])==80]
assert len(s)==18 and max(float(r['V250us']) for r in s)<1.575
t=lire('../195-delai/Delais.csv')
s=[r for r in t if r['Mesure']=='C156' and r['Seuil_V']=='1.55']
assert len(t)==972 and len(s)==108 and sum(int(r['D50']) for r in s)==102
t=lire('../196-fenetres/Minima.csv')
assert len(t)==2 and max(abs(float(r['Delta_uV'])) for r in t)<1 and float(t[1]['Garde_uV'])<0
print('Contrôles des résultats H188 à H196 et témoins terminés')
assert len(lire('../199-vias/Passages.csv'))==335
for path in ('../198-coeur','../201-partiel'):
 t=lire(path+'/Trajets.csv')
 assert len(t)==27
 for r in t:
  if r['Net'] not in ('DVDD','V33'):
   assert abs(float(r['Delta179_pct']))<1e-8
 assert len(lire(path+'/Defaut.csv'))==324
 assert max(abs(float(r['Delta_uOhm'])) for r in lire(path+'/Plan.csv'))<.001
assert len(lire('../201-partiel/Segments.csv'))==1
assert len(lire('../201-partiel/Seuils.csv'))==54
for r in lire('../201-partiel/Intervalles.csv'):
 assert float(r['Pic179_mV'])<1575<float(r['Pic201_mV'])
t=lire('../202-precharge/Pics.csv')
assert len(t)==1458
assert max(abs(float(r['Ecart_maille_mV'])) for r in t)<.1
for rev,folder in [('179','../194-reservoir'),('198','../198-coeur'),('201','../201-partiel')]:
 x=[r for r in t if r['Rev']==rev and float(r['Reg_V'])==1.5]
 y=[r for r in lire(folder+'/Module.csv') if float(r['DV0_V'])==1.5]
 assert len(x)==len(y)==162
 for a,b in zip(x,y):
  assert list(a.values())[1:7]==list(b.values())[:6]
  assert abs(float(a['Pic_uniforme_V'])-float(b['Pic_V']))<1e-7
print('H198 à H202 vérifiés, 486 comparaisons de pics avec état uniforme')
import hashlib
p=Path('../179-diagonale/Front179')
report=p.with_suffix('.txt').read_text()
assert report.splitlines()[0]==hashlib.sha256(p.with_suffix('.cir').read_bytes()).hexdigest()
assert 'Total elapsed time:' in report
front={r['Signal']:float(r['Apres_V']) for r in lire('../179-diagonale/Transitoires.csv') if r['Banc']=='Front'}
ref=lire('../184-fronts/RC-179-0.125-1.0.csv')
assert len(front)==len(ref)==11
assert front['avgmodule']>2.705>front['io_bas']>2.700
deltas=[abs(float(r['V'])-front[r['Signal']])*1e6 for r in ref]
print('Ecart maximal sur onze signaux en µV',max(deltas))
assert max(deltas)<3
assert len(lire('../204-masses/Bilan.csv'))==14
for rev in [179,201]:
 t=lire('../%s/ChargeCPU.csv'%('179-diagonale' if rev==179 else '201-partiel'))
 assert t[-1]['Decision']=='fin 0'
t=lire('../206-batterie/Limites.csv')
assert len(t)==288
assert sum(r['Rails332_OK']=='1' for r in t)==30
assert all((r['Rails332_OK']=='')==(r['SYS332_OK']=='0') for r in t)
assert all(3.2<float(r['SYS_verif_V'])<3.200002 for r in t)
c=lire('../207-radio/Controle.csv')
assert len(c)==288 and max(abs(float(r['Ecart_uV'])) for r in c)<.02
assert len(lire('../207-radio/Budget.csv'))==720
x=lire('../208-rebond/Transitions.csv')
assert len(x)==len(set((r['Cell_mOhm'],r['Avant'],r['Apres']) for r in x))==10368
for cell in ['140','400']:
 z=[r for r in x if r['Cell_mOhm']==cell]
 w=max(z,key=lambda r:float(r['Rebond_mV']))
 assert len(z)==5184 and (w['Avant'],w['Apres'])==('0','70')
t=lire('../209-surveillance/Observations.csv')
assert len(t)==720 and sum(int(r['Coupure']) for r in t)==432
assert not any(int(r['Reactivation']) for r in t)
t=lire('../210-attentes/Attentes.csv')
assert len(t)==64 and sum(int(r['Avant']) for r in t)==64
assert sum(int(r['Avec']) for r in t)==8
for r in t:
 assert bool(int(r['Avec']))==(int(r['Coeur_us'])>=5000 and int(r['XCLK_us'])>=2000 and int(r['Reset_us'])>=20000)
print('Contrôles H206 à H210 terminés')
t=lire('../212-continuite/Continuite.csv')
assert len(t)==4806 and all(r['H210']=='1' for r in t)
for r in t:
 mode=int(r['Mode'])
 d=(-int(r['Phase_us']))%100
 missed=int(r['Largeur_us'])<=d+100*(mode==1)
 assert int(r['H212'])==int(missed) and int(r['Coupures'])==3*(not missed)
s=lire('../213-session/Sessions.csv')
assert len(s)==179 and not any(int(r['Parasites']) for r in s)
assert [(r['Evenement'],r['Injection']) for r in s if int(r['Departs'])]==[('ouverture','0'),('temoin_tardif','0'),('normal','15')]
t=lire('../214-relais/Relais.csv')
assert len(t)==4800 and sum(int(r['Avant'])-int(r['Apres']) for r in t)==2000
for r in t:assert int(r['Apres'])==(int(r['Age_us'])+int(r['Silence_us'])<=250)
w={r['Rail']:float(r['Duree_us']) for r in lire('../169-armement/Fenetres.csv') if r['Pas_max_us']=='0.25'}
t=lire('../215-balayage/Balayage.csv')
assert len(t)==132
for r in t:
 p=int(r['Phases']);n=int(r['Perte'])
 assert int(r['Manques'])+int(r['Vus'])==p==3*int(r['Creneau_us'])
 covered=min(p,max(0,w[r['Rail']]-p*n))
 assert abs(100*(p-covered)/p-float(r['Phase_continue_manquee_pct']))<1e-8
print('Contrôles H212 à H215 terminés')
t=lire('../217-epaisseur/Comparaison.csv')
assert len(t)==27 and max(float(r['R217_mOhm'])-float(r['R164_mOhm']) for r in t)<.005
t=lire('../217-epaisseur/Grille.csv')
assert len(t)==432
for b,n in [(26,144),(40,144),(80,0)]:
 assert sum(float(r['Garde217_mV'])>=0 for r in t if int(r['Boucle_mOhm'])==b)==n
t=lire('../218-percages/Jeux.csv')
assert len(t)==672 and min(float(r['Marge_mm']) for r in t)>=0
assert sum(float(r['Marge_mm'])<.001 for r in t)==9
assert not any(float(r['Chevauchement_mm2']) for r in lire('../218-percages/Pate.csv'))
p=Path('../219-fronts/Bus219')
txt=p.with_suffix('.txt').read_text()
assert txt.splitlines()[0]==hashlib.sha256(p.with_suffix('.cir').read_bytes()).hexdigest()
assert 'Total elapsed time:' in txt and 'io_bas: MIN(V(ji,ret))=2.706150' in txt
v=[float(lire(f)[0]['Minimum_uV']) for f in Path('../219-fronts').glob('Extreme-*.csv')]
assert len(v)==5 and min(v)<-800 and max(v)>1100
t=lire('../220-defaut/Defaut.csv')
assert len(t)==324 and sum(int(r['Nouveau']) for r in t)==2 and not any(int(r['Supprime']) for r in t)
t=lire('../221-commutation/Limites.csv')
assert len(t)==3 and all(float(r['Garde_bas_uV'])>=0>float(r['Garde_haut_uV']) for r in t)
print('Contrôles H217 à H221 terminés')
import json
from collections import Counter
t=lire('../223-led/Trajets.csv')
assert len(t)==27 and {r['Net'] for r in t if float(r['Delta164_pct'])}=={'VRTC','CHGLED'}
assert all(float(r['Delta164_pct'])<=0 for r in t)
t=lire('../224-retrait/Largeurs.csv')
assert len(t)==30 and sum(float(r['Marge_mm'])>.001 for r in t)==4
for rev,width,clearance in [(223,30,45),(225,26,46),(226,28,45),(227,29,45)]:
 d,=Path('..').glob(f'{rev}-*')
 for mode in ('reference','030','110','1016','experimental'):
  report=json.loads((d/(mode+'.json')).read_text())
  assert not any(report[k] for k in ('schematic_parity','unconnected_items'))
  assert not report.get('footprint_errors')
  count=Counter(v['type'] for v in report['violations'])
  assert count==(Counter(track_width=width,clearance=clearance,copper_edge_clearance=22) if mode=='reference' else Counter())
 assert not any(s['violations'] for s in json.loads((d/'erc.json').read_text())['sheets'])
 if rev==223:continue
 t=lire(d/'Isolements.csv')
 assert len(t)=={225:3,226:2,227:0}[rev]
 assert all(not r['H223_mm'] or float(r['Essai_mm'])<float(r['H223_mm']) for r in t)
 t=lire(d/'Plan.csv')
 assert len(t)==72 and max(abs(float(r['Delta_uOhm'])) for r in t)<.01
print('Contrôles H223 à H227 terminés')
# Superposition des chutes et pertes pour trois injections V33 simultanées.
charges={r['Port']:float(r['Pic_A']) for r in lire('../223-led/Trajets.csv') if r['Net']=='V33'}
assert charges==dict(radio=.355,coeur=.1,video=.02)
rows=[]
for pas in ('0.16','0.11'):
 for label,rep in [('223','164-diodes/164'),('227','227-sda/227')]:
  data=lire('../'+rep+'-V33-'+pas+'.csv')
  z={r['Port']:r for r in data}
  assert len(z)==6 and max(abs(float(r['Residuel_A'])) for r in data)<1e-8
  assert max(abs(float(z[i][j])-float(z[j][i])) for i in z for j in z)<1e-6
  for i,amp in charges.items():
   propre=1.1965*amp*float(z[i][i])
   total=1.1965*sum(a*float(z[i][j]) for j,a in charges.items())
   rows.append([pas,label,i,amp,propre,total-propre,total,amp*total])
with open('Simultane.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Pas_mm Revision Port I_A Seul_mV Autres_mV Ensemble_mV Contribution_mW'.split())
 w.writerows(rows)
for r in rows:
 if r[1]=='227':print(r)
# Réponse incrémentale aux trois charges de sortie, à alimentation U3 idéale.
# Les trois retours des traducteurs sont définis vers U1.41. Retrancher
# le port buck (U3.8 vers U1.41) pour fermer uniquement la boucle de sortie.
from itertools import product
rows=[]
for pv,pg in [('0.16','0.20'),('0.11','0.14')]:
 v={r['Port']:r for r in lire('../227-sda/227-V33-'+pv+'.csv')}
 g={r['Port']:r for r in lire('../164-diodes/164-GND-'+pg+'.csv')}
 assert g['buck']['Plus']=='U3.8' and g['buck']['Moins']=='U1.41'
 chips=['U95','U96','U97']
 assert all(g[c]['Moins']=='U1.41' for c in chips)
 assert all(g[c]['Moins']=='U3.8' for c in ('radio','coeur','ldo'))
 for radio,mode in product((.095,.355),['egal',*chips]):
  a={'radio':radio,'coeur':.1,**{c:(.02/3 if mode=='egal' else .02*int(c==mode)) for c in chips}}
  b={**a,'buck':-.02}
  def drop(z,i,x):return 1.1965*sum(float(z[i][j])*u for j,u in x.items())
  for i in a:
   dv=drop(v,i,a)
   dg=drop(g,i,b)-(drop(g,'buck',b) if i in chips else 0)
   rows.append([pv,pg,radio,mode,i,a[i],dv,dg,dv+dg])
   if mode=='egal' and radio==.355:print(i,dv,dg,dv+dg)
  assert abs(sum(r[5]*r[8] for r in rows[-5:])-sum(x*drop(v,i,a) for i,x in a.items())-sum(x*drop(g,i,b) for i,x in b.items()))<1e-8
with open('Boucles.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('PasV_mm PasG_mm Radio_A Repartition Port I_A Aller_mV Retour_mV Somme_mV'.split())
 w.writerows(rows)
assert len(rows)==80
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 assert Path(link).exists(),link
assert len(lire('Registre.csv'))==214
assert sum(r['Fonction']=='F3' for r in lire('Registre.csv'))==116
print('Bilan H228 vérifié')
