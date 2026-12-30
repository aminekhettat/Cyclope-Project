from pathlib import Path
import csv,hashlib
base=Path('Cyclope-P1F')
src=base/'Documents'
dst=base/'Documents-R2'
sim=base/'Complement'
def update(num,add):
 p=next(src.glob(num+'*.md'))
 (dst/p.name).write_text(p.read_text().rstrip()+'\n\n'+add+'\n')
update('00',"""## Complément R2 du 30 décembre 2026

Commencer par le chapitre 08. Les ajouts R2 précisent les critères de décision pour la prochaine carte. Toute évolution fonctionnelle doit conserver le même lien entre service, bloc, risque, essai et preuve. La carte P1E est inchangée. Aucun risque clos.""")
update('01',"""## R2 – États de défaut et reprise

À l’arrêt, le chargeur peut rester actif. Le serrage de la commande EN à zéro et la décharge des capacités sont deux opérations distinctes. À la perte de validité en service, mémoriser le défaut, inhiber l’acquisition et désarmer la conversion. Un câble, une remontée de tension ou un bouton resté enfoncé ne constituent jamais une nouvelle demande. Exiger un relâchement suivi d’un appui valide après retour à la normale. En cas de tension caméra hors fenêtre, maintenir l’interface isolée jusqu’à requalification des trois rails. Éviter la première excursion dangereuse même si le défaut est ensuite mémorisé.""")
update('04',"""## Révision R2 des blocs proposés

- B2 et B3. Donner priorité au système et délester la caméra si le courant autorisé et le pack sont insuffisants. Conserver un chemin de charge indépendant. Séparer la mémoire d’appui du réveil de U1. Prévoir une mise à zéro matérielle à la perte de source. Exiger une preuve positive de disponibilité avant de libérer EN. Un drain ouvert relâché et un fil coupé sont indiscernables au niveau du rappel. Qualifier une mesure indépendante des rails critiques et le délai maximal de mise sous tension. La commande doit rester bloquée en l’absence de cette preuve.
- B4. Placer une inhibition prioritaire sur EN et mémoriser les pertes de validité en service. Étudier une branche de décharge de 100 Ω commandée uniquement après arrêt de la conversion, avec interdiction de conduction simultanée. À 3,6 V, prévoir 36 mA et 130 mW initiaux, 0,39 mJ à 60 µF. Contrôler énergie impulsionnelle et panne en conduction permanente. Ne pas remplacer le seuil de protection du pack par le seuil du convertisseur.
- B5. Garder le régulateur fixe du cœur en étude. Écarter la seule coupure après détection pour limiter la crête analogique et logique. Préférer des sources à tension bornée dès l’origine, une isolation hors tension des deux côtés et une décharge contrôlée. Vérifier également l’ordre réel des rails au défaut, avec l’horloge et le bus de commande. Choix du module préalable au choix des deux tensions.
- B9. Exposer demande, inhibition mémorisée, validité, EN et rails sur points accessibles. Capturer simultanément les fronts de courant, tensions et reset, y compris sans logiciel.""")
update('07',"""## Suite des essais

Les limites des anciens bancs restent valables pour leur version. Le chapitre 08 complète V1, V2, V3, V7 et V8. Il sépare mesures simulées, calculs de marge et vérifications sur banc encore nécessaires.""")
func={'F1':'Inhiber avec sonde invalide ou pack absent. Provoquer une reprise de charge après terminaison, sans autorisation de marche.',
'F2':'Inhiber la caméra si la puissance manque sans batterie apte au relais. Injecter DCDC1 faible au départ puis en marche, PWROK ouvert ou bas, et pointe combinée de 858 mA. Contrôler le défaut mémorisé et la tenue du reset.',
'F3':'Mesurer les crêtes dès le premier front sur les trois rails et le retour par chaque signal quand la caméra est éteinte. Valider les limites du module exact.',
'F7':'Mesurer séparément EN, la décroissance du 3,3 V et le courant résiduel. Maintenir le bouton pendant la coupure puis provoquer un défaut fugitif sans réarmement.',
'F8':'Après un appui maintenu, exiger un relâchement puis un geste neuf. Déterminer les durées sur prototype accessible.'}
risk={'T5':'Budget R2 estime un déficit maximal de 524 mA à 85 % avec 350 mA disponibles en acquisition.','N8':'Port limité par les droits USB et le seuil bas de U2. Une consigne de 1,5 A dépasse le nominal de 1,307 A.', 'T3':'Défaut injecté avec crête logique à 3,101 V. Limiter à la source avant ouverture.', 'N1':'Verrou R2 sans réveil sur 30 simulations logiques. La réalisation matérielle reste ouverte.',
'N2':'Vidange R2 donne 13,18 ms sous 0,4 V à 60 µF et 100 Ω, source isolée. Vérifier les retours parasites.',
'M9':'Verrou R2 bloque les six démarrages avec DCDC1 absent ou PWROK bas. Un fil ouvert reste ambigu.',
'N4':'Camera R2 à 27 °C avec cœur fixe dans la plage sur 12 essais. ALDO3 direct reste exclu.',
'N5':'Camera R2 à 27 °C. Retour maximal de 129 mV sur une ligne sans isolation. Vérifier les autres lignes et les surtensions.',
'T8':'Batterie R2. 28 points calculés sous 2,3 V sur 216. Mesurer impédance pack et chute du trajet.',
'T10':'Voir Charge R2 à 858 mA et calcul de tolérance. Délestage et dérives extrêmes non qualifiés.',
'N3':'Inhibition R2. Une ligne ouverte ne prouve aucune validité. Exiger la mesure indépendante et vérifier les boucles U1.'}
for num,notes,col in [('02',func,5),('03',risk,3)]:
 p=next(src.glob(num+'*.md'))
 t=p.read_text()
 q=next(src.glob(('06' if num=='02' else '03')+'*.csv'))
 rows=list(csv.reader(q.open(encoding='utf-8-sig'),delimiter=';'))
 for r in rows[1:]:
  if r[0] not in notes:continue
  old=r[col]
  r[col]=old.rstrip('.')+'. Complément R2 — '+notes[r[0]]
  assert t.count(old)==1,old
  t=t.replace(old,r[col]).replace('..','.')
 (dst/p.name).write_text(t)
 with (dst/q.name).open('w',encoding='utf-8-sig') as f:csv.writer(f,delimiter=';').writerows(rows)
(dst/'08-Complement.md').write_text((sim/'Resultats.md').read_text())
with (dst/'Sources.sha256').open('w') as f:
 f.write((src/'Sources.sha256').read_text().rstrip()+'\n')
 for p in sorted(sim.iterdir()):
  if p.stem in ['Test','Un','Decharge'] or p.suffix.lower() not in ['.cir','.log','.csv','.py','.lib','.md','.pdf']:continue
  print(hashlib.sha256(p.read_bytes()).hexdigest(),p,sep='  ',file=f)
def amend(num,fn):
 p=next(dst.glob(num+'*.md'))
 p.write_text(fn(p.read_text()))
def amendcsv(num,fn):
 p=next(dst.glob(num+'*.csv'))
 r=list(csv.reader(p.open(encoding='utf-8-sig'),delimiter=';'))
 fn(r)
 with p.open('w',encoding='utf-8-sig') as f:csv.writer(f,delimiter=';').writerows(r)
n=['N10','Charge indisponible après défaut USB','Hystérésis OV ou disjoncteur verrouillé malgré retour à 5 V','USB R2, 16 retours à 5 V sur 32 bloqués après surtension, sans mesure physique',6,4,7,2,3,'Qualifier la reprise et signaler la charge indisponible sans allumer U4. Tester le retrait complet du câble.','Électronique USB','faible',168,24,36,'Action','F1 F9','V1 V9','Ouvert']
amendcsv('03',lambda a:a.append(n))
amend('03',lambda t:t.replace('neuf scénarios','dix scénarios')+f"""
## N10 – {n[1]}

Action. NPR 168. Gravité 6, occurrence 4, détection 7. Cotation provisoire pour perte de disponibilité du service, exposition inconnue et défaut peu perceptible lorsque U4 est éteint. La fréquence simulée ne sert pas au calcul.

Cause envisagée — {n[2]}. Contrôle et limites — {n[3]}.

{n[9]} Pilote proposé — {n[10]}. Vérifier par V1 V9. Cible conditionnelle 36.
""")
def links(r):
 for x in r[1:]:
  if x[0] in ('F1','F9'):
   y=x[3]
   x[3]+=' N10'
   amend('02',lambda t:t.replace('Risques '+y+'.','Risques '+x[3]+'.'))
   z=x[5]
   x[5]+=' Distinguer récupération après surtension et réarmement du disjoncteur. Vérifier la reprise de charge sans réveil.'
   amend('02',lambda t:t.replace(z,x[5]))
amendcsv('06',links)
amend('04',lambda t:t.replace('- B2 et B3.',"""- B1. Distinguer les causes de coupure de U2. Le suffixe L impose un réarmement pour les défauts verrouillés. Qualifier la reprise OVLO séparément. Prévoir une indication accessible de charge indisponible indépendante de U4, sans provoquer son réveil. Définir la plage USB de service puis choisir une hystérésis compatible.
- B2 et B3."""))
def components(r):
 for x in r[1:]:
  new={'R4':'Seuil UV montant de 4,120 à 4,277 V avec R16','R16':'Seuil UV descendant de 3,747 à 3,903 V avec R4','R17':'Seuil OV montant de 5,288 à 5,491 V avec R18','R18':'Retour OV entre 4,810 et 5,011 V avec R17','R10':'Vérifier la marge de sortie en PWM de 3,193 à 3,424 V avec R9','U2':'Séparer retour OVLO et défaut verrouillé nécessitant réarmement'}.get(x[0])
  if new:
   old=x[-1]
   x[-1]=old+'. R2 — '+new
   amend('05',lambda t:'\n'.join(l.replace(old,x[-1]) if l.startswith('- '+x[0]+',') else l for l in t.split('\n')))
amendcsv('05',components)
amend('07',lambda t:t.replace('V7 et V8','V7, V8 et V9'))
with (dst/'Sources.sha256').open('a') as f:
 for part in ('25947','63802'):
  p=Path('Cyclope-P1C/Revue/tps'+part+'.pdf')
  print(hashlib.sha256(p.read_bytes()).hexdigest(),p,sep='  ',file=f)
p=Path('P1-Appro/C882980')
with (dst/'Sources.sha256').open('a') as f:print(hashlib.sha256(p.read_bytes()).hexdigest(),p,sep='  ',file=f)
