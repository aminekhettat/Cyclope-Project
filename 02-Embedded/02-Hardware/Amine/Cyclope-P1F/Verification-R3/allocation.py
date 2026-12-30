from pathlib import Path
import csv,hashlib
d=Path('Documents-R3')
src=Path('Documents-R2')
def page(num,extra):
 p=next(src.glob(num+'*.md'))
 (d/p.name).write_text(p.read_text()+'\n'+extra+'\n')
def rows(p):return list(csv.reader(p.open(encoding='utf-8-sig'),delimiter=';'))
def save(p,r):
 with p.open('w',encoding='utf-8-sig') as f:csv.writer(f,delimiter=';').writerows(r)
data="""H|Dégager la prise et maintenir le faisceau détrompé sans traction.|Protéger l’entrée et assurer la charge autonome sous contrôle thermique, même ESP éteint.|En marche, borner la consommation au courant autorisé et signaler les défauts.|Charger et terminer sans réveiller le produit. Tester la reprise après défaut.
H|Garantir le retour mécanique du poussoir et son jeu à la fermeture.|Valider la source et le geste, commander EN et maintenir le reset tant que la tension est invalide.|Lire le PMIC avant écriture et échelonner les charges selon la réserve disponible.|Une seule montée volontaire, 3,0 à 3,6 V au module en régime.
H|Détromper la nappe et maintenir la lentille sans contrainte ni fuite de lumière.|Borner les trois tensions dès le premier front et isoler chaque signal hors alimentation.|Séquencer les commandes selon le module, autoriser horloge et acquisition après validation.|Cœur entre 1,425 et 1,575 V en régime. Confirmer le brochage et les limites des deux autres voies.
F|Éloigner les masses métalliques de l’antenne et tester la coque portée sur mannequin.|Respecter la zone libre de l’antenne et soutenir les pointes radio.|Numéroter et dater les images. Coordonner avec le récepteur le rejet des doublons et l’alerte de perte.|Aucune image périmée annoncée comme récente. Délai à fixer avec le récepteur.
H|Isoler la peau des points chauds et spécifier les matériaux et durées de contact.|Couper indépendamment du logiciel sur défaut critique ou sonde invalide.|Réduire la charge, prévenir puis arrêter avant la coupure de sécurité.|Mesurer cellule, port et coque avec firmware figé. Fixer les limites selon pack et matériau.
D|Coter les fixations, le logement batterie, le passage de nappe et le maintien sous vibrations.|Fournir le modèle encombrant du PCB, ses appuis et les zones interdites.|Fournir un mode mire pour mesurer la dérive de visée après remontage.|Pas de traction ni pincement. Fixer les tolérances de visée et de masse.
H|Éviter le maintien involontaire par la coque et le câble.|Mémoriser l’arrêt, inhiber EN et les rails caméra même sur réveil du chargeur, imposer un relâchement réel.|Arrêter le flux, invalider la dernière image et demander la coupure. Prévoir le cas bloqué côté matériel.|Aucun réveil sur câble ou bouton déjà enfoncé. Vérifier ensuite une nouvelle marche volontaire.
D|Différencier au toucher les trois boutons et assurer une course perceptible sans frottement.|Filtrer les contacts et assurer la priorité de l’arrêt forcé sans processeur.|Distinguer menu et arrêt, confirmer sans vision et éviter la répétition du geste.|Une action par geste. Valider durées et efforts sur maquette avec utilisateurs.
H|Prévoir les accès de test, l’insertion USB et les repères de montage.|Router les données USB vers le module, prévoir BOOT, reset et sondes. Vérifier ERC et DRC.|Permettre mise à jour et récupération uniquement après autorisation de marche.|Programmer dans les deux orientations du câble. Un PC seul ne doit pas démarrer le produit."""
met=['Conception 3D','Électronique','Firmware ESP32']
p=src/'06-Tracabilite.csv'
r=rows(p)
out=[['Exigence','Fonction','Pilote de fonction','Responsable','Obligation','Critère intégré','Blocs','Risques','Essai','Protocole','Statut']]
md=['# Allocation des exigences R3','Chaque fonction a un pilote de coordination proposé. Chaque métier répond de sa propre obligation. Les critères sont vérifiés en intégration. Les protocoles détaillés restent ceux du chapitre 02. Toute modification doit réviser les trois obligations, le risque et le protocole associés.']
add=' Au raccordement du pack avec bouton déjà maintenu, exiger zéro démarrage avant relâchement puis nouvel appui.'
t=(src/'02-Fonctions.md').read_text()
for row,line in zip(r[1:],data.splitlines(),strict=True):
 f,name,b,risk,v,test,status=row
 if f in ['F2','F7','F8']:
  assert test in t
  t=t.replace(test,test+add)
  row[5]=test=test+add
 key,*jobs=line.split('|')
 lead=met['DHF'.index(key)]
 md.extend(['## '+f+' – '+name,'Pilotage proposé par le métier '+lead+'. Vérification '+v+'. Risques '+risk+'.'])
 for code,m,job in zip('DHF',met,jobs[:3],strict=True):
  ident=f+'-'+code
  out.append([ident,f+' '+name,lead,m,job,jobs[3],b,risk,v,test,status])
  md.append('- '+ident+' – '+m+'. '+job)
 md.append('Acceptation commune. '+jobs[3])
save(d/p.name,r)
(d/'02-Fonctions.md').write_text(t)
save(d/'09-Allocation.csv',out)
(d/'09-Allocation.md').write_text('\n\n'.join(md)+'\n')
page('00','## Révision R3\n\nConsulter le chapitre 09 pour les responsabilités et le chapitre 07 pour la limite du verrou découverte après R2. Le chapitre 08 conserve les résultats historiques. Aucun changement de carte.')
page('01','## R3 – Première alimentation\n\nUn contact déjà fermé à l’apparition de la source ne constitue jamais une intention de marche. Seul un relâchement stable observé après établissement de l’alimentation suivi d’un nouvel appui peut démarrer le système.')
page('04','## R3 – B3 et B7\n\nAlimenter la logique de décision avant le convertisseur. Initialiser les deux mémoires à zéro. Exiger un contact ouvert confirmé après stabilisation, puis un appui qualifié. Donner priorité à la remise à zéro sur défaut ou arrêt. Couper EN indépendamment du logiciel. Un fil PWROK ouvert ne doit pas suffire à prouver la validité. Le superviseur, la temporisation et la consommation de veille restent à dimensionner.')
page('07','''## R3 – V2, V7 et V8, bouton fermé au raccordement

Dans Verification-R3/Maintien.cir, le bouton reste fermé de 0 à 310 ms, puis ouvert jusqu’à 580 ms. Le filtre 10 kΩ et 10 µF démarre déchargé. Il indique brièvement un faux relâchement. Barm mémorise le relâchement et Bset la marche via des sources comportementales et deux condensateurs numériques de 200 µF. Ces capacités représentent des états de calcul. Elles ne dimensionnent pas la carte. Bkill force EN bas en absence de demande ou pendant l’effacement. La sortie 3,3 V est idéale.

Sans garde, le rail monte avant le geste volontaire dans trois cas sur trois. Avec garde, le signal brut et le signal filtré doivent tous deux indiquer le relâchement. Aucun démarrage parasite dans les trois profils et 3,3 V à 785 ms après nouvel appui. Les profils correspondent au réveil sur demande, au réveil USB et au seuil batterie. Le scénario démarre avec USB présent et batterie modélisée. Il ne couvre ni toutes les rampes ni un contact intermittent. La correction logique ne garantit pas la durée minimale du relâchement. La commande d’arrêt est imposée dans R2, hors fenêtre ici. Tester le véritable arrêt forcé, la coupure brève, le rebond, le câble seul et la perte du logiciel sur prototype instrumenté.''')
p=src/'03-AMDEC.csv'
a=rows(p)
t=(src/'03-AMDEC.md').read_text()
for row in a[1:]:
 if row[0] in ('N1','N7','M9'):
  old=row[3]
  assert old in t
  row[3]=old.rstrip('.')+'. R3 — Bouton fermé au départ, trois faux démarrages sur trois sans garde, zéro sur trois avec garde. Vérifier le matériel'
  t=t.replace(old,row[3])
save(d/p.name,a)
(d/'03-AMDEC.md').write_text(t)
assert len(set(x[0] for x in out[1:]))==27
assert rows(d/'09-Allocation.csv')==out
