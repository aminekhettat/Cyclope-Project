from pathlib import Path
import csv,re
D=Path('Cyclope-P1F/Documents')
P=Path('Cyclope-P1E/Dossier')
def rows(p):return list(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))
def save(name,h,data):
 with open(D/name,'w',encoding='utf-8-sig') as f:
  w=csv.writer(f,delimiter=';');w.writerow(h);w.writerows(data)
def lines(s):return [r.split('|') for r in s.strip().splitlines()]
units=lines("""
F1|Recharge hors port|B1 B2|M6 T2 N1 N2 N8|À J1, accepter 5 V dans les limites de la source. À J3, charger uniquement un pack valide et arrêter au terme prévu.|Brancher dans les deux sens, port PC faible puis chargeur. Mesurer courant et tensions TP10 à TP13. Injecter surtension, court-circuit, CTN ouverte et court-circuitée. Vérifier inhibition autonome, fin puis reprise sur émulateur de cellule.
F2|Démarrage et conversion|B3 B4|M9 T5 T8 T10 N3|Au premier appui long, autoriser une seule montée du 3,3 V. Maintenir le reset tant que la tension est invalide.|Sur batterie, USB et les deux, observer DCDC1, PWROK, EN, PG, TP4 et TP5. Imposer batterie faible, PG bloqué et délestage. Après stabilisation, exiger 3,0 à 3,6 V au module et aucune boucle de redémarrage.
F3|Saisie de la scène|B5 B6|M4 M8 T3 T9 N4 N5|Sur J2, établir E/S, analogique puis cœur. Garder les lignes isolées avant validation et garantir une première image exploitable.|Mesurer TP14, TP15, TP16 sur charge fictive. Exiger cœur entre 1,425 et 1,575 V en régime, aucun dépassement au démarrage. Injecter défaut avant et pendant acquisition, puis contrôler mire, champ, netteté et bruit à chaud.
F4|Transmission et fraîcheur|B6|M3 N6|Pendant la marche, associer horodatage et numéro de séquence à chaque trame. Signaler toute interruption au récepteur.|Essayer 5 puis 10 images/s sur fantôme en rotation. Perdre, retarder et répéter des trames. Vérifier rejet des doublons et alerte accessible à expiration du délai à définir. Aucun résultat périmé présenté comme actuel.
F5|Protection thermique|B1 B2 B8|M1 M2 M6 T2|Surveiller séparément cellule, surface de contact et entrée USB. Une sécurité indépendante doit couper l’énergie dangereuse même si U4 est bloqué.|Instrumenter port, cellule, caméra et coque à 25 et 35 °C ambiants. Bloquer le logiciel et injecter une panne de sonde. Vérifier coupure avant les limites définies pour le matériau, le temps de contact et le pack.
F6|Tenue et visée|B8 B5|M2 M4 M5|Transmettre les efforts par la coque. Préserver la cellule, la nappe et l’axe optique pendant les mouvements.|Sur gabarit, essayer montage, démontage, vibrations et gonflement simulé. Mesurer dérive de visée et continuité, rechercher pincement, traction et vignettage. Tolérances à fixer au plan.
F7|Arrêt et interdiction de réveil|B2 B3 B4 B5|T6 M7 N1 N2 N5 N7|Après extinction, maintenir U4 et CAM1 hors tension jusqu’au prochain appui valide. Un branchement USB ne doit jamais lever cette interdiction.|Éteindre, retirer puis rebrancher le câble. Répéter jusqu’à fin de charge, traversée de 3,3 V batterie, retrait du pack et rebonds. Capturer EN, TP4, TP5 et TP14 à TP16. Exiger EN ≤ 0,4 V après décharge, aucune impulsion de démarrage, aucune image ni émission. Vérifier ensuite un démarrage volontaire.
F8|Commande accessible|B3 B7|M7 N7|Permettre de repérer et actionner trois boutons mécaniques sans vision. Appui bref en marche pour le menu, appui long pour marche ou arrêt. Distinguer acquisition et repos.|Contrôler TP7 à TP9 et TP21 sous rebonds, appui maintenu, frottement et logiciel figé. Une action par geste. Vérifier identification tactile et confirmation non visuelle avec utilisateurs après qualification physique.
F9|Maintenance et fabrication|B1 B6 B9|N1 N8 N9|Permettre programmation et diagnostic sur PC après autorisation volontaire. Rendre chaque domaine mesurable avant raccordement du capteur.|Programmer, déboguer et récupérer via BOOT et reset avec câble réversible. Vérifier que le PC seul ne démarre pas la carte. Vérifier ERC, DRC, parité, nomenclature, sens des connecteurs et accès aux sondes.
""")
links={}
s='# Analyse fonctionnelle P1F et essais de réception\n\nLes fonctions F1 à F7 reprennent les identifiants du monobloc P1. F8 et F9 rendent explicites la commande et la maintenance. Chaque essai V est à réaliser sur matériel. Les observations numériques de la note de preuves ne clôturent aucun essai physique.\n'
for i,t,b,rs,a,v in units:
 for r in rs.split():links.setdefault(r,[]).append(i)
 s+=f'\n## {i} – {t}\n\n{a}\n\nBlocs {b}. Risques {rs}.\n\n### V{i[1:]} – Contrôle\n\n{v}\n'
(D/'02-Fonctions.md').write_text(s)
h,*am=rows(Path('Cyclope-P1/AMDEC.csv'))
updates={'M9':'ALDO4 inactif ou DCDC1 indisponible avant logiciel|P1E dépend de VLOGIC. Cycle cas 6 et 7 sans démarrage.|Qualifier profil usine et PWROK sur chaque variante, vérifier séquence autonome et reset.','T6':'Injection par ligne active pendant extinction|Cycle cas 12, 1,48 V possibles sur VIO dans le modèle.|Isoler signaux et rappels puis mesurer le courant inverse.','T5':'Pointe radio et capture simultanées|Fixe cas 10, pointe batterie simulée de 1,62 A. Courant du pack à confirmer.|Vérifier sur émulateur puis échelonner les charges.','T8':'Chute du trajet batterie, pack froid ou usé|Fixe cas 10, entrée à 2,108 V hors domaine 2 A annoncé.|Mesurer impédance et seuil de coupure avec hystérésis, arrêter sans reboucler.','T10':'Délestage ou dérive du retour FB|TI.cir atteint 3,463 V sur un cas. Aucune preuve tous lots.|Vérifier tolérances, défaut FB, coupure indépendante et transitoires au module.','T9':'Libération prématurée du capteur|Séquence électrique simulée sans PWDN ni transaction réelle.|Contrôler les délais et la première trame après chaque reprise.'}
for r in am:
 if r[0] in updates:r[2],r[3],r[9]=updates[r[0]].split('|')
for x in lines("""
N1|Réveil imprévu avec acquisition possible|Insertion USB ou batterie en charge au-dessus de 3,3 V|RetourUSB, profils 1 et 2 sans verrou|8 5 8 2 3|Verrou autonome remis à zéro hors énergie, tester sans firmware et vérifier les rails caméra.|Système
N2|Maintien sous tension après arrêt|PWROK flottant et charge résiduelle de DCDC1|Cycle 5, rail encore actif à 210 ms|8 4 8 2 3|Décharge commandée et inhibition prioritaire, mesurer EN et courant résiduel.|Alimentation
N3|Protection U1 et démarrage impossible|DCDC actif sans boucle ou mauvais mode de charge|Dix erreurs ERC, profil non garanti|8 5 8 2 3|Obtenir profil par lot, vérifier chaque voie et VMID avant tension.|Électronique
N4|Destruction du cœur caméra|ALDO3 à 3,3 V sur J2.10|Limite, 6 dépassements sur 18 cas provoqués|8 5 9 2 3|Séparer V15 de U1 et alimenter via LDO fixe, éprouver hors caméra.|Caméra
N5|Alimentation partielle et dommage E/S|Retour via horloge, reset ou bus avec VIO absent|Lignes directes P1E, isolation idéale en simulation|8 5 8 2 3|Adapter dans chaque sens avec haute impédance hors alimentation, mesurer sur J2.|Interfaces
N6|Image ancienne utilisée comme actuelle, blessure possible|Gel ou rejeu après rupture radio|Pas de démonstration de détection au récepteur|10 3 9 2 3|Invalider le flux et avertir sans écran, injecter délais et gel du récepteur.|Logiciel récepteur
N7|Arrêt inaccessible ou redémarrage au relâchement|Bouton coincé, IRQ non acquittée ou appui mal décodé|IRQ vers TP20 seul, aucun retour utilisateur démontré|8 4 8 2 3|Arrêt forcé matériel, anti-rebond, relâchement obligatoire et essais tactiles.|Interface utilisateur
N8|Port en surcharge et échauffement|Limite USB insuffisante avant énumération ou TVS en défaut|U2 ne garantit pas la pointe avant démarrage|9 4 8 2 3|Limiter dès insertion, vérifier les droits de courant et injecter défaut avant U2.|Électronique USB
N9|Inversion ou défaut d’assemblage avec échauffement|Contrepartie pack câblée à l’envers|Détrompage seul insuffisant|9 3 8 2 3|Contrôle de polarité, gabarit et essai limité sans cellule avant montage.|Industrialisation
"""):
 i,t,c,d,q,a,p=x
 am.append([i,t,c,d,*q.split(),a,p,'faible']+['']*4)
assert set(links)=={r[0] for r in am}
for r in am:
 g,o,d,oc,dc=map(int,r[4:9]);n=g*o*d
 r[12:]=[n,g*o,g*oc*dc,'Sécurité' if g>=9 else 'Action' if n>=100 else 'Suivi',' '.join(links[r[0]]),' '.join(i.replace('F','V') for i in links[r[0]]),'Ouvert']
am.sort(key=lambda r:(r[15]!='Sécurité',-r[12]))
save('03-AMDEC.csv',h+['Fonctions','Essais','État'],am)
s='# AMDEC de conception P1F\n\nLes 16 lignes P1 sont conservées et neuf scénarios N ajoutés. Cotation de travail sans fréquence terrain. S de 1 (sans effet) à 10 (danger sans alerte), O de 1 (cause éliminée) à 10 (quasi certaine), D de 1 (détection quasi certaine) à 10 (indétectable). Les valeurs intermédiaires sont des appréciations. Action dès 100 ou S ≥ 9, sécurité traitée en premier. NPR = S × O × D. Criticité = S × O. Cible hypothétique à gravité inchangée avec Oc et Dc. Les résultats d’injection ne mesurent pas la probabilité. Aucun risque résiduel accepté.\n'
for r in am:
 s+=f'\n## {r[0]} – {r[1]}\n\n{r[15]}. NPR {r[12]}. Gravité {r[4]}, occurrence {r[5]}, détection {r[6]}.\n\nCause envisagée — {r[2]}. Contrôle et limites — {r[3].rstrip(".")}.\n\n{r[9].rstrip(".")}. Pilote proposé — {r[10]}. Vérifier par {r[17]}. Cible conditionnelle {r[14]}.\n'
(D/'03-AMDEC.md').write_text(s)
blocks=lines("""
B1|Entrée USB-C|J1 reçoit le 5 V et les données. D1 à D5 dérivent les décharges près du connecteur. U2 sépare USB5 et VBUS. La TVS en amont reste exposée aux surtensions durables.|Conserver la protection locale et limiter la consommation avant logiciel. La rampe et le disjoncteur nominal de 1,307 A ne donnent aucune autorisation de courant USB. Vérifier la détection de source, le court-circuit à chaud et le retour après défaut.
B2|Charge et distribution|U1 AXP2101 gère le pack et VSYS. J3.1 positif, J3.2 sonde, J3.3 masse à vérifier sur contrepartie. U2 protège le seul trajet USB.|Exiger un pack protégé avec sonde et faisceau prémonté. Qualifier courant, température, polarité et mode de charge. Contrôler 0x18, 0x62, 0x63 et 0x64. Tester la terminaison puis la reprise sans démarrage. Confirmer VMID et SW avant tout pontage.
B3|Autorisation et extinction|SW1 rejoint PWRON. ALDO4 fournit VLOGIC à EN de U3 et au rappel IRQ. PWROK U1.29 est libre. L’ESP ne peut établir sa propre alimentation.|Créer une mémoire matérielle à courant faible, au repos à zéro, alimentée avant U3. Seul un appui validé peut armer. Détection indépendante du relâchement, arrêt forcé, perte de source et défaut prioritaire effacent l’autorisation. Combiner avec la validité PWROK. Un réveil de U1 ne doit jamais armer la mémoire. L’inhibition doit aussi forcer les rails caméra hors tension.
B4|Conversion et reset|VSYS alimente U3. PG aboutit sur une entrée de U4, tandis que R14 et C12 commandent ESP_EN séparément.|Conserver TPS63802 pour abaisser ou élever selon VSYS. Ajouter un superviseur de reset compatible drain ouvert et empêcher le redémarrage en batterie faible. Vérifier plage du 3,3 V, saturation et stabilité. Garder FB éloigné de LX1 et LX2.
B5|Alimentation et interface caméra|U1.18, U1.19 et U1.16 rejoignent directement J2.11, J2.4 et J2.10. Le capteur reste à débrancher.|Retirer la liaison ALDO3 vers V15. Générer 1,5 V depuis le 3,3 V par TLV75515P commandé, pour rendre le cœur indépendant de la consigne ALDO3. Interrupteurs bloqués au repos sur ALDO1 et ALDO2. Vérifier tensions réelles avant ouverture et en service. Étudier des LDO fixes si la protection des deux autres rails échoue. Ne jamais réunir des sorties.
B6|Calcul, radio et données|U4 reçoit D0 à D7, PCLK, VSYNC et HREF. Il fournit MCLK et les commandes et pilote U1 par I²C. D+ et D− desservent l’USB natif.|Définir une adaptation par direction, y compris le bus SCCB bidirectionnel. Tester démarrage sans firmware, horloge et intégrité des fronts, retour de masse USB et DVP, portée sur monture. Rendre les défauts de flux détectables à distance.
B7|Commandes et signalisation|SW2 et SW3 rejoignent U4. SW1 dépend de U1. IRQ est sur TP20 avec R6. D9 fournit un témoin visuel.|Choisir scrutation des événements mémorisés ou liaison IRQ dédiée compatible en tension. Réserver les GPIO après contrôle des broches de démarrage. Différencier les poussoirs par relief. Proposer confirmation sonore sur le récepteur, à valider hors connexion. Prévoir un guide de lumière au-dessus ou sous l’optique, avec cloison opaque.
B8|Intégration et thermique|Pince, boîtier, optique et pack restent à qualifier sur maquette.|Fixer le PCB par appuis et retenues hors antenne. Maintenir la caméra par berceau et clip avec reprise de nappe. Éviter la colle sur optique et cellule. Isoler la cellule des vis. Ajouter une surveillance locale indépendante au port et au contact peau, capable de couper même sans firmware.
B9|Essai et assemblage|TP1 à TP21 donnent accès aux réseaux existants.|Ajouter des accès EN, DCDC1, PWROK, autorisation et TS, plus une masse de sonde proche. Prévoir détrompage et marquage du contact 1. Conserver quatre couches maximum, masse continue, passifs 0402 à 1206. Valider assemblage et vias selon le procédé JLCPCB retenu.
""")
s='# Architecture matérielle proposée P1F\n\nLa colonne de départ est la carte P1E. Les modifications ci-dessous sont des décisions d’étude. Chaque bloc renvoie aux fonctions, aux risques et aux essais correspondants.\n'
for i,t,a,b in blocks:
 f=[u[0] for u in units if i in u[2].split()]
 s+=f'\n## {i} – {t}\n\nFonctions {" ".join(f)}. Essais {" ".join(x.replace("F","V") for x in f)}.\n\n### État de départ\n\n{a}\n\n### Évolution proposée\n\n{b}\n'
s+="""
## Contrat de démarrage et d’arrêt

Le chemin de puissance reste J1, U2, U1, VSYS, U3 puis U4, avec le pack sur U1. Le chemin de commande est distinct. EN exige à la fois autorisation et alimentation valide. Un état indéterminé doit bloquer EN. En arrêt, viser EN ≤ 0,4 V, en marche EN ≥ 1,2 V. Le rappel proposé de 10 kΩ vers DCDC1 et les 100 kΩ vers la masse exigent un PWROK compatible. Ne pas tirer EN par le 3,3 V qu’il produit. DCDC1 nécessite sa propre inductance, son retour FB et ses condensateurs. Si DCDC1 n’est pas garanti, reconsidérer la source de commande.

Le rappel de 1 kΩ simulé sur DCDC1 accélère sa décharge mais consomme environ 3,3 mA à 3,3 V. Étudier une décharge active et un blocage direct de EN par la mémoire d’arrêt. Confirmer par lot l’état des DCDC2 à 5. Une voie activée nécessite la boucle et les composants de puissance appropriés. Une voie inutilisée ne peut rester ouverte que suivant les règles de la variante désactivée.

Un appui bref ne modifie pas la mémoire en marche. La commande d’arrêt normal laisse au logiciel le temps de terminer la trame et d’isoler les interfaces, avec une limite matérielle à définir. Un appui forcé ou un défaut critique coupe sans attendre. Prévenir toute réalimentation par USB, UART, SCCB et GPIO.

Avant acquisition, tenir PWDN haut, respecter RESETB et éviter tout signal injecté sur domaine éteint. Avec DVDD externe, stabiliser DOVDD puis AVDD puis DVDD. Attendre au moins 5 ms après DVDD avant de libérer PWDN, fournir XVCLK au moins 2 ms avant accès et attendre 20 ms après libération de PWDN ou du reset selon la séquence OV3660 §2.4.2. Confirmer l’usage du cœur externe sur le module livré. Isoler les signaux avant extinction.

## Composants supplémentaires à sélectionner

Le verrou, l’anti-rebond et la temporisation d’arrêt doivent fonctionner sur le domaine permanent, à la tension minimale du pack et sans réveil par retour USB. Vérifier consommation, remise à zéro, perte lente et rebonds. Le superviseur de reset doit maintenir U4 en reset pour toute tension invalide. Les deux interrupteurs caméra exigent blocage hors tension, chute compatible sous charge et décharge maîtrisée. Le LDO fixe nécessite une entrée découplée, une commande rappelée au repos et une capacité effective stable. Les traducteurs de niveaux doivent être compatibles avec le sens des lignes, leur fréquence, les fronts et la haute impédance hors alimentation. Le choix du circuit thermique doit permettre une coupure indépendante de U4. Les références et le stock de ces ajouts restent ouverts.
"""
(D/'04-Architecture.md').write_text(s)
mapping=lines("""
B1|J1|Recevoir énergie et données dans les deux orientations du câble
B1|D1 D2|Dériver les décharges sur la paire USB avec faible capacité
B1|D3 D4|Protéger séparément les deux contacts de configuration réversibles
B1|D5|Écrêter les impulsions sur le 5 V avant U2, vérifier dissipation en défaut permanent
B1|R1 R2|Signaler le rôle de consommateur sur chaque orientation, sans mesure du courant autorisé
B1|U2|Isoler le port sur défaut et maîtriser la mise sous tension, sans protéger le trajet batterie
B1|R3|Fixer le seuil nominal de disjonction à environ 1,307 A
B1|R4 R16|Établir le seuil de sous-tension par le pont UV
B1|R17 R18|Établir le seuil haut du pont OV, nominal 5,376 V à vérifier aux tolérances
B1|C36|Découpler localement l’amont avec une capacité limitée à l’insertion
B1|C37|Régler la rampe de U2 pour limiter le courant de charge des capacités aval
B1|C4|Stabiliser VBUS après protection à l’entrée du chargeur
B2|J3|Raccorder sans soudure le pack, sa sonde et la masse
B2|U1|Arbitrer USB et batterie, gérer charge et mesure, fournir les domaines régulés
B2|C1|Découpler la broche batterie du gestionnaire
B2|C2 C3|Partager la réserve d’énergie de VSYS pendant les transferts de source
B2|C20|Dériver les fronts rapides sur VSYS près du gestionnaire
B2|C25|Stabiliser la référence analogique de U1
B2|C26|Découpler VMID, confirmer capacité et câblage selon mode de charge
B2|C27|Stabiliser le domaine RTC maintenu en veille
B2|C30 C31 C32 C33 C34 C35|Répartir le découplage des entrées alimentées par VSYS, vérifier utilité et implantation de chaque capacité après choix des voies
B3|SW1|Transmettre la demande mécanique à PWRON, ajouter une prise en compte autonome par le verrou
B3|D6|Dériver les décharges du bouton de marche
B3|R5|Rappeler VLOGIC à zéro, réaffectation à EN à étudier après séparation de ALDO4
B3|R6|Tirer IRQ au niveau haut, revoir la source de rappel et le raccordement à U4
B3|C28|Stabiliser ALDO4, réévaluer si la voie est supprimée
B4|U3|Réguler à 3,3 V malgré le franchissement de cette tension par VSYS
B4|L1|Stocker et transférer l’énergie de commutation, vérifier saturation à chaud et résistance série
B4|R9 R10|Fixer le retour de régulation à environ 3,31 V, vérifier la précision cumulée
B4|C5 C6|Fournir le courant pulsé d’entrée du convertisseur
B4|C7|Réduire la boucle haute fréquence à l’entrée
B4|C8|Absorber les composantes rapides en sortie
B4|C9 C10 C11|Réduire le creux pendant une rafale, vérifier la capacité sous polarisation et la stabilité
B4|R11|Tirer la sortie PG à drain ouvert, valeur à revoir avec la temporisation
B4|R14 C12|Retarder le relâchement du reset, intégrer la condition PG et une décharge rapide
B5|J2|Recevoir les 24 contacts de la nappe, vérifier face active, verrouillage et contact 1
B5|C14 C16 C29|Stabiliser chaque sortie caméra sous échelon de charge, répartir entre régulateur et interrupteur
B5|C17 C18 C19|Fermer localement le trajet haute fréquence de chaque domaine caméra
B5|R24 R25|Rappeler les lignes SCCB vers le domaine caméra pour éviter une injection depuis V33
B5|R32 R33|Permettre isolation en diagnostic et adaptation série de l’horloge ou du reset, aucune translation à zéro ohm
B6|U4|Acquérir, horodater, transmettre, gérer les modes et l’USB après démarrage
B6|C21 C22|Soutenir localement le module pendant les pointes radio et les fronts rapides
B6|R12 R13|Rappeler le bus de U1 à 3,3 V, vérifier niveaux et injection hors tension
B6|R15|Maintenir le démarrage normal et permettre la récupération via BOOT
B6|R19 R20|Amortir les fronts USB et préserver la symétrie des deux lignes
B6|R26 R27 R28|Définir l’état au reset, vérifier les broches de configuration et la tension mémoire avant montage
B6|R29 R30 R31|Éviter des entrées flottantes, revoir en cas de réaffectation GPIO ou diagnostic
B7|SW2 SW3|Déclencher les deux commandes secondaires avec retour mécanique
B7|R21 R22|Garantir un repos haut pour chaque bouton secondaire
B7|D7 D8|Évacuer les décharges des boutons secondaires
B7|D9|Indiquer visuellement l’état et l’acquisition sans éblouir la caméra
B7|R23|Limiter le courant du témoin et ajuster sa luminosité
""")
assoc={}
for b,refs,why in mapping:
 for ref in refs.split():
  assert ref not in assoc
  assoc[ref]=(b,why)
catalog={r[0]:r for r in rows(P/'Catalogue.csv')[1:]}
ns=rows(P/'Reseaux.csv')[1:]
parts=[]
for r in rows(P/'Implantation.csv')[1:]:
 ref,val=r[:2]
 nets=[n[0] for n in ns if any(x.split('.')[0]==ref for x in n[1].split())]
 assert nets,ref
 if ref.startswith('TP'):b,why='B9','Accès de banc à '+val+' pour '+('référence de mesure' if val=='GND' else 'observer le signal sans sonder les broches du circuit')
 else:b,why=assoc[ref]
 us=[u for u in units if b in u[2].split()]
 fs=' '.join(u[0] for u in us)
 parts.append([ref,val,*catalog.get(ref,['']*5)[3:5],', '.join(nets),b,fs,fs.replace('F','V'),why])
assert len(set(x[0] for x in parts))==len(parts) and set(assoc)==set(catalog)
save('05-Composants.csv',['Repère','Valeur P1E','Candidat','Code catalogue','Réseaux','Bloc','Fonctions','Essais','Justification'],parts)
save('06-Tracabilite.csv',['Fonction','Service','Blocs','Risques','Essai','Critère et méthode','Statut'],[[i,t,b,rs,i.replace('F','V'),v,'Qualification ouverte'] for i,t,b,rs,a,v in units])
s='# Justification des repères de la P1E\n\nLes codes catalogue ne garantissent pas la disponibilité. Les fonctions sont déduites du câblage et des valeurs. Les composants projetés figurent dans le chapitre architecture.\n'
for i,t,a,b in blocks:
 s+='\n## '+i+' – '+t+'\n'
 for r in parts:
  if r[5]==i:s+=f'\n- {r[0]}, {r[1]} sur {r[4]}. {r[-1]}. Essais {r[7]}.\n'
 if i=='B8':s+='\nÉléments mécaniques et thermiques hors nomenclature implantée.\n'
(D/'05-Composants.md').write_text(s)
print(len(parts),len(assoc),len(am),len(units))
