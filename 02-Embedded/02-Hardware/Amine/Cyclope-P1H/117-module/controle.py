"""Contrôle du rang centré. Aucune écriture dans la CAO ou sur le produit."""
import csv,sys
def read(n):
 with open(n,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,rows):
 with open(n,'w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
pads=read('pastilles.csv')
physical={int(p['numero']):p for p in pads if p['numero'].isdigit()}
assy=read('ordre.csv')
ia=read('../116-retour-j2/j2.csv')
seeed='NC AGND SIO_D AVDD SIO_C RESET VSYNC PWDN HREF DVDD DOVDD D7 MCLK D6 GND D5 PCLK D4 D0 D3 D1 D2 NC NC'.split()
def clean(n):return 'NC' if n.startswith('unconnected-') else n
assert len(physical)==len(assy)==len(ia)==len(seeed)==24
def verify(data):
 if len(data)!=24:raise ValueError('24 lignes requises')
 pairs=[(int(q['module']),int(q['pastille_observee'])) for q in data]
 if sorted(a for a,b in pairs)!=list(range(1,25)) or sorted(b for a,b in pairs)!=list(range(1,25)):
  raise ValueError('rang absent ou dupliqué')
 if all(a+b==25 for a,b in pairs):return 'croisé selon H117, P1E incompatible après centrage'
 if all(a==b for a,b in pairs):return 'direct, repère H117 à réexaminer'
 return 'incohérent, vérifier montage et gabarit'
if __name__=='__main__':
 result=[]
 for i,(a,q,s) in enumerate(zip(assy,ia,seeed),1):
  assert int(q['contact'])==int(a['module'])==i
  assert q['plan'].replace('-','_').replace('_2V8','').replace('_1V5','').replace('DGND','GND')==s
  j=int(a['J2_centre'])
  assert j==25-i and float(a['ecart_P1E'])==2.5
  assert abs(float(physical[j]['Z'])+2.5-float(a['Z_module']))<1e-6
  need=clean(q['reseau'])
  actual=clean(physical[j]['net'])
  assert actual==clean(a['net_P1E'])
  result.append(dict(module=i,IADIY=q['plan'],Seeed=s,pastille_si_centre=j,net_actuel=actual,fonction_attendue=need,ecart=int(actual!=need)))
 save('comparatif.csv',result)
 print('écarts nets après centrage',sum(r['ecart'] for r in result))
 assert result[9]['net_actuel']=='GND' and result[14]['net_actuel']=='V15'
 save('releve.csv',[dict(module=i,pastille_observee='') for i in range(1,25)])
 for n in ('direct','croisé','mixte'):
  pairs=[dict(module=i,pastille_observee=i if n=='direct' or (n=='mixte' and i not in (1,24)) else 25-i) for i in range(1,25)]
  status=verify(pairs);assert status.startswith({'direct':'direct','croisé':'croisé','mixte':'incohérent'}[n]);print(n,status)
 for bad in [pairs[:-1],pairs[:-1]+[pairs[0]],read('releve.csv')]:
  try:verify(bad)
  except ValueError:continue
  raise AssertionError('absence de refus')
 mp=[q for q in pads if q['numero']=='MP']
 span=max(abs(float(q['Z'])+2.5)+float(q['largeur_Z'])/2 for q in mp)
 for z in (-2.5,-2.05,0):
  print('J2 centre, jeux haut et bas',z,round(7-z-span,3),round(z-span+12,3))
 if len(sys.argv)>1:print('Relevé',verify(read(sys.argv[1])))
