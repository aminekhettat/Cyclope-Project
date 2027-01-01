from controle import *
from collections import Counter
m=run('mixte',16)
base={x['Repère imprimé']:x['Code'] for x in read('../68-isolement-usb/reperes') if x['Type']=='Composant'}
assert len(base)==120 and len(set(base.values()))==50
cat={x['code']:x for x in read('catalogue')}
assert all(r['attendu']==r['lu'] and r['etat']=='InStock' for r in cat.values())
d=.0035;cases=[];changes=[]
for detector,ov in itertools.product((0,1),(0,1)):
 case=('H79' if detector else 'H68')+(' OV10k2' if ov else ' OV34k8')
 h0,l0,extra=(12100,1200,0) if detector else (49900,4990,330)
 ovtotal=13140 if ov else 44800
 hmin=h0*(1-d)+extra*.98;lmax=l0*(1+d)
 vlimit=.405*.98*.95*(1+hmin/lmax)-25e-9*hmin
 rmax=1/(1/(h0*(1+d)+extra*1.02+lmax)+1/(34900*(1+d))+1/(ovtotal*(1+d)))
 current=5.5*(1/(hmin+l0*(1-d))+1/(34900*(1-d))+1/(ovtotal*(1-d)))+225e-9
 def delay(leak):
  eq=rmax*(leak+25e-9)
  return round(1e6*(t-rmax*470e-9*math.log((5.5-eq)/(vlimit-eq))),3)
 parts=base.copy()
 if detector:
  parts.update(R681='C281773',R683='C852606')
  del parts['R682']
 if ov:parts.update(R17='C852479',R18='C852709')
 refs=['R681','R682','R683','R17','R18']
 for ref in refs:changes.append(dict(cas=case,ref=ref,code=parts.get(ref,''),MPN=cat[parts[ref]]['attendu'] if ref in parts else 'absente'))
 def cost(key):return round(sum(float(cat[parts[ref]][key]) for ref in refs if ref in parts),5)
 cases.append(dict(cas=case,poses=len(parts),references=len(set(parts.values())),min_USD=cost('min_USD'),max_USD=cost('max_USD'),ponts_uA=round(1e6*current,3),reste_uA=round(2500-1e6*current,3),iso_100_us=delay(.0001),iso_200_us=delay(.0002)))
 if not ov:continue
 r=1/(1/(hmin+lmax)+1/(34900*(1+d))+1/(ovtotal*(1+d)))
 off=25e-9*lmax/(hmin+lmax)*r
 for x in m:
  if int(x['option'])!=detector:continue
  dt=min(t,float(x['lag']));c=470e-9
  v=off+(x['initial']-off)*math.exp(-dt/(r*(12e-6+c)))
  eq=off+float(x['rev'])*r
  end=eq+(v-eq)*math.exp(-(t-dt)/(r*c))
  x.update(err_mV=round(1000*(end-x['fin']),6),ok=x['echant']<.405*.98*.95)
  assert abs(x['err_mV'])<2 and x['ok']==(end<vlimit) and x['input']<current
save('mixte',m);save('variantes',cases);save('delta',changes)
print(Counter((x['option'],x['ok']) for x in m))
for fn in ['drc','drc-020']:
 s=Path(fn+'.rpt').read_text()
 assert '** Found 0 DRC violations **' in s and '** Found 10 unconnected pads **' in s
assert len(read('serigraphie'))==6 and len(read('parite'))==4
assert [int(x['Résultat']) for x in read('parite')]==[10,0,0,0]
