from pathlib import Path
import shutil,csv,hashlib,html
D=Path('Simulations/Rapport')
B=D/'Bancs'
pages="""Cyclope P1F | Décisions de conception
Registre des simulations • R3 • 30 décembre 2026
21 fichiers LTspice sont recensés. Les 18 bancs retenus éclairent les choix de conception. Trois essais exploratoires restent séparés. Aucune mesure sur carte ne confirme encore le démarrage ou la sécurité du produit.
Ce que les essais changent
Le chemin de charge doit rester indépendant de la marche. Un réveil de l’AXP2101 ne vaut pas demande de l’utilisateur. Le convertisseur reçoit son énergie de VSYS. Son autorisation doit rester bloquée sans geste valide, même en présence du câble.
Le TPS63802 reste candidat pour le 3,3 V. Le cœur caméra nécessite une alimentation fixe de 1,5 V. Les deux autres tensions dépendent encore du module exact. Maintenir la caméra débranchée sur P1E.
Comment retrouver une preuve
Les chemins des chapitres suivants partent du dossier Bancs. Chaque fichier .cir décrit un montage. Le journal .log du même nom donne les mesures. Les tableaux .csv facilitent leur comparaison. Index.csv relie chaque fichier à sa conclusion et à son essai système. Les courbes brutes restent aux emplacements d’origine sous Cyclope-P1F.
Pour reproduire un cas, ouvrir une copie du .cir avec LTspice 26.2.1 dans son dossier avec ses bibliothèques. Comparer les mesures au journal archivé. Les modèles TI adaptés couvrent le convertisseur et le cœur. Le PMIC, le processeur et le capteur restent simplifiés.
@
Démarrage et retour du câble
V1, V2 et V7 • Déterminer ce qui autorise la marche
#Sim/Essai|Comparer la commande EN aux seuils 0,4 et 1,2 V sans dépendre de ALDO4. Sur 32 cas, 24 respectent les niveaux. Une validation bloquée empêche la marche et un signal flottant peut empêcher l’arrêt.
#Comparaison/Revision|Comparer les rappels de PWROK avant intervention du logiciel. Avec le rappel RTC de 47 kΩ et 100 pF, une sortie flottante peut maintenir EN haut. Le rappel seul ne suffit pas.
#Comparaison/Reference/Revision|Reprendre les mêmes 32 conditions avec 10 kΩ et 1 nF. En état normal, 1,698 V au minimum haut et 0,317 V au maximum bas. La haute impédance reste ambiguë.
#RetourUSB/Retour|Rebrancher le câble après arrêt avec une cellule accélérée de 20 mF. Le réveil du gestionnaire peut rétablir la tension sans geste. Séparer charge et autorisation.
#RetourUSB/Partielle|Porter la capacité à 60 mF pour interrompre une charge encore active. Le modèle permet la reprise du courant sans rallumage lorsque la commande reste inhibée.
#RetourUSB/Faible|Démarrer à 3,02 ou 3,03 V et observer le franchissement de 3,3 V. Le seuil batterie peut provoquer un réveil. Sur les trois bancs USB, 12 réveils sur 18 sans verrou. Dans les 18 autres cas, l’inhibition est imposée.
@
Conversion et protection caméra
V2, V3 et V7 • Comparer les variantes
#Sequence/Cycle|Comparer mise sous tension et arrêt sur 48 cas. Le cas 5 conserve la commande après extinction par charge résiduelle. Prévoir une inhibition active.
#Sequence/Fixe|Remplacer le cœur programmable par une source fixe simplifiée et intégrer son courant au 3,3 V. Au cas 10, l’entrée tombe à 2,108 V. La spécification de 2 A dès 2,3 V ne couvre plus ce point.
#Sequence/TI|Tester le TPS63802 à 762 mA. Creux à 3,180 V et maximum à 3,463 V. Ce premier essai omet le cœur et termine avant décharge complète. Voir Charge.
#Sequence/Limite|Injecter une surtension sur ALDO3 avec courant borné. Six dépassements sur 18 malgré le commutateur. Écarter cette solution pour le cœur.
#Sequence/Coeur|Comparer la coupure surveillée au TLV75515P. Le régulateur fixe donne environ 1,495 à 1,516 V. Le retenir pour essais matériels.
#Complement/Charge|Ajouter les 96 mA équivalents du cœur, soit 858 mA. Entrée à 2,101 V, sortie de 3,168 à 3,463 V sur la transition et le démarrage. Sous la charge maintenue, 38 mV en fin de décharge. Vérifier la marge à froid.
#Complement/Camera|Tester les trois rails et un retour de signal. À 27 °C, le cœur reste dans la plage mais les voies analogique et logique atteignent environ 3,1 V en défaut. Limiter dès la source. Écarter les 24 cas thermiques sur 36 car le modèle ne couvre pas la température.
@
Arrêt, défauts et contre-exemples
V1, V2, V7 et V8 • Contrôler les chemins de reprise
#Complement/USB|Distinguer surtension et disjonction verrouillée de U2. Après surtension, 16 retours à 5 V sur 32 restent bloqués dans le modèle de seuils. Vérifier la reprise et conserver les ponts OV à 0,1 % pour étude.
#Complement/Inhibition|Comparer un rappel simple à une inhibition mémorisée. Les défauts brefs exigent une mémoire. Le fil ouvert demeure indiscernable d’un drain libéré.
#Complement/Vidange|Estimer la tension résiduelle à vide. Pour 60 µF, passage de 3,6 à 0,4 V en 13,18 ms avec 100 Ω contre 13,18 s avec 100 kΩ. Étudier une décharge commandée.
#Complement/Verrou|Tester le câble, les défauts et un nouvel appui. Aucun réveil au retour USB en 30 cas. Six cas bloquent aussi la marche volontaire faute de validation. Deux états comportementaux mémorisent relâchement et marche. La commande d’arrêt est imposée.
#Verification-R3/Maintien|Maintenir le bouton fermé dès le raccordement. Le filtre initialement vide simule un faux relâchement. Trois démarrages parasites sur trois sans garde, zéro sur trois avec contrôle du contact brut et filtré. La durée du relâchement reste à garantir.
Essais exclus de la justification
#Complement/Exploratoire/Un|Essayer de régler les fils de calcul. Erreur de syntaxe, aucune mesure recevable.
#Complement/Exploratoire/Test|Vérifier le lancement du calcul. La durée de 1 µs exclut les mesures tardives.
#Complement/Exploratoire/Decharge|Essayer une décharge de 5 Ω. Calcul interrompu. Utiliser Vidange pour la comparaison RC.
@
Verrou de marche | Choix à éprouver
B3 et B7 • Décision ouverte pour le prochain prototype
Pourquoi une commande indépendante
Sur le module ESP32-S3-WROOM-1-N16R8, EN est une entrée. Le sommeil profond et le réveil par GPIO supposent une alimentation présente. Une fois le 3,3 V coupé, le processeur ne peut pas valider le bouton qui doit rétablir cette même tension.
Candidat Texas Instruments TPS3424A11C13ADRLR
La fiche SNVSCN9C décrit une alimentation de 1 à 6 V, 18 nA typiques pour le contrôleur seul, une entrée bouton active à zéro et une sortie RESET mémorisée active à un. Les deux délais se règlent par condensateurs. INT signale les gestes. KILL bas permet la coupure. Après activation, le processeur doit établir KILL haut avant la fin de la fenêtre nominale de 50 + 500 ms, à vérifier avec les tolérances.
Limite pour le bouton multifonction
Le seuil court active la sortie et le seuil long la désactive. Un même maintien peut donc allumer puis éteindre. Vérifier la compatibilité avec un appui bref de menu. Si les durées sont incompatibles, prévoir un décodage distinct selon l’état de marche. Aucun modèle de ce composant dans les essais R3.
Essai décisif avant schéma
Alimenter le contrôleur en amont de U3. Vérifier les niveaux de RESET, INT et KILL, le courant de veille et la séquence de réveil de U1. Combiner la demande avec la validité des alimentations sans relier directement deux sorties. Tester bouton coincé, appui prolongé, programmation USB sans firmware, arrêt forcé et réinsertion du câble.
Sources archivées
Espressif, ESP.pdf, broche 3 et modes de veille. TI, TPS3424.pdf, nomenclature page 4, figures 6-1 et 6-4, section 7.3.1.3. Les liens sont dans Sources/urls.txt. Disponibilité JLCPCB non vérifiée."""
out='<html><head><meta charset="utf-8"><style>@page{size:A4;margin:2cm}body{font-family:Liberation Sans;font-size:11pt;color:#18324b}h1{font-size:20pt;color:#163655}h2{font-size:13pt;color:#00665d;margin-bottom:3pt;margin-top:10pt}p{margin-top:3pt;margin-bottom:6pt}</style></head><body>'
rows=[]
for j,p in enumerate(pages.split('\n@\n')):
 title,sub,*lines=p.splitlines()
 out+=('<h1 style="page-break-before:always">' if j else '<h1>')+title+'</h1><p><b>'+sub+'</b></p>'
 for l in lines:
  if l.startswith('#'):
   name,desc=l[1:].split('|')
   f=Path(name+'.cir')
   rows.append([str(f),sub,title,desc,'Exclu' if 'Exploratoire' in name else 'Étude',str(f.with_suffix('.log'))])
   out+='<h2>'+str(f)+'</h2><p>'+desc+'</p>'
   for ext in ['.cir','.log','.csv']:
    a=f.with_suffix(ext)
    if a.exists():
     (B/a.parent).mkdir(exist_ok=True,parents=True)
     shutil.copy2(a,B/a)
   for line in f.read_text().splitlines():
    if line.lower().startswith('.include'):
     lib=line.split()[1]
     shutil.copy2(f.parent/lib if (f.parent/lib).exists() else Path('Complement')/lib,B/f.parent/lib)
  else:out+=('<h2>'+l+'</h2>' if len(l)<60 else '<p>'+l+'</p>')
assert set(x[0] for x in rows)=={str(f) for f in Path('.').rglob('*.cir') if 'Simulations' not in f.parts}
assert all((B/x[-1]).exists() for x in rows)
with (D/'Index.csv').open('w',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';');w.writerow(['Fichier','Essais','Contexte','Objectif et conclusion','Statut','Journal']);w.writerows(rows)
(D/'Cyclope.html').write_text(out+'</body></html>')
