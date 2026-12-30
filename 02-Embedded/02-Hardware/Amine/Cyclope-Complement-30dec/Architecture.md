# Cyclope GEN 3 — revue de conception électrique du 30 décembre 2026

## Décision proposée

Préparer une maquette instrumentée sur émulateur limité, hors port sur le visage. Traiter T1 et T2 en premier. Conserver les protections autonomes même si le calculateur ne démarre pas. Différer le gel du schéma, la commande de série et les essais portés. Une perte d’image est ici classée perte de fonction. Si une personne se fie à cette image pour éviter un danger, réévaluer cette gravité et prévoir une alerte indépendante de perte de service.

Le besoin étudié est de capturer puis transmettre les images sans endommager le dispositif ni exposer le porteur à un échauffement dangereux. L’environnement comprend le porteur, la sueur, le froid, les efforts sur le câble, une source USB et le récepteur radio. L’étude couvre les deux cartes, le pack, le câble et les commandes nécessaires. L’optique, la qualité des algorithmes et la réception distante restent hors calcul.

## Architecture et fonctions

### F1. Alimenter et charger dans le boîtier batterie. Essais T2 et T8

USB-C 5 V vers protection d’entrée et détection CC, puis AXP2101 U1 relié au pack 1S protégé avec sonde. Deux Rd de 5,1 kΩ indépendantes. Respecter le courant autorisé par la source et le profil de cellule. Ne pas déduire ce courant de Rd. Prévoir 10 µF sur VBUS sous réserve de l’appel admissible, 1 µF sur BAT et deux 22 µF sur VSYS pour 22 µF utiles. Relire OTP, VOFF au registre 24h, TS et rails auxiliaires avant activation.

Avec une CTN de 10 kΩ à 25 °C et 50 µA, TS vaut 0,500 V. Les valeurs 1,3245 V à 0 °C et 0,2462 V à 45 °C dépendent de la courbe TH11. Déduire les seuils de la cellule retenue avec les tolérances de sonde et de source. À 1,5 A autorisé, le cas de charge à 400 mA atteint 1,69 W instantané sur le trajet linéaire. Vérifier la température réelle et réduire ou suspendre la charge. À 500 mA disponibles, le pack fournit encore 508 mA en pointe.

Pour 1 200 mAh et 80 % utiles, le budget batterie vaut 480 mA moyens sur deux heures ou 240 mA sur quatre. Les 443 mA simulés à 3,7 V sur le palier de base représentent 2,17 h par extrapolation. Mesurer à 5 et 10 images/s avant de choisir la masse du pack.

### F2. Distribuer et couper au départ. Essais T1, T4 et T5

VSYS vers TPS2553 U2 puis connecteur dédié détrompé. Rappel EN de 100 kΩ à zéro, FAULT à drain ouvert avec 10 kΩ vers un domaine compatible. RILIM de 15 kΩ à 1 % donne une plage étudiée de 1,61 à 1,80 A. Vérifier la dispersion réelle et la tenue de toute la chaîne en défaut. Un circuit autonome côté batterie doit démarrer U2 après détection de présence et autorisation locale. L’ESP distant ne peut pas assurer son propre démarrage. Prévoir contact pilote fermé en dernier et ouvert en premier, coupure mémorisée sur défaut, réarmement après retrait et contrôle.

W1 en cuivre AWG 24, 0,205 mm² par fil, 30 cm. Avec 0,01724 Ω·mm²/m, la paire vaut 50,5 mΩ à 20 °C. Il reste environ 60 mΩ aux contacts pour une boucle de 110,5 mΩ. À 1,45 A, chute de 160 mV et perte de 232 mW. Répartir au plus 55 mΩ sur le retour pour viser 80 mV de décalage. Séparer la mesure de masse du trajet de puissance.

Le défaut résistif échappe au limiteur. À titre d’exemple, 10 Ω sous 4,2 V idéaux dissipent 1,76 W à seulement 420 mA. Prévoir protection mécanique contre l’eau, détection d’humidité avant mise sous tension et sondes locales aux deux bouts avec arrêt indépendant à sécurité positive. Dimensionner le seuil de coupure sous la limite de contact applicable diminuée de l’erreur de mesure, du gradient et de la montée après coupure. Mesurer ces trois termes sur boîtier fermé. Aucune température sûre ne peut être fixée sans matériau et durée de contact.

### F3. Maîtriser l’insertion à l’arrivée. Essai T4

Placer la protection ESD au connecteur avec retour court. Les PESD5V0S1UL D1 et D2 restent candidates ESD. Le claquage modélisé à 6,4 V est déjà supérieur aux 6 V absolus de VIN du TPS63802. Le pic calculé à 5,914 V dépasse de 414 mV la limite de service. Prévoir en aval du connecteur un interrupteur local à montée contrôlée, blocage inverse et protection surtension, avant les capacités et U3. Exiger une tenue amont adaptée aux transitoires mesurés. Vérifier que la tension normale maximale reste sous le seuil minimal de coupure et que seuil maximal plus dépassement dynamique reste sous 5,5 V.

Pour 20 µF et 4,2 V, une rampe linéaire de 0,5 ms demande 168 mA hors charge. Viser 200 mA maximum, soit au moins 0,42 ms pour cette capacité. Recalculer avec la capacité maximale réelle. Maintenir U3 inhibé pendant la rampe. Un interrupteur supplémentaire de 30 mΩ coûterait 44 mV à 1,45 A. Réintégrer cette perte dans les simulations avant sélection.

### F4. Réguler et ordonnancer la puissance. Essais T5, T8 et T10

TPS63802 vers ESP32-S3 et régulateurs caméra. À VIN, deux 10 µF et 100 nF pour 10 µF utiles. En sortie, trois 22 µF et 100 nF pour 33 µF utiles. Vérifier sous polarisation et température les minima TI de 4 et 7 µF respectivement et la stabilité avec les charges locales. Pont 511 et 91 kΩ, VFB de 0,5 V à ±1 %. En passant les résistances de 1 % à 0,1 %, l’intervalle statique calculé passe de 3,220–3,398 à 3,269–3,346 V hors dynamique. Préférer 0,1 % pour la maquette. Bobine 470 nH, 26 mΩ. Le témoin TI donne 3,199 A crête, soit 3,84 A avec 20 % de marge. Avec 5,5 A de saturation nominale, vérifier une crête inférieure à 4,58 A à inductance et température réelles, ainsi que le courant efficace admissible.

Le mode réduit espace capture et émission et réduit leur cadence. Avant chaque salve, estimer la chute à partir des tensions et courants sous deux charges connues. Refuser toute salve dépassant le budget prédit, arrêter proprement si le mode réduit ne tient plus. Ne réarmer qu’après récupération confirmée sous charge, avec hystérésis supérieure au bruit et au rebond mesurés. Garder la coupure matérielle active.

Enveloppe.csv reprend les 16 sollicitations de 50 ms de Reserve. Hypothèses proposées pour le tri, SYS au moins 2,80 V pour 200 mV de garde sur VOFF supposé à 2,60 V, courant de ligne au plus 1,45 A pour environ 10 % de réserve sur 1,61 A. Recalculer avec VOFF lu. Ces tensions à vide servent aux essais sur émulateur.

- À 3,0 V, aucun palier testé ne convient. Préparer l’arrêt avant cette zone.
- À 3,2 V, démarrer les essais à 453 mA sur le 3,3 V. Tester ensuite 600 mA, SYS minimal 2,875 V. À 910 mA, marge de 4,48 mV et demande supérieure de 97 mA au seuil bas de limitation.
- À 3,4 V, retenir 750 mA. À 910 mA, la demande dépasse le budget de 16,5 mA.
- À 3,7 V, essayer 910 mA. La demande de ligne atteint 1,247 A.

Contrôle analytique en régime établi, cellule usée. I admissible vaut le minimum de 1,45 A et (V à vide − 2,8 V) / 0,34 Ω. Courant de sortie estimé = 0,85 × I × (V à vide − 0,61652 Ω × I) / 3,40 V. Les plafonds théoriques sont 388, 728, 908 et 1 017 mA respectivement. Ils excluent les nouveaux composants et les appels rapides. Une capacité seule pour fournir les 310 mA excédentaires de 910 à 600 mA pendant 50 ms avec 0,2 V de chute demanderait 77,5 mF. Réduire la simultanéité des charges est prioritaire.

### F5. Commander les deux cartes sans réalimentation. Essais T6 et T7

Séparer I²C de gestion AXP à 1,8 V et ESP à 3,3 V du bus local caméra. Remplacer la paire BSS138 seule par une interface bidirectionnelle à drain ouvert garantissant haute impédance et courant Ioff spécifié quand l’un ou l’autre côté est hors tension. Autorisation matérielle si les deux rails sont valides, désactivation avant leur chute. Inclure IRQ, PG et toutes les autres liaisons traversantes. À 100 kΩ de charge résiduelle, viser moins de 0,1 V en veille, soit un budget global de 1 µA. Si les fuites cumulées dépassent ce budget, ajouter une décharge commutée dimensionnée par R ≤ 0,1 V / somme des fuites et vérifier le temps de décharge.

Commencer à 100 kHz et 2,2 kΩ par domaine. Pour 200 pF par segment, montée RC de 30 à 70 % en 0,8473 × R × C = 0,373 µs. Le modèle Retour atteint déjà 0,556 µs avec adaptation. Courants de tirage maximaux théoriques à zéro volt de 0,82 et 1,50 mA. Contrôler la somme si les segments conduisent ensemble. À 400 pF, environ 0,93 µs simulé laisse peu de marge. Viser 200 pF câblage et protections inclus. Liaison atteint 0,758 V bas côté AXP pour 0,8 V pris comme limite dans v05. Vérifier la spécification exacte et les décalages de masse.

### F6. Alimenter et synchroniser le capteur. Essais T3 et T9

Après validation du 3,3 V par PG et supervision, maintenir RESET actif et les sorties isolées jusqu’à validation de chaque rail selon l’ordre IADIY. Le réseau ESP 10 kΩ et 1 µF a une constante de 10 ms, sans garantie du temps de reset. U5 TLV75515 à 1,5 V et U6 XC6206 à 2,8 V, 1 µF en entrée et sortie chacun et 100 nF près des broches. Ajouter une commande externe au XC6206 sans EN si une séquence indépendante est requise. Si IO à 1,8 V, prévoir un rail dédié et refaire le bilan.

Sur 150 mA de stress répartis de 25 à 75 %, chaque branche peut demander 112,5 mA. Viser au moins 135 mA par régulateur avec 20 % de réserve sous les hypothèses v05. À 3,0 V en amont du 2,8 V, il reste seulement 200 mV pour chute interne et tolérances. Vérifier à chaud ou remplacer U6. Perte cumulée simulée jusqu’à 221 mW. Valider séparément le courant IO. Prévoir adaptation unidirectionnelle pour XCLK, RESET et PWDN vers le capteur, données DVP et synchronisations vers ESP, adaptation bidirectionnelle pour SCCB. Vérifier délais et marges de configuration et maintien à la fréquence du module. À l’arrêt, bloquer les échanges avant de couper les rails.

## Plan de vérification et de clôture

Chaque T correspond à la ligne du même nom dans Risques.csv qui donne le pilote proposé. Pour chaque essai, consigner révision carte, pack ou émulateur, firmware, OTP, température, instruments, incertitudes, courbes et verdict sous preuves/Tn. Tous les essais physiques restent ouverts. Réviser les scores après chaque preuve et avant toute mise en fabrication.

1. T1. Sur maquette déportée, sans cellule, injecter défauts résistifs calibrés puis circuit ouvert de sonde. Vérifier le refus d’activation humide, la coupure avant limite thermique documentée et l’absence de reprise spontanée. Répéter après flexion et cycles d’insertion. Bloquer si limite ou mesure manquante.
2. T2. Simuler CTN ouverte, court-circuitée et hors plage, avec processeur bloqué. Exiger inhibition de charge dans chaque défaut, respect du courant USB autorisé et des limites pack et jonction en boîtier fermé. Qualifier ensuite le pack protégé.
3. T4. Sur source limitée, tester câble présent, insertion sous tension, contact pilote défaillant, rebonds de 1 à 100 µs et retrait des deux côtés. Sonder directement VIN. Exiger 5,5 V maximum en service et aucune excursion hors limites absolues, y compris négatives. Vérifier courant de rampe puis qualifier ESD selon le niveau produit à définir.
4. T10. À vide puis sous charge, balayer température, tolérances et délestage. Exiger 3,0 à 3,6 V après établissement, jamais plus de 3,6 V au démarrage, PG cohérent et aucune saturation.
5. T5 et T8. Rejouer les 16 cas sur émulateur en commençant par les faibles charges, avec limitation et arrêt sur dépassement. Mesurer simultanément SYS, VIN, 3,3 V, courant, PG et FAULT. Vérifier le refus des pointes hors budget et l’absence de redémarrage en mode autorisé. Tester aussi USB présent et retiré. Corriger le modèle avec les mesures.
6. T6. Couper chaque domaine séparément, tirer chaque ligne puis toutes ensemble. Vérifier après décharge moins de 0,1 V sous 100 kΩ et respect des limites d’injection de chaque broche. Tester la reprise.
7. T7. Mesurer les deux masses et les signaux pendant les pointes radio. Exiger montée ≤ 1 µs, niveaux conformes à chaque récepteur et absence de blocage. Refaire en fin de vie du câble.
8. T3. Avant de raccorder le capteur, obtenir plan du flex et variante IO. Vérifier chaque broche sur charge fictive, niveaux et chronologie conformes aux deux fiches. Suspendre le raccordement si une limite manque.
9. T9. Mesurer rails, reset, horloge et première image au démarrage et après coupure partielle. Le modèle franchit 1,425 V à 1,408 ms et une charge à 1,2 ms est prématurée. Exiger la séquence fournisseur et une trame valide à chaque reprise. Vérifier ensuite transmission continue et autonomie à 5 et 10 images/s.

## Lecture de l’AMDEC et provenance

Les risques sont des hypothèses de conception. Gravité S de 6 à 7 pour une dégradation majeure, 8 pour une perte principale, 10 pour une blessure possible sans avertissement. Occurrence O de 3 pour un cumul rare, 4 à 5 pour un scénario occasionnel, 7 pour une exposition répétée. Détection D de 5 à 6 pour une simulation partielle et 7 à 9 pour un contrôle faible à très improbable. Aucune fréquence terrain disponible. NPR = S × O × D, criticité = S × O. Seuil de travail proposé de 100, action systématique si S ≥ 9. Les cibles Oc = 2 et Dc = 3 supposent une prévention matérielle ou logicielle démontrée et des tests de défaut reproductibles. La gravité reste inchangée. Un NPR cible bas ne lève aucune réserve de sécurité.

Source locale Documents/Projects/Cyclope-Project/02-Embedded/02-Hardware/Amine/GEN3-LTspice-v05, branche CYCLOPE_GEN3_HW, HEAD observé 5bb33ab. Voir rapports/Complement.md, Validation.md, Dimensionnement.md, Modeles.md, BOM.csv et sources/tps.txt §8.1. Les huit tableaux copiés dans donnees sont les entrées archivées. Relancer python3 calculs.py pour régénérer Enveloppe.csv et Priorites.csv. Les points après franchissement des limites du modèle expriment une demande théorique. Les 372 cas annoncés par verification.txt ne sont pas de nouveaux essais. Aucune simulation des modifications proposées ni mesure sur prototype dans cette revue.
