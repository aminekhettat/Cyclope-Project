"""Vecteurs synthétiques. Ne jamais programmer ces valeurs sur le PMIC."""
from profil import CLES,analyse,charger
from pathlib import Path
from tempfile import TemporaryDirectory
import itertools
def modele(d):
 return 'registre_hex;valeur_hex\n'+''.join(k+';'+d.get(k,'')+'\n' for k in CLES)
Path('releve.csv').write_text(modele({}))
brut='30 00 04 0A 04 05 04 18 04 03 1E 02 01 29 58 3E 4C 00 05 09 15 03 E6 01 03 01 0F 00'.split()
assert len(brut)==len(CLES)
Path('exemple_fictif.csv').write_text(modele(dict(zip(CLES,brut))))
x=charger('exemple_fictif.csv')
r=analyse(x)
assert r['decision']=='BLOCAGE' and r['ON_ms']==128 and r['OFF_s']==6 and r['charge_mA']==300 and r['terminaison_mA']==125
assert r['chaud_mV']==176 and r['froid_mV']==1312 and r['ILIM_mA']==1500
assert len(r['alertes'])>=7
d=dict(x)
d.update({'12':8,'20':1,'22':6,'27':7,'50':14,'54':26,'55':147,'69':1,'80':0,'90':0})
assert not analyse(d)['alertes']
assert analyse(d)['decision']=='MESURES ET JUSTIFICATIFS REQUIS'
for k,v in [('10',8),('12',0),('16',7),('18',0),('20',4),('20',8),('22',7),('27',4),('30',0),('50',30),('50',2),('54',41),('55',88),('61',9),('62',17),('63',5),('64',0),('67',0),('68',0),('69',3),('80',2),('90',8),('91',1)]:
 assert analyse({**d,k:v})['alertes'],(k,v)
for k,v in itertools.product(CLES,range(256)):
 a=analyse({**d,k:v})
 assert a['decision'] in ('BLOCAGE','MESURES ET JUSTIFICATIFS REQUIS')
 if k=='62':assert a['charge_mA']==([i*25 for i in range(9)]+[i*100 for i in range(3,11)]+[None]*15)[v&31]
with TemporaryDirectory() as t:
 p=Path(t)/'essai.csv'
 s=Path('exemple_fictif.csv').read_text()
 for err in (s+'10;12\n',s.replace('10;30','10;ZZ'),s.replace('10;30','10;100'),s.replace('10;30\n',''),s.replace('10;30','FF;30'),modele({})):
  p.write_text(err)
  try:charger(p)
  except ValueError:continue
  raise AssertionError('fichier malformé accepté')
print('Décodage',len(CLES)*256,'valeurs isolées, 23 anomalies ciblées, 6 entrées malformées rejetées')
