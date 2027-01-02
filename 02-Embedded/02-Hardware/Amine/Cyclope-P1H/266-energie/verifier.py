import csv
def read(p):
 with open(p+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def portion(file,a,b,extra=None):
 return [r for r in read(file) if float(list(r.values())[0])==a and float(list(r.values())[1])==b and (extra is None or r['Element'] in extra)]
p=read('Port')
assert len(p)==len(read('Precision'))==9 and max(float(r['Max_delta_uJ']) for r in read('Precision'))<5e-6
out=[]
for d in p:
 a,b=map(float,list(d.values())[:2])
 store=sum(float(d[k+'_uJ']) for k in ('Lsrc','L1','Lliaison','Cin','Cout','Cradio'))
 joule=sum(float(d[k+'_uJ']) for k in ('Rsrc','RL1','Rliaison','ESRin','ESRout','ESRradio','PontPG'))
 load=float(d['Aux_uJ'])+float(d['Radio_uJ'])
 residual=float(d['Residuel_uJ'])
 assert abs(float(d['Source_uJ'])-store-joule-load-residual)<1e-8
 out.append([a,b,float(d['Source_uJ']),load,store,joule,residual])
 if a>=600 and b<=700 and (a,b) in [(603,625),(625,650),(650,700)]:
  src,=portion('../255-source/Energie',a,b)
  assert abs(float(src['Source_uJ'])-float(d['Source_uJ']))<1e-8
  assert abs(sum(float(src[k+'_uJ']) for k in ('Amont','Aller','Retour'))-float(d['Rsrc_uJ']))<1e-8
  bob=portion('../254-bobine/Pertes',a,b,('LX','L1'))
  assert len(bob)==2 and abs(sum(float(u['E_uJ']) for u in bob)-float(d['RL1_uJ']))<1e-7
  port,=portion('../259-liaison/Charge',a,b)
  assert abs(float(port['Joule_uJ'])-float(d['Rliaison_uJ']))<1e-6
for k in range(2,7):
 assert abs(sum(r[k] for r in out[2:7])-out[7][k])<1e-7
with open('Bilan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('De_us A_us Source_uJ Charges_uJ Stockage_uJ Dissipation_externe_uJ Residuel_uJ'.split());w.writerows(out)
for r in out[-3:]:print(r)
