import csv
def lirecsv(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def export(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
variants=[('H70',100,29,16,824.1),('X0',100,29,16,918.225),('X2.5',102.5,29.8,16.4,975.625),('X3',103,30,17,985.4),('X5',105,30,17,1024.5),('X5.5',105.5,30,17,1034.275),('X6',106,30,17,1044.05)]
for tag,L,H,E,A in variants:
 ref=next(r for r in lirecsv('../72-wroom/'+('surfaces' if tag in ('H70','X0') else 'usb')) if r['Cas'] in [tag,tag+'_J0.55_bloc'])
 assert float(ref['Aire_PCB'])==A and float(ref['Longueur_coque'])==L
plates=[('sans',0,0,0,0),('plan',32,16,.50,240),('mince',32,16,.30,240),('courte',25,13,.50,187.5),('compacte',25,13,.30,187.5)]
def metal(pl,E,worst=False):
 n,l,h,t,a=pl
 if not t:return 0
 d=.1 if worst else 0
 t+=.03 if worst else 0
 return (l+d+6+max(0,E-16-.3)+d-t)*(h+d)*t*(2.73 if worst else 2.7)/1000
