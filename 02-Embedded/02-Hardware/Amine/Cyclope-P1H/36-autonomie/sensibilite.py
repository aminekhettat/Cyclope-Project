"""Reclasser sans extrapoler une tolérance garantie à partir des cas LTspice."""
import csv
rows=list(csv.DictReader(open('electrique.csv'),delimiter=';'))
with open('sensibilite.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('arch soc_initial pic_mA n SYS_3200 SYS_3210 SYS_3225'.split())
 for arch in 'RAB':
  for soc in ['0.6','0.8','1.0']:
   for pic in ['500','858']:
    x=[r for r in rows if r['arch']==arch and r['soc_depart']==soc and r['pic_mA']==pic]
    assert len(x)==135
    counts=[sum(int(r['s3200'])==7200 and float(r['Vsys_min'])>v for r in x) for v in [3.2,3.21,3.225]]
    assert counts[0]==sum(int(r['s3200'])==7200 for r in x)
    w.writerow([arch,soc,pic,len(x),*counts])
with open('garde.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('seuil_V R_total_max_mOhm R_hors_faisceau_30 R_hors_faisceau_50 R_hors_faisceau_70'.split())
 for v in [3.15,3.20,3.21,3.225]:
  r=1e3*(3.32-v)*v*.84/(.858*3.3)
  w.writerow([v,*[round(r-x,3) for x in [0,30,50,70]]])
