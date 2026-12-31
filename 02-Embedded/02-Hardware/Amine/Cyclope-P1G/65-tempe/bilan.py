import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def read(n,k):
 g=lire(n+'65',k)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,g[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(g)
 return g
s=read('seuil',96)
for r in sorted(set(x['rf'] for x in s)):
 g=[x['degres'] for x in s if x['rf']==r]
 print('rf',r,len(g),min(g),max(g))
a=read('surface',360)
for c in '012':
 for i in sorted(set(x['ibat'] for x in a)):
  g=[x for x in a if x['contact']==c and x['ibat']==i and x['amb']=='35']
  print(c,i,len(g),*[round(y,3) for y in [min(x['duree'] for x in g),max(x['duree'] for x in g),max(x['pic'] for x in g),max(x['dos'] for x in g)]])
p=read('verrou',120)
for j in range(10):
 g=[x for x in p if int(x['test'])==j]
 print(j,len(g),*[sum(x[k]>1 for x in g) for k in ('debut','avant','arret','fin')],max(x['mrbas'] for x in g))
for x in p:
 j=int(x['test'])
 assert x['debut']<.1
 assert x['avant']>1.8 if j not in (2,8) else x['avant']<.1
 for k in ('arret','fin'):
  assert x[k]>1.8 if j in (0,5,7) else x[k]<.1
b=read('budget',208)
for t in ('25','35'):
 for lim in [36,39,42]:
  h=[x for x in b if x['amb']==t]
  maxi=[]
  for key in set((x['h'],x['face'],x['support']) for x in h):
   g=[x for x in h if (x['h'],x['face'],x['support'])==key]
   maxi.append(max([float(x['ibat'])*1000 for x in g if max(x['pic'],x['dos'])<lim]+[0]))
  print(t,lim,min(maxi),max(maxi))
for lag in ('3','30','120'):
 g=[x for x in a if x['contact']=='1' and x['lag']==lag and x['amb']=='35']
 print(lag,max(x['pic'] for x in g),sum(x['pic']>=42 for x in g))
from collections import Counter
import html
def csvl(path):return list(csv.DictReader(open(path,encoding='utf-8-sig'),delimiter=';'))
codes=Counter(x['LCSC'] for x in csvl('nomenclature.csv') if x['LCSC'])
ref={x['code']:x for x in csvl('catalogue.csv')}
assert len(codes)==6 and sum(codes.values())==8
for code,n in codes.items():
 assert ref[code]['etat']=='InStock' and int(ref[code]['unite_comparee'])==2*n and ref[code]['verdict']=='catalogue'
for x in csvl('nomenclature.csv'):
 if x['LCSC']:assert ref[x['LCSC']]['lu']==x['MPN']
assert min(float(x['mA']) for x in csvl('../15-budget/radio.csv'))==98.4
with open('puissance.svg','w') as f:
 def emit(t):print(t,file=f)
 def txt(x,y,s,c='#153354',size=14):
  emit(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}">{html.escape(s)}</text>')
 emit('<svg xmlns="http://www.w3.org/2000/svg" width="820" height="370" viewBox="0 0 820 370" font-family="sans-serif"><rect width="820" height="370" fill="#f3f7fa"/>')
 txt(24,33,'Température maximale de coque après 2 h sans coupure',size=22)
 txt(24,58,'Ambiance 35 °C   /   Hypothèses du lot 57   /   Deux bornes de dissipation   /   LTspice')
 def X(i):return 65+2.2*i
 def Y(y):return 304-7*(y-35)
 for y in (35,39,42,50,60):
  c='#a33619' if y==42 else '#55768c'
  txt(11,Y(y)+4,str(y)+' °C',c,13)
  emit(f'<path d="M65 {Y(y)} h715" stroke="{c}" opacity=".45" stroke-dasharray="4 4"/>')
 for i in [0,50,100,150,200,250,300]:txt(X(i)-5,325,str(i))
 for func,c,t,x in [(min,'#087a76','Plus favorable',95),(max,'#ab441e','Moins favorable',280)]:
  pts=[]
  for i in sorted(set(float(x['ibat']) for x in b)):
   y=func(max(x['pic'],x['dos']) for x in b if x['amb']=='35' and float(x['ibat'])==i)
   pts.append(f'{X(i*1000):.2f},{Y(y):.2f}')
  emit(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="3"/>')
  txt(x,97,t,c,16)
 txt(512,353,'Courant moyen du pack (mA)')
 txt(25,353,'42 °C est un filtre de calcul, sans validation humaine.',size=13)
 emit('</svg>')
