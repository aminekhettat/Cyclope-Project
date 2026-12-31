"""Modifier les huit passifs dans le schéma, la bibliothèque et la carte."""
from pathlib import Path
import csv,shutil,sys
def lire(p):return list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))
src=Path('../64-reprise/KiCad/Reserve')
old={x['Repère']:x for x in lire('../64-reprise/nomenclature.csv')}
choix={'R201':'R120','R205':'R102','R206':'R102','R208':'R102','R209':'R102','R210':'R102','R301':'R23','R302':'R23'}
def produire(mode):
 dst=Path('KiCad')/mode
 shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
 def modifier(s,pcb=False):
  for ref,cible in choix.items():
   if mode=='Inter' and ref in ('R201','R205','R206'):cible='R23' if ref=='R201' else 'R122'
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
  p.write_text(out.replace('P1G-64','P1G-71 '+mode).replace('Révision 64','Révision 71 '+mode))
 p=dst/'Principal.kicad_pcb'
 p.write_text(modifier(p.read_text(),True))
if __name__=='__main__':
 for m in ['Inter','Filtre']:produire(m)
