import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'81',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
def groupes(a,*cles):
 for cle in sorted({tuple(float(r[k]) for k in cles) for r in a}):
  yield cle,[r for r in a if tuple(float(r[k]) for k in cles)==cle]
def compte(g,*tests):
 return [len(g)]+[sum(test(r) for r in g) for test in tests]
def demarre(r):return r['marche']>1.2
def arrete(r):return demarre(r) and r['apres']<.4
for n,N in [('marges',240),('voies',144),('pont',90),('creux',54),('chaud',27),('froid',144),('defaut',90),('avantchaud',27),('avantcreux',54)]:
 a=serie(n,N)
 if n=='marges':
  print(n,'cible film cas / total CLR1_bas CLR2_bas WDO>1,2mA RESET>1mA repos_insuffisant')
  for c,g in groupes(a,'cible','film','cas'):
   print(c,*compte(g,lambda r:r['arme']>=11e-9,lambda r:r['efface']>=11e-9,lambda r:r['iw']>.0012,lambda r:r['ir']>.001,lambda r:r['repos']<.75*float(r['alim'])))
 elif n.endswith(('chaud','creux')):
  print(n,'hauteur ou fin_chaud geste / total marche_avant EN_haut_4,9-5,35 EN_haut_5,6-5,99 EN_haut_9-10')
  for c,g in groupes(a,'hauteur' if n.endswith('creux') else 'fin_chaud','scen'):
   print(c,*compte(g,lambda r:r['avant']>1.2,lambda r:r['reprise']>1.2,lambda r:r['libre']>1.2,lambda r:r['apres']>1.2))
 else:
  cles=('cible','pont','scenario') if n in ('pont','defaut') else ('scenario',)
  print(n,*cles,'/ total précoce démarré démarré_puis_arrêté haut_final')
  for c,g in groupes(a,*cles):
   print(c,*compte(g,lambda r:r['debut']>.4,demarre,arrete,lambda r:r['apres']>1.2))
