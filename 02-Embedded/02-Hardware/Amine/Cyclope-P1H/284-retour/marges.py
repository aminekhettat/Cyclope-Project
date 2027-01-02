"""Borne de prise locale idéale, sous les charges et hypothèses de H272."""
import csv,itertools
def save(f,h,data):
 with open(f+'.csv','w') as stream:
  w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(data)
with open('../272-feedback/Plages.csv') as f:src=list(csv.DictReader(f,delimiter=';'))
assert len(src)==680
summary=[];cases=[]
for fab,mesh,prec in itertools.product('JP',['Fin','Large'],'01'):
 rows=[r for r in src if (r['Fab'],r['Maille'],r['Precision'])==(fab,mesh,prec)]
 assert len(rows)==85
 for r in rows:
  d=float(r['Haut_mV'])
  cases.append([fab,mesh,prec,r['Coin'],r['Profil'],r['Phase'],r['USB_A'],r['Statut_H232'],d,float(r['Marge_reset_mV'])-d,float(r['Marge_basse_mV'])-d,float(r['Marge_haute_mV'])+d])
 for ok in (False,True):
  sub=[r for r in cases if r[:3]==[fab,mesh,prec] and (not ok or r[7]=='OK')]
  summary.append([fab,mesh,prec,'Filtre' if ok else 'Tous',len(sub),min(r[9]+r[8] for r in sub),*[min(r[i] for r in sub) for i in [9,10,11]],max(r[8] for r in sub)])
save('Local','Fab Maille Precision Coin Profil Phase USB_A Statut_H232 Prise_mV Reset_mV Bas_mV Haut_mV',cases)
save('Synthese','Fab Maille Precision Cas N Reset_initial_mV Reset_local_mV Bas_local_mV Haut_local_mV Perte_max_mV',summary)
out=[]
for fault,c in [('via_R9',38.2),('via_commun',11.05)]:
 for start,i,ratio in itertools.product([3.3,3.415],[.1,.5,1.],[.5,1.,2.]):
  cf=c*ratio
  out.append([fault,start,i,cf,cf*(3.6-start),cf*(3.6-start)/i,cf*(5.5-start)/i,cf*(5.9-start)/i])
save('Charge','Defaut Depart_V Excedent_A C_uF Q36_uC t36_us t55_us t59_us',out)
print(min(r[6] for r in summary),min(r[7] for r in summary),min(r[8] for r in summary))
