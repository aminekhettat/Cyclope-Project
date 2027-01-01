from modele174 import *
import re,hashlib
def jeu(n):
 txt=Path(n+'.txt').read_text()
 assert txt.splitlines()[0]==hashlib.sha256(Path(n+'.cir').read_bytes()).hexdigest()
 return {m[1]:float(m[2]) for m in re.finditer(r'^(io_\w+|avg\w+): .*?=([-+.0-9eE]+)',txt,re.M)}
rows=[]
names=['Fixe','Bus','Fin','Reduit','Front','FrontFin']
d={n:jeu(n) for n in names}
for name,x in d.items():
 assert len(x)==(13 if name.startswith('Front') else 10)
 if name.startswith('Front'):
  for field,ref in [('avgiau161',.001736),('avgi95',2.8/1980)]:
   assert abs(x[field]/ref-1)<.001
 rows.append([name,*[1000*(x['io_'+t]-2.705) for t in ('repos','bref','long','plateau','bas')],
              1000*(min(x['io_'+u.lower()] for u in logic)-2.705),
              1000*(x['avgmodule']-2.705) if name.startswith('Front') else None])
for m,bus in [('repos','Repos'),('plateau','ACK')]:
 r,=[r for r in read('Grille.csv') if [r[k] for k in ('XCLK','PCLK','Activite','Charge_pF','TX','Bus')]==['20','10','0.5','15','1',bus]]
 assert abs(1000*(d['Fixe']['io_'+m]-2.705)-float(r['Marge40_mV']))<1e-5
for a,b in [('Bus','Fin'),('Front','FrontFin')]:
 for field in ('io_bas','io_bref','io_long','io_u161'):
  print(a,field,1e6*abs(d[a][field]-d[b][field]))
emit('Resultats','Banc Repos_mV Bref_mV Long_mV Instant34900ns_mV Min_module_mV Min_logique_mV Moy30a35us_mV',rows)
