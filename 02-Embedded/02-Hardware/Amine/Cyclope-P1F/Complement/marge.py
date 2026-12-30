import csv,itertools,math
from pathlib import Path
def table(path,head,rows):
 with open(path+'.csv','w',encoding='utf-8-sig') as f:
  w=csv.writer(f,delimiter=';')
  w.writerow(head.split())
  w.writerows(rows)
def sweep():
 for vb,r,eta,i in itertools.product([2.9,3,3.2,3.4,3.7,4.2],[.1,.25,.4,.55],[.8,.85,.9],[.762,.858,1.03]):
  p=3.31*i/eta
  # hypothese auxiliaires 54 mA + 5 mA
  a=vb-r*.059
  delta=a*a-4*r*p
  v=(a+math.sqrt(delta))/2 if delta>=0 else None
  seuil=2.3+r*(.059+p/2.3)
  yield [vb,r,eta,i,round(v,5) if v else '',round((vb-v)/r,5) if v else '',round(seuil,5),('marge' if v>=2.3 else 'hors plage 2 A') if v else 'pas de solution']
s=list(sweep())
table('Batterie','V_ouvert R_ohm Rendement I_33_A Vin_V I_pack_A V_ouvert_pour_2.3V Statut',s)
print(len(s),sum(x[-1]!='marge' for x in s))
for x in s:
 if x[1]==.55 and x[2]==.85 and x[3]==.858: print(x)
for tol in [.001,.01]:
 print(tol,[.5*(1+511*(1+c*.01)/(91*(1-c*tol))) for c in (-1,1)])
