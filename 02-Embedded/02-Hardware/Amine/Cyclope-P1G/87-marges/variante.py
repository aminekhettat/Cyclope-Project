"""Repartir des deux cartes routées du lot 86."""
from pathlib import Path
import shutil,re,uuid,pcbnew as k
src=Path('../86-isolement')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
for sub,bomfile,change in [('', 'nomenclature.csv',dict(R9='10k 0402WGF1002TCE C25744')),('Marge','nomenclature-Marge.csv',dict(R41='10k 0402WGF1002TCE C25744',R42='4k7 0402WGF4701TCE C25900',C41='3n3 GRM1555C1H332JE01D C1518207'))]:
 d=Path('KiCad')/sub
 old={}
 with open(bomfile,'w',encoding='utf-8-sig') as f:
  for line in (src/bomfile).read_text(encoding='utf-8-sig').splitlines():
   t=line.split(';')
   if t[0] in change:
    old[t[0]]=t[1:4];t[1:4]=change[t[0]].split()
   print(';'.join(t),file=f)
 for p in [*d.glob('*.kicad_sch'),*d.glob('*.kicad_sym')]:
  data=p.read_text().replace('P1G-86','P1G-87').replace('86    J4.6','87    J4.6').replace('Verrou 86 uniquement','Verrou 87 uniquement').replace('Principale 86','Principale 87').replace('Révision 86','Révision 87')
  with p.open('w') as f:
   for l in data.splitlines(True):
    for r in change:
     if ('"'+r+'"' in l if sub else r+'_F7"' in l):
      for x,y in zip(old[r],change[r].split()):l=l.replace('"'+x+'"','"'+y+'"')
    f.write(l)
 p=d/('Principal.kicad_pcb' if sub else 'Protege.kicad_pcb')
 b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
 def ref(n):return b.FindFootprintByReference(n)
 for r in change:ref(r).SetValue(change[r].split()[0])
 if not sub:
  for t in b.GetDrawings():
   if isinstance(t,k.PCB_TEXT) and t.GetText()=='86':t.SetText('87')
  k.SaveBoard(str(p),b);cfg.write_bytes(raw)
lib=d/'GEN3.kicad_sym'
sch=d/'F03.kicad_sch'
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
s=sch.read_text()
bom=Path(bomfile).read_text(encoding='utf-8-sig').rstrip()
for old,new,v,code,mpn,conn,x,y,bx,by,deg in [
 ('C41','C42','10n','C318576','CL05B103KA5NNNC',['SYS','INH'],368.3,218.44,120.05,72.73,-90)]:
 q=old=='Q101'
 lines=(d/('F02.kicad_sch' if q else 'F03.kicad_sch')).read_text().splitlines()
 i=next(i for i,l in enumerate(lines) if l.startswith('(symbol(lib_id "GEN3:'+old+'"'))
 block='\n'.join(lines[i-len(conn)*2:i+1])
 xx,yy=map(float,re.search(r'\(at ([\d.]+) ([\d.]+)',lines[i]).groups())
 def change(t):
  t=t.replace(old,new)
  for a,c in zip(['2N7002','C8545','2N7002'] if q else ['3n3','C1518207','GRM1555C1H332JE01D'],[v,code,mpn]):
   t=t.replace('"'+a+'"','"'+c+'"',1)
  t=t.replace('2N7002','DMG1012T-7')
  return t.replace("SOT-23","SOT-523")
 template=next(l for l in lib.read_text().splitlines() if l.startswith('(symbol "'+old+'"'))
 lib.write_text(lib.read_text().rstrip()[:-1]+'\n'+change(template)+')')
 s=s.replace('(lib_symbols ','(lib_symbols '+change(template).replace('(symbol "','(symbol "GEN3:',1)+'\n',1)
 part=change(block)
 if q:
  part=part.replace('"GATE"','"INH"').replace('"CE_N"','"DRAIN"').replace('910d5ec5-cab5-5ff9-aa60-79793c206de8','66d50b34-194d-5e16-a5c2-e77a763b86f6')
 else:
  part=part.replace('(label "RUN_EN"', '(global_label "SYS"(shape bidirectional)' if new=='C42' else '(label "RUN_EN"').replace('(global_label "GND"(shape bidirectional)','(label "'+conn[1]+'"')
 part=re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+str(uuid.uuid5(uuid.NAMESPACE_URL,'Cyclope/87/'+new+m[1]))+'"',part)
 part=re.sub(r'\((xy|at) ([\d.]+) ([\d.]+)',lambda m:'('+m[1]+' '+str(round(float(m[2])+x-xx,3))+' '+str(round(float(m[3])+y-yy,3)),part)
 s=s.rstrip()[:-1]+'\n'+part+')'
 ident=re.search(r'\(symbol\(lib_id .*?\(uuid "([^"]+)"',part)[1]
 if q:
  fp=k.FootprintLoad('/usr/share/kicad/footprints/Package_TO_SOT_SMD.pretty','SOT-523')
  fp.SetFPID(k.LIB_ID('Package_TO_SOT_SMD','SOT-523'))
 else:fp=ref(old).Duplicate()
 b.Add(fp);fp.SetReference(new);fp.SetValue(v)
 fp.SetOrientationDegrees(deg);fp.SetPosition(xy(bx,by));fp.Reference().SetVisible(False)
 fp.SetPath(k.KIID_PATH(ref('R41').GetPath().AsString().rsplit('/',1)[0]+'/'+ident))
 fp.SetSheetfile('F03.kicad_sch');fp.SetSheetname(ref('R41').GetSheetname())
 for j,n in enumerate(conn,1):
  pad=fp.FindPadByNumber(str(j));pad.SetNet(nets[n]);print(new,n,k.ToMM(pad.GetPosition()))
 bom+='\n'+';'.join([new,v,mpn,code,'Package_TO_SOT_SMD:SOT-523' if q else 'Capacitor_SMD:C_0402_1005Metric',' '.join(str(j)+'='+nets[n].GetNetname() for j,n in enumerate(conn,1))])
sch.write_text(s)
Path('nomenclature-Marge.csv').write_text(bom+'\n',encoding='utf-8-sig')
if Path('routes.py').exists():exec(Path('routes.py').read_text())
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
