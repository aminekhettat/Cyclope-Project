"""Recherche des réserves électriques sans modifier la consigne ni la carte."""
from charges import *
from itertools import product
out=[]
for rev,prof,tx,port in product((156,157),('Fiche','Capture','Pointe','Haute'),(0,1),(0,.5,1.)):
 values=[]
 for split in ('base',*logic):
  args=(rev,prof,tx,3.32,.14,70,.094148,port)
  y=sim(*args,split=split)
  # À source et charges imposées, la marge perdue en IO est affine en R de boucle.
  slope=(y[6]-sim(*args[:6],.194148,port,split=split)[6])/.1
  assert slope>0
  ra=(.094148+(y[6]-2.7)/slope)/1.17685
  rb=(.094148+(y[6]-2.705)/slope)/1.17685
  # Les autres récepteurs peuvent limiter le système même à nappe idéale.
  values.append((split,y,ra,rb))
 limiting=min(values,key=lambda x:min(x[1][6:8]))
 v=limiting[1]
 out.append([rev,prof,tx,port,limiting[0],1000*(min(v[6:8])-2.7),1000*(min(values[0][1][6:8])-2.7),
             1000*min(r[2] for r in values),1000*min(r[3] for r in values),1000*(min(r[1][7] for r in values)-2.7),
             1000*(min(r[1][10] for r in values)-1.425),min(r[1][3] for r in values)])
emit('Enveloppe','Rev Profil TX Port_A Concentration_min Marge_IO_pire_mV Marge_IO_base_mV R25_IO_max_mOhm R25_IO_garde5_mOhm Logique_pire_mV Coeur_pire_mV SYS_min_V',out)
