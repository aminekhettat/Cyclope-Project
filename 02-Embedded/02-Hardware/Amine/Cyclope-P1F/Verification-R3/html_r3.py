from pathlib import Path
import csv,html
d=Path('Cyclope-P1F/Documents-R3')
out='''<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Cyclope GEN3 – P1F R3</title><style>body{max-width:49rem;margin:auto;padding:1.5rem;font:1.1rem/1.6 system-ui;color:#162d40}a{color:#005a70}h1,h2,h3,h4{line-height:1.25}h2{border-top:3px solid #006970;padding-top:1rem}h3{color:#125467}li{margin-bottom:.55rem}a:focus{outline:3px solid #ac4500}@media print{nav,.retour{display:none}h2{break-before:page}h3,h4{break-after:avoid}}</style><h1>Cyclope GEN3 – P1F R3</h1><nav aria-label="Sommaire" id="sommaire"><ol>'''
pages=[p.read_text().splitlines() for p in sorted(d.glob('*.md'))]
for j,p in enumerate(pages):out+=f'<li><a href="#s{j}">{html.escape(p[0][2:])}</a></li>'
out+='</ol></nav><main>'
for j,p in enumerate(pages):
 out+=f'<section id="s{j}">'
 ul=False
 for l in p:
  if not l:continue
  l=html.escape(l)
  if l.startswith('- '):
   if not ul:out+='<ul>'
   ul=True;out+='<li>'+l[2:]+'</li>';continue
  if ul:out+='</ul>';ul=False
  k=len(l)-len(l.lstrip('#'))
  out+=f'<h{k+1}>{l[k:].strip()}</h{k+1}>' if k else '<p>'+l+'</p>'
 if ul:out+='</ul>'
 out+='<p class="retour"><a href="#sommaire">Retour au sommaire</a></p></section>'
(d/'Cyclope-P1F.html').write_text(out+'</main></html>')
def rows(p):return list(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))[1:]
a,c,t=[rows(next(d.glob(i+'*.csv'))) for i in ['03','05','06']]
assert len(a)==26 and len(c)==105 and len(t)==9
assert all(int(r[4])*int(r[5])*int(r[6])==int(r[12]) and int(r[4])*int(r[7])*int(r[8])==int(r[14]) for r in a)
assert all(set(r[16].split())=={f[0] for f in t if r[0] in f[3].split()} for r in a)
assert {r[0] for r in c}=={r[0] for r in rows(Path('Cyclope-P1E/Dossier/Implantation.csv'))}
assert all(set(r[6].split())=={f[0] for f in t if r[5] in f[2].split()} for r in c)
assert all(out.count('id="s'+str(j)+'"')==1 for j in range(len(pages)))
print(len(pages),len(c),len(a),len(t),sum(r[15]=='Sécurité' for r in a))
