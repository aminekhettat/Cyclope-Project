"""Étude paramétrique du plafond PCBA. Aucune masse de distribution assimilée à une garantie."""
import sys,csv,math
from pathlib import Path
sys.path.insert(0,'../74-masse')
from parametres import export,lirecsv,variants
def data(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter=';'))[1:]
mpn={r[4]:r[3] for r in data('../../Cyclope-P1E/Dossier/Catalogue.csv')}
for p in ('../60-autorisation','../68-isolement-usb'):
 for r in data(next(Path('..').glob(p[3:5]+'-*/catalogue.csv'))):mpn[r[0]]=r[1]
mpn.update({r[2]:r[3] for r in data('../56-double-surveillance/projections.csv') if r[0]=='SYS conservé'})
cat=lirecsv('masses_lcsc')
assert len(cat)==53 and sum(int(r['P1E']) for r in cat)==84 and sum(int(r['H68']) for r in cat)==120
for r in cat:assert mpn[r['code']]==r['libellé'],r['code']
ref={r['code']:r for r in cat}
for ver in ['P1E','H68']:print(ver,round(sum(float(r['grammes_app'])*int(r[ver]) for r in cat),5))
def groupe(code):
 rs=[r[0] for r in data('../68-isolement-usb/reperes.csv') if r[2]==code]
 return ','.join(rs)
export('priorites',sorted([dict(code=c,MPN=r['libellé'],repères=groupe(c),nombre=int(r['H68']),indication_g=round(float(r['grammes_app'])*int(r['H68']),7),statut=r['Cote']) for c,r in ref.items() if int(r['H68'])],key=lambda x:-x['indication_g']))
holes=data('perçages.csv')
loss=sum(float(x[4]) for x in holes)
perim=sum(float(x[5]) for x in holes)
cu=sum(float(row['Net_mm2'])*t for row,t in zip(lirecsv('cuivre'),[.035,.0175,.0175,.035]))
# Le trou fini retire un cylindre. La paroi cuivrée remplace le stratifié autour du trou.
def mass(area,ep,taux,rho,fin,barrel,remove):
 return ((area-remove)*ep*rho+(area*taux+barrel*ep)*(8.96-rho))/1000+fin
base=mass(825,1,cu/825,1.85,.07,perim*.02,loss)
print('P1E',loss,perim,cu,cu/825/.105,base)
area=sum(float(r['Union_mm2']) for r in lirecsv('projection'))+2.56
joint=area*.1*.50*7.4/1000+.025
jointmax=area*.13*.60*7.6/1000+.055
print('Brasure',area,joint,jointmax)
out=[]
for tag,L,H,E,A in variants:
 width={'H70':42,'X0':46}.get(tag,L-54)
 for ep in (.8,1.):
  aplus=A+.4*(width+20.45)+.16
  for cas,coef in [('Témoin',cu/825),('Réserve',.105*.65),('Haut',.12)]:
   high=cas=='Haut'
   bare=mass(aplus if high else A,ep+.10 if high else ep,coef,1.95 if high else 1.85,.15 if high else .07,0 if high else perim*.02,0 if high else loss)
   solder=jointmax if high else joint
   out.append(dict(contour=tag,épaisseur=ep,hypothèse=cas,nu_g=round(bare,5),brasure_g=round(solder,5),disponible_g=round(7.90-bare-solder,5),hors_U4_si_2420mg_g=round(7.90-bare-solder-2.42,5)))
export('budget',out)
assert len(out)==42
# Vérification de la borne haute H74 conservée pour 1 mm.
for r in out:
 if r['épaisseur']==1 and r['hypothèse']=='Haut':
  h=next(z for z in lirecsv('../74-masse/postes') if z['version']==r['contour'] and z['poste'].startswith('PCB nu'))
  assert abs(float(h['max_modele_g'])-r['nu_g'])<.00002
