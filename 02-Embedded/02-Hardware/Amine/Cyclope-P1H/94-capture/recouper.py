"""Rejeu indépendant sous ngspice pour chaque source et variante de liaison."""
from pathlib import Path
import tempfile,subprocess,csv,re
def lecture(path):
 with open(path) as f:return list(csv.DictReader(f,delimiter=';'))
def cas_ng(rows,r,reg,drop,step,ph):
 # RLC de H64, retours séparés, écrêtage de courant à 300 mA.
 s=['* H94 replay',f'.param r={r} ll=5n cc=1u io=.0128 a=.035 d=.08 mode=0']
 for pin,key in [('feed','V(esp)_min' if reg else 'V(vin)_min'),('bas','V(esp)_min'),('haut','V(esp)_max')]:
  s.append(f'V{pin} {pin} 0 PWL(')
  for i,x in enumerate(rows):
   s.append(f'+ {i}u {x[key]} {i}.99u {x[key]}')
  s.append('+ )')
 s.extend([f'Btarget target 0 V=min(2.716,V(feed)-{drop})','Vd d0 0 1.47276'])
 for rail in ('i','a0'):
  s += [f'Bpass{rail} 0 {rail} I=min(max((V(target)-V({rail}))/.25,0),.3)',
        f'C{rail}bulk {rail}cap 0 1u',f'R{rail}bulk {rail}cap {rail} .01']
 h=Path('../64-masses-nappe/masseH64.cir').read_text()
 h=h[h.index('Ri i i1'):h.index('.options')].replace(' Rser=0','')
 for name,pin,g in [('i','io11','dg15'),('a','av4','ag2'),('d','dv10','dg15')]:
  h=h.replace(f'C{name} {pin} {g} {{cc}} Rser=.02',f'C{name} {pin} c{name} {{cc}}\nRc{name} c{name} {g} .02')
 h=h.replace('{if(mode==2,1,r)}','{r}').replace('{if(mode==3,1,r)}','{r}').replace('{if(mode==1,.01,1Meg)}','1Meg')
 h=h.replace(' 1u 100n',f' {ph}u 100n')
 s+=h.splitlines()
 for k,n in [('io','io11,dg15'),('av','av4,ag2'),('dv','dv10,dg15')]:s.append(f'Bx{k} x{k} 0 V=V({n})')
 s+=['Bmh mh 0 V=.95*V(xio)+V(dg15)-.75*V(haut)',
     'Bml ml 0 V=.25*V(bas)-.05*V(xio)-V(dg15)',
     'Bfrac frac 0 V=(.75*V(haut)+.05-V(dg15))/max(V(xio),1)',
     '.nodeset V(i)=2.71 V(a0)=2.71','.options reltol=0.0001 method=gear','.tran 10n 210u 0 '+str(step)+'n']
 for name in ('io','av','dv','feed','mh','ml','frac'):
  node='x'+name if name in ('io','av','dv') else name
  for op in ('min','max'):s.append(f'.meas tran {name}{op} {op} V({node})')
 for tag,t1,t2 in [('avant',0,20),('pointe',20,125),('fin',125,210)]:
  s.append(f'.meas tran {tag} MIN V(mh) FROM={t1}u TO={t2}u')
 return '\n'.join(s+['.end',''])
def run(files):
 out=[]
 with tempfile.TemporaryDirectory() as tmp:
  p=Path(tmp)/'test.cir'
  for ma,path in files:
   a=lecture(path)
   for test in sorted(set(int(x['test']) for x in a)):
    rows=[x for x in a if int(x['test'])==test and 550<=int(x['debut_us'])<760]
    assert len(rows)==210
    for reg in (0,1):
     for r in (.04,.147106):
      for drop in (.15,.3):
       for step,ph in [(10,1),(5,1),(10,11)]:
        p.write_text(cas_ng(rows,r,reg,drop,step,ph))
        z=subprocess.run(['ngspice','-b',str(p)],capture_output=True,text=True)
        vals={k:float(v) for k,v in re.findall(r'^(\w+)\s+=\s+([-+.\deE]+)\s+at=',z.stdout,re.M)}
        assert len(vals)==17,(z.stderr[:500],z.stdout[-1400:])
        out.append(dict(mA=ma,test=test,reg=reg,r=r,chute=drop,pas_ns=step,phase_us=ph,**vals))
 with open('ng.csv','w') as f:
  w=csv.DictWriter(f,out[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(out)
if __name__=='__main__':
 run([(858,'../07-conversion/formes.csv')])
