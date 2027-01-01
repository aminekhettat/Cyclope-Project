"""Relier les diagnostics au réseau et à la preuve nécessaire."""
from charges import *
import hashlib
sections=[];rows=[]
cases={
 'BAT':('pack','Impédance, résistance J3, courant admissible du pack et cuivre In2','Kelvin J3.1–U1.33 et J3.3–U1.41, charge et TX'),
 'USB5':('prise','Partage des contacts USB, courant autorisé, inrush','Mesurer chaque orientation de J1, chute jusqu’à U2 et points chauds'),
 'VBUS':('prise','Via commun, résistance de U2, appel de courant','Mesurer de U2.6 à U1.37 et température via côté U2'),
 'VSYS':('buck','Répartition du courant buck et LDO, démarrage du PMIC','Sonder U1.34, U1.17 et U3.10 par rapport à leurs masses locales'),
 'V33':('radio','Émission, retour partagé, réserve dynamique de U3','Mesurer U4.2, D481.2 et traducteurs avec fronts simultanés'),
 'LX':('bobine','Plateau de 100 µs, saturation et oscillations inconnues','Mesurer courant de L1, fronts LX et température U3'),
 'LED':('led','Courant LED réel et retour interne U1 inconnus','Mesurer chute R23 et veille pendant charge'),
 'IO':('io','Charge DOVDD, R de U151, nappe et retours partagés','Mesurer AL1 et J2.14–10 simultanément puis la tension au capteur'),
 'AV':('analogique','R de U152, retour J2.23 et contacts','Mesurer AL2 et J2.21–23 au repos et en capture'),
 'DV':('coeur','D481, régulation U153, court-circuit et retour J2.10','Mesurer entrée et sortie U153 et J2.15–10 pendant séquence'),
 'GND':('masse','Impédance commune, trous thermiques et partage des contacts','Mesurer le gradient de masse entre les deux extrémités sous charges combinées')}
def family(n):
 if n in cases:return n
 if n.startswith('LX'):return 'LX'
 if n in ('DOVDD','AL1'):return 'IO'
 if n in ('AVDD','AL2'):return 'AV'
 if n in ('DVDD','VIN_D'):return 'DV'
 assert n in ('VRTC','LED_A','CHGLED')
 return 'LED'
for fab in ('J','P'):
 for t in read('Couches'):
  h=14 if fab=='J' and t['Couche'].startswith('In') else 30
  w=float(t['Largeur80_mm'])
  sections.append([fab,t['Net'],t['Couche'],t['Cuivre_mm2'],t['Troncons'],t['Largeur_min_mm'] if w else '',w if w else '',h,w*h/.64516 if w else '',t['Longueur_etroite_mm'],t['Trous']])
 for r in read('Verdict-'+fab):
  n,p=r['Net'],r['Port']
  rt=routes[n,p]
  s=r['Passage_mil2'];mode=family(n)
  pads=[float(q['Petit_cote80_mm']) for q in read('Bornes') if q['Net']==n and q['Port']==p]
  unc,test=cases[mode][1:]
  cols=['Eff_service_A','Marge_service_A','Cas_eff','Moy_A','Eff_A','Pic_A','Duree_pic_ms','Cycle_ms','R70_mOhm','Chute_max_mV','P_propre_mW']
  dc=next((x for x in read('Courants-'+fab) if x['Net']==n and x['Port']==p and x['Coin']=='Chaud' and x['Profil']=='Charge_seule' and x['USB_A']=='0.5'),None)
  steady=[float(x['Eff_A']) for x in read('Courants-'+fab) if x['Net']==n and x['Port']==p and x['Cu_C']=='70' and x['Profil'] in ('Veille','Charge_seule','Emission_soutenue','Camera_haute')]
  rows.append([fab,n,p,r['Source'],r['Charge'],min(pads),s,rt['R223_mOhm'],dc['Moy_A'] if dc else None,max(steady) if steady else None,*[r[k] or None for k in cols],*[r[k] if mode!='LX' else None for k in ('I10_A','Marge10_A','Classe_K')],r['Verdict'],unc,test])
assert len(rows)==54
write('Sections','Fab Net Couche Aire_mm2 Troncons W_CAO_mm W80_mm Epaisseur_test_um Section_piste_mil2 Longueur_etroite_mm Trous_reseau',sections)
write('Synthese','Fab Net Port Source Charge Pad80_mm Passage_mil2 R20_origine_mOhm Continu_charge_A Continu_contrainte_A Eff_service_A Marge_service_A Cas_eff Moy_A Eff_A Pic_A Duree_pic_ms Cycle_ms R70_mOhm Chute_simultanee_max_mV P_propre_mW I10_A Marge10_A Classe_K Verdict Incertitude Mesure',rows)
for f in ['J','P']:
 for n in steps:
  for suffix in ['Z','Feuilles']:
   assert Path(source(f,n)+'-'+suffix+'.csv').exists()
assert len(read('Controle'))==sum(len(matrix(fab,n)) for fab in ('J','P') for n in steps)
assert len(read('Convergence'))==72
for r in read('ChargeCPU'):
 if r['Decision'] in ('admis','reprise'):
  assert float(r['Global_pct'])+float(r['Cout_max_pct'])<70 and float(r['Duree_s'])>=5
print('Synthèse',len(rows),len(sections))
import re
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 if not link.startswith('https://'):assert Path(link).exists(),link
assert len(list(Path().glob('[JP]-*-Z.csv')))==46
assert len(read('Controle'))==94
for r in read('Controle'):assert abs(float(r['Ecart_mW']))<1e-5
assert max(abs(float(r['Delta_pct'])) for r in read('Convergence'))<.825
for fab in ('J','P'):
 assert len(read('Courants-'+fab))==1000
 for n in steps:
  path=source(fab,n)
  if any(t['Net']==n and int(t['Trous']) for t in read('Couches')):
   assert Path(path+'-Tubes.csv').exists()
