"""Projeter les centres de vias sur les pistes réellement raccordées de H333."""
import csv,math
from collections import defaultdict
def contacts(lines,nodes,add,coords):
 with open('../333-angle/Axes.csv') as f:
  diameter={(n,float(x),float(y)):float(w) for n,l,x,y,_,_,w in csv.reader(f,delimiter=';') if l=='-1'}
 with open('../333-angle/CouchesVias.csv') as f:
  allowed=defaultdict(set)
  for t in csv.DictReader(f,delimiter=';'):
   if float(t['Apres_mm'])>0:allowed[t['Net'],round(float(t['X']),6),round(float(t['Y']),6)].add(int(t['Couche']))
 names={0:'F.Cu',2:'B.Cu',6:'In2.Cu'}
 mapping={};journal=[]
 for v in lines:
  if v['Couche']!='via':continue
  p=coords(v,'1');n=v['Net'];key=(n,*p)
  layers=allowed[key]
  assert len(layers)==2,(key,layers)
  ls=mapping[n,p]=[names[k] for k in sorted(layers)]
  for layer in ls:
   options=[]
   for r in lines:
    if r['Net']!=n or r['Couche']!=layer:continue
    a,b=coords(r,'1'),coords(r,'2')
    vec=[j-i for i,j in zip(a,b)]
    u=sum((q-i)*x for q,i,x in zip(p,a,vec))/sum(x*x for x in vec)
    pt=a if u<=0 else b if u>=1 else tuple(i+x*u for i,x in zip(a,vec))
    d=math.dist(p,pt)
    overlap=(diameter[key]+float(r['Largeur_mm']))/2-d
    if overlap>0:options.append((d,pt,overlap))
   assert options,(key,layer)
   d,q,overlap=min(options)
   journal.append([n,*p,layer,*q,d,overlap])
   if d<1e-8:nodes[n,layer].add(p)
   else:
    nodes[n,layer].add(q)
    add((n,layer,p),(n,layer,q),'raccord',d)
 with open('Projections.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net X Y Couche Axe_X Axe_Y Distance_mm Recouvrement_mm'.split());w.writerows(journal)
 return mapping
