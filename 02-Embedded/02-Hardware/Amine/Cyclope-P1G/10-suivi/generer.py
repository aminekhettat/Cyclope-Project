"""Consolider les éléments de preuve tout en maintenant la cotation initiale."""
import csv,re
from pathlib import Path
racine=Path(__file__).resolve().parents[1]
v=racine/'01-validation'
def lire(p):
 with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=';'))
def ecrire(n,l):
 with open(racine/'10-suivi'/n,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,l[0],delimiter=';');w.writeheader();w.writerows(l)
def extrait(n):return (v/(n+'.md')).read_text().replace('**','').splitlines()
def table(n,i):
 return [[z.strip() for z in row.split('|')[1:-1]] for row in extrait(n) if re.match(r'^\|\s*'+i+r'\b',row)]
def codes(s):return ' '.join(dict.fromkeys(re.findall(r'F[1-9]\b',s)))
risques=[]
def ajouter(r,src,pilote,action,essai):
 risques.append(dict(ID=r['ID'],Fonctions=codes(r['Renvoi']),Effet=r['Effet'],S=r['S'],O=r['O'],D=r['D'],NPR=r['NPR'],Pilote=pilote,Action=action,Verification=essai,Source=src,Etat='Ouvert',Preuve_cloture=''))
r3={r['ID']:r for r in lire(v/'Entrees/03-AMDEC.csv')}
for r in lire(v/'Mesures/Priorites.csv'):
 i=r['ID'];n=r['Source'];src='01-validation/'+n+'.md'
 if n=='R3':
  x=r3[i];ajouter(r,'01-validation/Entrees/03-AMDEC.csv',x['Pilote proposé'],x['Action préventive et détection'],x['Essais'])
 elif n=='Mecanique':
  x=table(n,i)[0];action,essai=x[7].rsplit('. V',1)
  ajouter(r,src,essai.split('·')[-1].strip(),action,'V'+essai)
 elif n=='Camera':
  x=table(n,i)[1];ajouter(r,src,x[0][len(i):].strip(),x[1],x[2])
 else:
  assert n=='Energie'
  x=next(z for z in extrait(n) if z.startswith('- '+i+' — '))
  pilote,action=x.split(' — ',1)[1].split('. ',1)
  ajouter(r,src,pilote,action,' '.join(re.findall('V[1-9]',r['Renvoi'])))
for path in ('02-esd/AMDEC-ESD.csv','09-temperature/AMDEC.csv','20-reception/AMDEC.csv'):
 for r in lire(racine/path):
  r['Renvoi']=r['Fonctions'];ajouter(r,path,r['Responsable'],r['Prévention'],r['Essai'])
risques.sort(key=lambda r:(-int(r['S']),-int(r['NPR']),r['ID']))
assert len({r['ID'] for r in risques})==len(risques)==113
for r in risques:
 assert r['Fonctions'] and r['Pilote'] and r['Verification'] and (racine/r['Source']).is_file(),r
 assert int(r['NPR'])==int(r['S'])*int(r['O'])*int(r['D'])
saisie=lire(racine/'20-reception/preuves.csv')
preuves={r['ID']:r for r in saisie}
assert len(saisie)==len(preuves) and set(preuves)=={r['ID'] for r in risques}
for r in risques:
 x=preuves[r['ID']]
 assert x['Risque']==r['Effet'] and x['Fonctions']==r['Fonctions'],r['ID']
 assert x['Décision'] in ('Ouvert','En essai','À revoir','Clôturé'),r['ID']
 if x['Décision']=='Clôturé':
  assert all(v.strip() for v in x.values()),r['ID']
  assert all(1<=int(x[k])<=10 for k in ('S_après','O_après','D_après'))
  fichier=(racine/x['Preuve']).resolve()
  assert fichier.is_relative_to(racine) and fichier.is_file() and fichier.stat().st_size>0
  r['Preuve_cloture']=x['Preuve']
 r['Etat']=x['Décision']
ecrire('AMDEC.csv',risques)
mat=lire(v/'Mesures/CycleV.csv')
assert len(mat)==len({r['Exigence'] for r in mat})==27
parcours={r['Fonction']:r for r in lire(racine/'20-reception/parcours.csv')}
for r in mat:
 r.update(parcours[r['Exigence'][:2]] | {'Fonction':r['Fonction']})
 f=r['Exigence'].split('-')[0]
 r['Scenarios_fonction']=' '.join(x['ID'] for x in risques if f in x['Fonctions'].split())
 r['Preuve_acceptation']=''
ecrire('CycleV.csv',mat)
journal=[]
for log in sorted(racine.glob('[0-9][0-9]*-*/*.log')):
 s=log.read_text()
 if not s.startswith('LTspice'):continue
 assert 'Total elapsed time:' in s and log.with_suffix('.cir').is_file(),log
 assert not re.search(r'failed|fatal error',s,flags=re.I),log
 journal.append(dict(Banc=str(log.relative_to(racine)),Cas=len(re.findall(r'^\.step ',s,re.M)) or 1,Mesures_par_cas=s.count('Measurement: ') or len(re.findall(r'^\.meas ',log.with_suffix('.cir').read_text(),re.M))))
ecrire('Simulations.csv',journal)
print(len(risques),'modes,',len(mat),'obligations,',sum(x['Cas'] for x in journal),'cas LTspice hors revue initiale')
from html import escape as esc
blocs=[]
def lien(src,nom):
 assert (racine/src).is_file()
 return f'<a href="../{esc(src)}">{esc(nom)}</a>'
def detail(t,v):return f'<dt>{t}</dt><dd>{esc(v)}</dd>'
def fiche(f,titre,etiquette,texte):
 return f'<details data-f="{esc(f)}"><summary><b>{esc(titre)}</b><span>{esc(etiquette)}</span></summary><dl>{texte}</dl></details>'
for x in risques:
 corps=''.join(detail(t,x[k]) for t,k in [('Pilote proposé','Pilote'),('Prévention et détection','Action'),('Vérification','Verification')])
 corps+=detail('Gravité / occurrence / détection',' / '.join(x[k] for k in ('S','O','D')))
 corps+='<dt>Origine</dt><dd>'+lien(x['Source'],x['Source'])+'</dd>'
 if rpreuve:=x['Preuve_cloture']:corps+='<dt>Preuve de clôture</dt><dd>'+lien(rpreuve,rpreuve)+'</dd>'
 blocs.append(fiche(x['Fonctions'],x['ID']+' · '+x['Effet'],x['Fonctions']+' · S '+x['S']+' · NPR '+x['NPR']+' · '+x['Etat'],corps))
oblig=[]
for x in mat:
 corps=''.join(detail(t,x[k]) for t,k in [('Acceptation','Acceptation'),('Protocole','Protocole'),('Scénarios de la fonction','Scenarios_fonction'),('Modèles partiels','Modeles_partiels_du_service')])
 corps+=detail('Décision proposée',x['Décision'])+detail('Preuve requise',x['Preuve requise'])
 corps+='<dt>Études récentes</dt><dd>'+' · '.join(lien(str(next(racine.glob(n+'-*/README.md')).relative_to(racine)),'Lot '+n) for n in x['Études'].split())+'</dd>'
 oblig.append(fiche(x['Exigence'][:2],x['Exigence']+' · '+x['Obligation'],x['Responsable']+' · '+x['Essai'],corps))
opt=''.join(f'<option value="{f[:2]}">{esc(f)}</option>' for f in dict.fromkeys(x['Fonction'] for x in mat))
bancs=''.join('<li>'+lien(x['Banc'],x['Banc'])+' · '+str(x['Cas'])+' cas</li>' for x in journal)
page=(racine/'10-suivi/page.html.in').read_text()
page=page.replace("{{nombre}}",str(len(risques)))
page=page.replace('{{ouverts}}',str(sum(x['Etat']!='Clôturé' for x in risques)))
for k,x in [('options',opt),('risques',''.join(blocs)),('obligations',''.join(oblig)),('bancs',bancs),('total',str(sum(x['Cas'] for x in journal)))]:page=page.replace('{{'+k+'}}',x)
(racine/'10-suivi/index.html').write_text(page)
