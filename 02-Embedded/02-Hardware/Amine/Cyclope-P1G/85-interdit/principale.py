"""Adapter la feuille 03 et intégrer le blocage local au récepteur du lot 84."""
import pcbnew as k,shutil,re,uuid
from pathlib import Path
src=Path('../84-recepteur/KiCad/Marge');d=Path('KiCad/Marge')
shutil.copytree(src,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
lib=d/'GEN3.kicad_sym'
sch=d/'F03.kicad_sch'
for p in [lib,*d.glob('*.kicad_sch')]:
 p.write_text(p.read_text().replace('P1G-84','P1G-85').replace('Révision 84','Révision 85').replace('"ARM"','"INH"'))
p=d/'Principal.kicad_pcb'
p.write_text(p.read_text().replace('/ARM"','/INH"').replace('"ARM"','"INH"'))
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def ref(n):return b.FindFootprintByReference(n)
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
prefix='/03  Conversion et verrou déporté/'
n=k.NETINFO_ITEM(b,prefix+'DRAIN');b.Add(n)
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
s=sch.read_text()
bom=Path('../84-recepteur/nomenclature-Marge.csv').read_text(encoding='utf-8-sig').replace('TP41;ARM;','TP41;INH;').replace('/ARM','/INH').rstrip()
for old,new,v,code,mpn,conn,x,y,bx,by,deg in [
 ('Q101','Q2','DMG1012T','C20512','DMG1012T-7',['INH','GND','DRAIN'],208.28,218.44,119.25,76.9,180),
 ('R41','R42','10k','C25744','0402WGF1002TCE',['SYS','INH'],128.27,218.44,116.02,74.76,0),
 ('R41','R43','22','C25092','0402WGF220JTCE',['RUN_EN','DRAIN'],288.29,218.44,116.57,75.9,0)]:
 q=old=='Q101'
 lines=(d/('F02.kicad_sch' if q else 'F03.kicad_sch')).read_text().splitlines()
 i=next(i for i,l in enumerate(lines) if l.startswith('(symbol(lib_id "GEN3:'+old+'"'))
 block='\n'.join(lines[i-len(conn)*2:i+1])
 xx,yy=map(float,re.search(r'\(at ([\d.]+) ([\d.]+)',lines[i]).groups())
 def change(t):
  t=t.replace(old,new)
  for a,c in zip(['2N7002','C8545','2N7002'] if q else ['5k1','C25905','0402WGF5101TCE'],[v,code,mpn]):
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
  part=part.replace('(label "RUN_EN"', '(global_label "SYS"(shape bidirectional)' if new=='R42' else '(label "RUN_EN"').replace('(global_label "GND"(shape bidirectional)','(label "'+conn[1]+'"')
 part=re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+str(uuid.uuid5(uuid.NAMESPACE_URL,'Cyclope/85/'+new+m[1]))+'"',part)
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
 bom+='\n'+';'.join([new,v,mpn,code,'Package_TO_SOT_SMD:SOT-523' if q else 'Resistor_SMD:R_0402_1005Metric',' '.join(str(j)+'='+nets[n].GetNetname() for j,n in enumerate(conn,1))])
s=s.rstrip()[:-1]+'\n(text "85    J4.6 et TP41 = INH    /    Verrou 85 uniquement    /    R42 impose l’arrêt par défaut sous SYS."(at 24 198 0)(effects(font(size 2.1 2.1))(justify left))(uuid "6abd35a4-c119-4c70-946a-2629643f1cd1")))'
sch.write_text(s)
Path('nomenclature-Marge.csv').write_text(bom+'\n',encoding='utf-8-sig')
if Path('routes.py').exists():exec(Path('routes.py').read_text())
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
