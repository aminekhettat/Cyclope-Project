from comparer import read,save,Path,math
from itertools import product
import re
for name in ['V1','V2']:
 bom=read('test-reports/'+name+'/BOM.csv')
 assert len(bom)==len(set(r['Repere'] for r in bom))==166
 for r in bom:
  sch=Path(name,'F%02d.kicad_sch'%int(r['Page'])).read_text()
  a=sch.rindex('(property "Reference" "'+r['Repere']+'"')
  data=sch[a:sch.index('(instances',a)]
  for f,k in [('Value','Valeur'),('MPN','Fabricant_MPN'),('LCSC','JLCPCB'),('Footprint','Empreinte')]:
   v=re.search(r'\(property "'+f+'" "([^"]*)"',data)
   if (v[1] if v else '')!=r[k]:print(name,r['Repere'],k,r[k],v[1] if v else '')
tab=[]
for rail,r,c,v in [('DV',120,1.1,1.575),('AV',150,1.1,2.884),('IO',150,1.6,2.884)]:
 for mult,ext,ua,delta in product([1,2],[0,.47,1,2.2],[0,100,250,300,400],[0,.9]):
  R=r*mult;floor=R*ua*1e-6
  t=R*(c+delta+ext)*math.log((v-floor)/(.09-floor)) if floor<.09 else None
  tab.append(['V2' if delta else 'H227/V1',rail,R,c+delta,ext,ua,floor*1000,t or 'inf',2000-t if t else '-inf',delta*v*10,delta*v*100])
save('Sequence','Carte Rail R_ohm Cpcb_uF Cmodule_uF Retour_uA Final_mV T90_us Marge_us DeltaI100us_mA DeltaI10us_mA',tab)
choice=dict(Entree='C7',Sortie='C8',Coeur='C18',Analogique='C17',IO='C19',Radio='C22',XCLK='origine')
data=read('Impulsions.csv');spectre=read('Spectre.csv')
result=[]
for k,ref in choice.items():
 def pick(d,n,ref):
  return [r for r in d if r['Carte']==n and r['Banque']==k and r['Remplacement_1u']==ref]
 base=pick(data,'V1','origine')
 for n in ('H227','V1','V2'):
  d='V1' if n=='V2' else n
  key=ref if n=='V2' else 'origine'
  spec=pick(spectre,d,key)
  for t in sorted(set(float(r['Tr_ns']) for r in base)):
   pairs=[(x,y) for x,y in zip(pick(data,d,key),base) if float(x['Tr_ns'])==t]
   assert len(pairs)==15
   for x,y in pairs:
    assert all(x[a]==y[a] for a in ('Tr_ns','Fraction','ESR_ohm','ESL_nH','A'))
   gains=[float(y['Pic_mV'])-float(x['Pic_mV']) for x,y in pairs]
   def centre(r):return all(float(r[a])==z for a,z in zip(('Fraction','ESR_ohm','ESL_nH'),(.5,.02,.5)))
   r,=[x for x,y in pairs if centre(x)];s,=[a for a in spec if centre(a)]
   result.append([n,k,key,t,r['Pic_mV'],r['Marge_mV'],r['Energie_ESR_nJ'],s['Fpic_MHz'],s['Zpic_ohm'],s['Z24'],min(gains),max(gains),sum(g>0 for g in gains)])
save('Verdict','Carte Banque Ref_1u Tr_ns Pic_mV Marge_mV Energie_nJ Fpic_MHz Zpic_ohm Z24_ohm GainMin_V1_mV GainMax_V1_mV N_progres',result)
