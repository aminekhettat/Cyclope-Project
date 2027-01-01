"""Plan de recherche hors ligne avec les véritables couches sérigraphie et masque."""
import csv,json,re,subprocess,tempfile
from pathlib import Path
def rows(n):
 return list(csv.reader(open(n+'.csv'),delimiter=';'))[1:]
def keyed(n):return {r[0]:r[1:] for r in rows(n)}
refs=keyed('Reperes');parts=keyed('Implantation');signals=keyed('Reseaux')
data={}
for page,r,val,mpn,code,foot,pose in rows('BOM'):
 side,angle,dist,sx,sy,risk=refs[r]
 side2,x,y,*_=parts[r];assert side==side2
 nets=sorted({n for ref,p,func,t,n in rows('connexions') if ref==r and n not in ['','NC']})
 data[r]=dict(x=round(70+float(x),4),y=round(70-float(y),4),sx=float(sx),sy=float(sy),risk=risk,side=int(side),val=val,code=code,pose=pose,dist=dist,nets=nets,opened=[n for n in nets if n in signals and int(signals[n][0])])
views=[]
with tempfile.TemporaryDirectory() as d:
 for k,h in enumerate('FB'):
  p=Path(d)/'carte.svg'
  subprocess.run(['kicad-cli','pcb','export','svg','--mode-single','--layers',f'{h}.Silkscreen,{h}.Mask,Edge.Cuts','--exclude-drawing-sheet','-o',str(p),'KiCad/Cyclope.kicad_pcb'],check=True)
  s=p.read_text();names=re.findall(r'<g class="stroked-text"><desc>([^<>]+)</desc>',s)
  assert sorted(names)==sorted(r for r,t in data.items() if t['side']==k),(h,names)
  views.append(s[s.index('<g style='):s.rindex('</svg>')])
html=Path('plan.html.in').read_text().replace('@@DATA@@',json.dumps(data,ensure_ascii=False)).replace('@@FRONT@@',views[0]).replace('@@BACK@@',views[1])
html=re.sub(r'[ \t]+$','',html,flags=re.M)
Path('Plan.html').write_text(html)
