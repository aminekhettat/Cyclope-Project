from pathlib import Path
import subprocess,shutil,csv,re
for label,ref,code,mpn in [('Court','22','C25092','0402WGF220JTCE'),('Limite','68','C25131','0402WGF680JTCE'),('Flanc100','330','C25104','0402WGF3300TCE'),('Flanc','330','C25104','0402WGF3300TCE')]:
 flanc=label.startswith('Flanc')
 source=Path('../18-integration/KiCad' if flanc else '../14-commandes/KiCad')
 name='Protege' if flanc else 'Touches'
 dest=Path('KiCad')/label
 dest.mkdir(parents=True,exist_ok=True)
 shutil.copytree(source/'Boutons.pretty',dest/'Boutons.pretty',dirs_exist_ok=True)
 for f in source.iterdir():
  if f.is_dir() or f.suffix not in ['.kicad_pro','.kicad_sym','.kicad_sch','.kicad_pcb',''] or f.name.startswith('.'):continue
  s=f.read_text()
  if flanc:s=s.replace('4k7',ref).replace('C25900',code).replace('0402WGF4701TCE',mpn)
  else:
   if f.suffix=='.kicad_sch':s=s.replace('"1k" (at 144.78','"'+ref+'" (at 144.78')
   n=1
   s=s.replace('"1k"','"'+ref+'"',n).replace('C11702',code,1).replace('0402WGF1001TCE',mpn,1)
  if label=='Flanc100':
   s=s.replace('"10n" (at 50.8','"100n" (at 50.8').replace('"10n"','"100n"',1).replace('C318576','C1525',1).replace('CL05B103KA5NNNC','CL05B104KO5NNNC',1)
  (dest/f.name).write_text(s.replace('P1G-18','P1G-21').replace('P1G-14','P1G-21'))
 bom=source/'bom-Protege.csv' if flanc else source.parent/'nomenclature.csv'
 rows=list(csv.reader(bom.open(),delimiter=';'))
 for r in rows:
  if r[0]=='R1':r[1:4]=[ref,mpn,code]
  if r[0]=='C1' and label=='Flanc100':r[1:4]=['100n','CL05B104KO5NNNC','C1525']
 with open(label+'.csv','w') as stream:csv.writer(stream,delimiter=';').writerows(rows)
 for typ,op,options in [('sch','erc',[]),('pcb','drc',['--schematic-parity','--all-track-errors'])]:
  subprocess.run(['kicad-cli',typ,op,*options,'--exit-code-violations','-o',label+'-'+op+'.rpt',str(dest/(name+'.kicad_'+typ))],check=True)
 subprocess.run(['kicad-cli','sch','export','pdf','-o',label+'.pdf',str(dest/(name+'.kicad_sch'))],check=True)
