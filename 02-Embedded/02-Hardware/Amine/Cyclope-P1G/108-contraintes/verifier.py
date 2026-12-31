"""Audit des PCB P1G. Sans option, contrôle bloquant des cartes passées en arguments."""
from pathlib import Path
import argparse,sys,csv,re,pcbnew as k
from collections import Counter
def ecrire(f,header,rows):
 with open(f,'w',encoding='utf-8-sig',newline='') as h:
  w=csv.writer(h,delimiter=';',lineterminator='\n');w.writerow(header);w.writerows(rows)
def format_us(nom):
 # Le suffixe Metric décrit la même pièce dans une autre unité.
 n=nom.split('Metric')[0]
 m=re.search(r'(?:^|[_-]|^R)(01005|[0-9]{4})(?=_|$|[A-Z])',n)
 if not m:return ''
 return m[1]
def statut(fmt):
 if not fmt:return 'hors série'
 if fmt in ('0402','0603','0805','1206'):return 'admis'
 if fmt in ('01005','0201','1210','1812','2010','2512'):return 'écart'
 return 'à identifier'
def analyse(f):
 b=k.LoadBoard(str(f))
 layers=b.GetCopperLayerCount()
 assert layers>=2
 cas=[];ecarts=[]
 for obj in b.GetFootprints():
  nom=str(obj.GetFPID().GetLibItemName())
  code=format_us(nom)
  ref=obj.GetReference()
  verdict=statut(code)
  if not code and re.fullmatch(r'[RC]\d+',ref):verdict='à identifier'
  if verdict in ('écart','à identifier'):ecarts.append(ref+' '+(code or nom))
  cas.append([str(f),ref,nom,code,verdict])
 return [str(f),layers,len(cas),sum(x[-1]=='admis' for x in cas),', '.join(sorted(ecarts)),'NON' if layers>4 or ecarts else 'OUI'],cas
def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('--inventaire',action='store_true')
 parser.add_argument('pcb',nargs='*',type=Path)
 opt=parser.parse_args()
 if opt.inventaire and opt.pcb:parser.error('Choisir inventaire ou contrôle ciblé')
 if not opt.inventaire and not opt.pcb:parser.error('Préciser les cartes à vérifier')
 files=sorted(Path('..').glob('*-*/**/*.kicad_pcb')) if opt.inventaire else opt.pcb
 if not files:raise RuntimeError('Aucune carte')
 tab=[];detail=[]
 for f in files:
  row,lines=analyse(f);tab.append(row);detail.extend(lines)
  if not opt.inventaire:print(*row)
 if opt.inventaire:
  ecrire('cartes.csv',['Carte','Couches_Cu','Empreintes','Formats_admis','Écarts_format','Deux_limites_respectées'],tab)
  ecrire('formats.csv',['Carte','Repère','Empreinte','Format_US','État'],detail)
  print(len(tab),Counter(r[1] for r in tab),Counter(r[-1] for r in tab))
  print(Counter(r[2] for r in detail if r[-1] in ('écart','à identifier')))
  return 0
 return int(any(r[-1]=='NON' for r in tab))
if __name__=='__main__':sys.exit(main())
