import csv,itertools
with open('Budget.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow('VSYS_V Rendement I_33_A Aux_A Limite_A Charge_demandee_A Besoin_systeme_A Demande_totale_A Charge_possible_A Deficit_A Entree_A Depasse_1.307'.split())
 for v,e,(i,a),lim,q in itertools.product([4.1,4.7],[.80,.85,.9],[(.065,.005),(.858,.059)],[.1,.35,.5,.9,1,1.5,2],[0,.3,.64,.8,.96,1]):
  s=i*3.31/(v*e)+a
  c=min(q,max(0,lim-s))
  d=max(0,s-lim)
  u=s+c-d
  assert abs(u-min(lim,s+q))<1e-8
  w.writerow([v,e,i,a,lim,q,s,s+q,c,d,u,int(u>1.307)])
  if e==.85 and i==.858 and q==.8 and lim in [.35,.9,1.5]:print(v,lim,s,s+q,c,d,u)
