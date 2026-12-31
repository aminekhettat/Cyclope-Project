from pathlib import Path
import shutil,re,uuid,pcbnew as k
src=Path('../85-interdit')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
for sub,bom,change in [('', 'nomenclature.csv',dict(R7='330 0402WGF3300TCE C25104',R27='68 0402WGF680JTCE C25131',C4='3n3 GRM1555C1H332JE01D C1518207')),('Marge','nomenclature-Marge.csv',dict(R42='2k2 0402WGF2201TCE C25879',C41='10n CL05B103KA5NNNC C318576'))]:
 folder=Path('KiCad')/sub
 old={}
 with open(bom,'w',encoding='utf-8-sig') as f:
  for line in (src/bom).read_text(encoding='utf-8-sig').splitlines():
   t=line.split(';')
   if t[0] in change:
    old[t[0]]=t[1:4];t[1:4]=change[t[0]].split()
    if not sub and t[0]=='R7':t[-1]='RUN EMIT'
   print(';'.join(t),file=f)
   if not sub and t[0]=='D4':print(line.replace('D4;','D5;').replace('DT TIMER','EN EMIT'),file=f)
 for p in [*folder.glob('*.kicad_sch'),*folder.glob('*.kicad_sym')]:
  data=p.read_text().replace('P1G-85','P1G-86').replace('85    J4.6','86    J4.6').replace('Verrou 85 uniquement','Verrou 86 uniquement').replace('Principale 85','Principale 86').replace('Révision 85','Révision 86')
  lines=data.splitlines(True)
  with p.open('w') as f:
   for j,l in enumerate(lines,1):
    for r in change:
     if ('"'+r+'"' in l if sub else r+'_F7"' in l):
      for x,y in zip(old[r],change[r].split()):l=l.replace('"'+x+'"','"'+y+'"')
    if not sub:l=l.replace('(label "EN"(at 365.76 116.84','(label "EMIT"(at 365.76 116.84')
    f.write(l)
    if not sub and l.startswith('(symbol "') and 'D4_F7"' in l:f.write(l.replace('D4','D5'))
    if p.name=='Protege.kicad_sch' and j==272:
     part=''.join(lines[267:272]).replace('D4','D5').replace('"DT"','"EN"').replace('"TIMER"','"EMIT"')
     part=re.sub(r'\((xy|at) ([\d.]+) ([\d.]+)',lambda m:f'({m[1]} {float(m[2])+144.78:.3f} {float(m[3])-53.34:.3f}',part)
     f.write(re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+str(uuid.uuid5(uuid.NAMESPACE_URL,'Cyclope/86/'+m[1]))+'"',part))
p=folder/'Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
for r in change:b.FindFootprintByReference(r).SetValue(change[r].split()[0])
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
