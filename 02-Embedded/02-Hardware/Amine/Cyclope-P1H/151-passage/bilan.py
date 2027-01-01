import re,csv,collections,math
from pathlib import Path
def save(p,rows):
 with open(p,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
d=Path('drc.rpt').read_text()
nets=collections.Counter()
rows=[]
for i in d.split('[unconnected_items]')[1:]:
 a,b=i.splitlines()[2:4];n=re.search(r'\[(.*?)\]',a)[1];nets[n]+=1;rows.append((n,a.strip(),b.strip()))
assert len(rows)==int(re.search(r'Found (\d+) unconnected',d)[1])
save('Ouverts.csv',[['Réseau','Extrémité A','Extrémité B'],*sorted(rows)])
length=collections.Counter();vias=collections.Counter()
for l in open('pistes.txt'):
 op,n,*args=l.split()
 if op=='T':
  h,x,y,u,v,w=map(float,args);length[n]+=math.hypot(u-x,v-y)*.05
 elif op=='V':vias[n]+=1
save('Reseaux.csv',[['Réseau','Ouverts DRC','Cuivre posé mm','Vias']]+[[n,nets[n],round(length[n],3),vias[n]] for n in sorted(set(nets)|set(length)|set(vias))])
print(len(rows),len(nets),nets.most_common(9),round(sum(length.values()),2),sum(vias.values()))
print({n:nets[n] for n in ['GND','V33','VSYS','VBUS','BAT','DP','DM','USB_DP','USB_DM','A_PCLK','PCLK','DOVDD']})
bom=list(csv.DictReader(open('BOM.csv'),delimiter=';'))
codes=collections.Counter(i['JLCPCB'] for i in bom if i['Pose']=='CMS')
assert '' not in codes
print(sum(codes.values()),len(codes))
save('Achats.csv',[['Code JLCPCB','MPN','Nombre','Repères']]+[[c,next(i['Fabricant_MPN'] for i in bom if i['JLCPCB']==c),codes[c],' '.join(i['Repere'] for i in bom if i['JLCPCB']==c and i['Pose']=='CMS')] for c in sorted(codes)])
# Sensibilité de masse. Les sept pièces isolées sont le module, trois connecteurs et trois boutons.
q=sum(codes.values())-7
rows=[]
for label,pack,pcba,base in [('H81 plafond',23,7.9,49.521),('Pack cible',23,8.62497,50.9243+.12),('Pack haut',27,8.62497,54.9243+.12)]:
 for delta in [0,.005,.01]:
  mass=base+delta*(q-77)
  rows.append([label,pack,round(pcba+delta*(q-77),4),delta*1000,round(mass,4),round(50-mass,4)])
save('Masse.csv',[['Cas','Pack_g','PCBA_g','Hypothèse mg par pièce supplémentaire','Total avec mesure g','Marge g'],*rows])
