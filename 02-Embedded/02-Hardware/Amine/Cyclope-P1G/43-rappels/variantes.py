"""Comparer sur une copie de la carte. Les pistes et zones restent identiques."""
import pcbnew as k,shutil,sys,subprocess,re,csv
from pathlib import Path
src=Path('../42-charge/KiCad/Charge')
parts={'1k':('C11702','0402WGF1001TCE'),'680':('C25130','0402WGF6800TCE'),'10k':('C25744','0402WGF1002TCE')}
def creer(n,folder,u,s):
 d=Path(folder)/n
 shutil.copytree(src,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
 for r,v,idx in [('R102',u,'02'),('R402',s,'05')]:
  c,m=parts[v]
  for file in [f'F{idx}.kicad_sch','GEN3.kicad_sym']:
   p=d/file
   p.write_text('\n'.join(l.replace('"10k"','"'+v+'"').replace('C25744',c).replace('0402WGF1002TCE',m) if '"GEN3:'+r+'"' in l or l.startswith('(symbol "'+r+'"') else l for l in p.read_text().split('\n')))
 path=d/'Principal.kicad_pcb'
 cfg=path.with_suffix('.kicad_pro');raw=cfg.read_bytes()
 b=k.LoadBoard(str(path))
 for r,v in [('R102',u),('R402',s)]:
  f=b.FindFootprintByReference(r);f.SetValue(v)
  for field in f.GetFields():
   if field.GetName() in ('MPN','LCSC'):field.SetText(parts[v][int(field.GetName()=='MPN')])
 k.SaveBoard(str(path),b);cfg.write_bytes(raw)
 subprocess.run(['kicad-cli','sch','erc','--exit-code-violations','-o',n+'-erc.rpt',path.with_suffix('.kicad_sch')],check=True)
 subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity','-o',n+'-drc.rpt',path],check=True)
 report=Path(n+'-drc.rpt').read_text()
 assert list(map(int,re.findall(r'Found (\d+)',report)))==[0,25,0]
def main():
 for n,u,s in [('R1000','1k','1k'),('R680','680','680'),('Mixte','680','1k')]:
  creer(n,sys.argv[1],u,s)
if __name__=='__main__':main()
