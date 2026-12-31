"""Modifier les rappels dans le schéma, la bibliothèque et la carte."""
from pathlib import Path
import csv,shutil,sys
def lire(p):return list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))
src=Path('../71-rappels/KiCad/Filtre')
old={x['Repère']:x for x in lire('../71-rappels/nomenclature.csv')}
config={'Limite':{'R401':'R109'},'Eco':{'R401':'R23','R301':'R109','R208':'R122'},'Marge':{'R401':'R120'}}
def produire(mode):
 choix=config[mode]
 dst=Path('KiCad')/mode
 shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
 def modifier(s,pcb=False):
  for ref,cible in choix.items():
   cle='(property "Reference" "'+ref+'"'
   if cle not in s:continue
   a,b=s.split(cle)
   assert '(property "Value" "'+old[ref]['Valeur']+'"' in b[:500]
   for champ in (['Valeur'] if pcb else ['Valeur','LCSC','MPN']):
    b=b.replace('"'+old[ref][champ]+'"','"'+old[cible][champ]+'"',1)
   s=a+cle+b
  return s
 for p in [*dst.glob('*.kicad_sch'),dst/'GEN3.kicad_sym']:
  out=''.join(modifier(x) for x in p.read_text().splitlines(keepends=True))
  p.write_text(out.replace('P1G-71 Filtre','P1G-72 '+mode).replace('Révision 71 Filtre','Révision 72 '+mode))
 p=dst/'Principal.kicad_pcb'
 p.write_text(modifier(p.read_text(),True))
if __name__=='__main__':
 for m in config:produire(m)
