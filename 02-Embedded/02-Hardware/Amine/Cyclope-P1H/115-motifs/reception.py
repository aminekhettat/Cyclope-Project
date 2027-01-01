"""Présélection électrique sur un jeu de mesures à 2,8 V. Aucun accès à la carte."""
import csv,math,sys
pins='D0 D1 D2 D3 D4 D5 D6 D7 PCLK HREF VSYNC'.split()
fields='force registre voie Vmin Vmax VOL VOH incertitude_V parasites trames erreurs'.split()
def analyse(rows):
 seen=set()
 for row in rows:
  if set(row)!=set(fields):raise ValueError('colonnes')
  f=int(row['force']);n=row['voie']
  if not 1<=f<=4 or n not in pins or (f,n) in seen:raise ValueError('identification')
  seen.add((f,n))
  if int(row['registre'],16)!=3+64*(f-1):raise ValueError('302C')
  a,b,l,h,u=[float(row[k]) for k in fields[3:8]]
  p,t,e=[int(row[k]) for k in fields[8:]]
  if not all(map(math.isfinite,(a,b,l,h,u))) or not a<=l<h<=b or u<=0 or p<0 or t<=0 or not 0<=e<=t:
   raise ValueError('mesure')
  margin=min(a-.05,5.45-b,.51-l,h-1.97)-u
  yield f,n,round(margin*1000,4),'revoir' if margin<0 or p or e else 'présélection'
 if len(seen)!=44:raise ValueError('jeu incomplet')
if __name__=='__main__':
 if len(sys.argv)==1:
  w=csv.writer(sys.stdout,delimiter=';',lineterminator='\n');w.writerow(fields)
  for f in range(1,5):
   for n in pins:w.writerow([f,format(3+64*(f-1),'02X'),n]+['']*8)
 else:
  with open(sys.argv[1]) as file:r=list(analyse(csv.DictReader(file,delimiter=';')))
  for row in r:print(*row)
  print('Forces à examiner en timing',[f for f in range(1,5) if all(x[-1]=='présélection' for x in r if x[0]==f)])
