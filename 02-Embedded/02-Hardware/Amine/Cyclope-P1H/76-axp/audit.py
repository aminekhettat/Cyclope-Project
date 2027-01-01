"""Analyse hors ligne pré-firmware. Ne communique jamais avec la carte."""
from pathlib import Path
import csv,re,sys
keys='20 21 23 25 26 28 29 2A 2B 80 81 90 91'.split()
rails='DCDC1 DCDC2 DCDC3 DCDC4 DCDC5 ALDO1 ALDO2 ALDO3 ALDO4 BLDO1 BLDO2 CPUSLDO DLDO1 DLDO2'.split()
def read(stream):
 rows=csv.reader(stream,delimiter=';')
 if next(rows,None)!=['registre_hex','valeur_hex']:raise ValueError('en-tête incorrect')
 d={}
 for n,r in enumerate(rows,2):
  if len(r)!=2 or not all(re.fullmatch('[a-fA-F0-9]{2}',s) for s in r):raise ValueError(f'ligne {n} invalide')
  a=r[0].upper()
  if a in d or a not in keys:raise ValueError(f'adresse {a} répétée ou inattendue')
  d[a]=int(r[1],16)
 if set(d)!=set(keys):raise ValueError('relevé incomplet')
 return d
def decode(d):
 fast=d['2B']>>6
 seq=sum(d[k]<<(8*i) for i,k in enumerate(['28','29','2A','2B']))
 codes=[(seq>>(2*i))&3 for i in range(14)]
 normal=(d['80']&31)|(d['90']<<5)|((d['91']&1)<<13)
 active=sum(1<<i for i,c in enumerate(codes) if c!=3) if fast else 0
 return normal,active,codes,fast
def names(mask):return ','.join(r for i,r in enumerate(rails) if mask>>i&1) or 'aucun'
def report(d):
 normal,active,codes,fast=decode(d)
 def dep(m):
  return ','.join(rails[i]+' sans '+rails[j] for i,j in [(11,3),(12,0),(13,3)] if m>>i&1 and not m>>j&1) or 'aucune'
 return dict(commandes_lues=names(normal),dépendances_absentes=dep(normal),rapide=['inactif','réveil','démarrage','les deux'][fast],
  codes_rapides=''.join(map(str,codes)),sorties_rapides=names(active),dépendances_rapides_absentes=dep(active),
  UVP_absentes=names(~d['23']&31),OVP_active=int(bool(d['23']&32)),UVP_us=60*((d['81']&3)+1),
  arrêt_UVP=d['21']>>5&1,arrêt_OVP=d['21']>>6&1,source_VBUS=d['20']>>2&1,
  réveil_IRQ=d['26']>>4&1,tensions_réveil='précédentes' if d['26']&4 else 'défaut',
  PWROK_ms=8<<(d['25']&3),qualification='OUVERTE')
if __name__=='__main__':
 with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:r=report(read(f))
 for k,v in r.items():print(k,v)
