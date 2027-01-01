"""Calcul continu au connecteur, une charge unique à la fois, sans retour GND."""
import csv
def rows(name):
 with open(name+'.csv') as stream:return list(csv.reader(stream,delimiter=';'))[1:]
nets={(r,p):n for r,p,_,_,n in rows('connexions')}
values={r:v for _,r,v,*_ in rows('BOM')}
out=[['Sortie','J2','Cuivre_C','Charge_unique_mA','Ron_hypothese_mOhm','Perte_amont_mV','Perte_sortie_mV','Perte_interrupteur_mV','Dissipation_interrupteur_mW','J2_mV']]
for dest,pin,driver,src,up,down,adc,measure in [
 ('AVDD','21','U152','AL2','R36','R26','ADC_A','MesureAL2'),
 ('DOVDD','14','U151','AL1','R35','R37','ADC_IO','Mesure'),
 ('DVDD','15','U153',None,None,None,None,None)]:
 assert nets['J2',pin]==dest==nets[driver,'6' if src else '5']
 if src:
  assert nets[driver,'1']==nets[up,'1']==src
  assert nets[up,'2']==nets[down,'1']==adc and nets[down,'2']=='GND'
  assert values[up]==values[down]=='10k'
  assert values[driver]=='TPS22917DBVR'
  before={(int(t),int(i)):float(loss) for t,i,_,loss,*_ in rows(measure)}
 r=next(row for row in rows(dest) if row[0]=='J2.'+pin)
 for t,index in [(20,1),(70,2)]:
  for i in [0,25,50,100,150,200]:
   pre=before[t,i] if src else 0
   post=float(r[index])*i/1000
   for ron in ([0,100,200] if src else [0]):
    switch=i*ron/1000
    v=(2800 if src else 1500)-pre-post-switch
    assert 0<v<=(2800 if src else 1500)
    out.append([dest,pin,t,i,ron if src else 'NA',pre,round(post,5),switch,round(i*switch/1000,5),round(v,5)])
assert len(out)==85
with open('Camera.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(out)
