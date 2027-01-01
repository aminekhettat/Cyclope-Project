from pathlib import Path
import csv,re,hashlib
def read(p):
 text=p.with_suffix('.txt').read_text()
 assert text.splitlines()[0]==hashlib.sha256(p.with_suffix('.cir').read_bytes()).hexdigest()
 return {m[1]:float(m[2]) for m in re.finditer(r'^(io_\w+|avg\w+): .*?=([-+.0-9eE]+)',text,re.M)}
rows=[]
for nom in ('Bus','Front'):
 old=read(Path('../174-horloge')/nom)
 new=read(Path(nom+'179'))
 assert len(old)==len(new)==(13 if nom=='Front' else 10)
 if nom=='Front':
  for n in ('avgiau161','avgi95'):assert abs(old[n]-new[n])<1e-8
 for n in sorted(old):
  if n.startswith('avgi'):continue
  rows.append([nom,n,old[n],new[n],(new[n]-old[n])*1000,(new[n]-2.705)*1000])
  if n in ('io_bas','io_long','io_bref','avgmodule'):print(*rows[-1])
with open('Transitoires.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Banc Signal Avant_V Apres_V Gain_mV Garde_mV'.split())
 w.writerows(rows)
