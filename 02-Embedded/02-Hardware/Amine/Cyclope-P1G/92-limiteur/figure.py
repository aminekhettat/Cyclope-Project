"""Comparer les instants d'autorisation sur la rampe mesurée en simulation."""
import csv
rows=list(csv.DictReader(open('fenetre.csv'),delimiter=';'))
def X(u):return 185+(u-3)*345
with open('fenetre.svg','w') as f:
 def emit(s):print(s,file=f)
 def txt(x,y,t,size=16,fill='#14364a',weight=400):
  emit(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}">{t}</text>')
 emit('<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="475" viewBox="0 0 1040 475" font-family="DejaVu Sans,sans-serif"><rect width="100%" height="100%" fill="white"/>')
 txt(28,42,'À quelle tension USB la broche EN peut-elle autoriser U2 ?',24,weight=700)
 txt(28,75,'Rampe de 0 à 7 V en 2 ms • sans fuite additionnelle • comparaison des seuils montants')
 for k in range(10):
  v=3+.25*k;x=X(v)
  emit(f'<path d="M{x} 125V375" stroke="{("#ce6740" if v==4.75 else "#dae4e9")}" stroke-width="2"/>')
  txt(x-17,113,('%.2f'%v).replace('.',','),14)
 txt(986,113,'V')
 for j,m in enumerate((90,91,92)):
  txt(30,174+85*j,'Lot '+str(m),19,weight=700)
  for l,r in enumerate((1e9,1e6)):
   a=[x for x in rows if all(float(x[k])==v for k,v in dict(modele=m,rh=r,rampe=.002,photo=0).items())]
   assert len(a)==4
   lo=3500*min(float(x['premier']) for x in a)
   hi=3500*max(float(x['dernier']) for x in a)
   y=150+85*j+32*l;c=('#086a70','#8a4281')[l]
   txt(108,y+5,('1 GΩ','1 MΩ')[l],15,c,700)
   emit(f'<path d="M{X(lo)} {y}H{X(hi)}" stroke="{c}" stroke-width="13" stroke-linecap="round"/>')
   for v,off in ((lo,-60),(hi,13)):txt(X(v)+off,y+5,('%.3f'%v).replace('.',','),14,c)
 txt(30,412,'Le trait orange repère 4,75 V. La résistance parasite relie EN à la masse ou à USB5.',16)
 txt(30,442,'Un seuil atteint plus tôt peut autoriser une source encore trop faible. La sortie de U2 reste à mesurer.',16)
 emit('</svg>')
