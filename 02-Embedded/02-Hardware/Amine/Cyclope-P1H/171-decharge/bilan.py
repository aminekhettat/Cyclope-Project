import re,math,csv
from pathlib import Path
out=[]
for case in ['Normal','Reset','Nappe','Precis','Asym']:
 text=Path(case+'.txt').read_text()
 def mesure(n,k):
  return float(re.search('^'+n+'_'+k+r': .*(?: AT |\)=)([-.0-9e+]+)',text,re.M)[1])
 for n,shift,cn,r,g in [('dv',0,1.1,120,.000040/1.4),('av',1,1.1,150,.000020/2.5+1e-7),('io',2,1.6,150,.002520/2.5+1e-6)]:
  def m(k):return mesure(n,k)
  depart=2000+(0 if case in ['Reset','Asym'] else shift*2000)
  c=cn+int(case in ('Nappe','Precis') or (case=='Asym' and n=='dv'))
  if case in ('Nappe','Precis') and n!='dv':r=300
  tau=c/(1/r+g)
  pred=tau*math.log(m('avant')/.095)
  t=m('s95')*1e6-depart
  print(case,n,round(t,1),round(pred,1),round(m('reste')*1000,3))
  assert 0< t and abs(t/pred-1)<.025
  out.append([case,n,c,r,m('actif'),m('avant'),depart,m('s300')*1e6-depart,t,pred,m('demi'),m('une'),m('deux'),m('reste'),2000-t])
for a,b in zip(out[6:9],out[9:12]):
 assert abs(a[8]-b[8])<2
assert out[-3][8]>out[-2][8] and out[3][8]<out[4][8]
with open('Decharge.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Essai Rail C_uF R_ohm Actif_V Avant_V Ordre_us T300_us T95_us RC95_us V500us V1ms V2ms Max_apres2ms_V Marge2ms_us'.split())
 w.writerows(out)
