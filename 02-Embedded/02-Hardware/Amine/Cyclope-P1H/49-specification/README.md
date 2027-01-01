# H49 · Spécification système GEN3 monocarte

**[H154 · Premier routage complet](../154-chgled/README.md)** · Zéro liaison ouverte. Les 108 écarts au profil de référence et la qualification de la charge bloquent la fabrication. L’indication de charge relève du matériel sans intervention de l’ESP32. Vérifier la luminosité dès le démarrage sur carte vierge.

**[H151 · Essai GPIO12](../151-passage/README.md)** · 3 ouvertures. Référence maintenue en H150.

**[H150 · Distribution 3,3 V](../150-v33/README.md)** · 3 ouvertures, comparaison des 28 vias et calcul local de résistance.

**[H149 · CLK2](../149-rc/README.md)** · 3 ouvertures, essai de largeur V33 en échec.

**[H148 · Accès BOOT](../148-clk2/README.md)** · 4 ouvertures.

**[H147 · ARM_N](../147-armn/README.md)** · 4 ouvertures, CLK2 et GPIO12 restent à raccorder.

**[H146 · PWROK](../146-pwrok/README.md)** · 5 ouvertures, séquence de reset à qualifier.

**[H145 · TP21 et charge](../145-charge/README.md)** · 6 ouvertures, U1.1 isolée.

**[H144 · R112](../144-r112/README.md)** · 7 ouvertures, passage de bord expérimental sur In1.

**[H143 · ARM38](../143-arm/README.md)** · 8 ouvertures, R112.1 isolée.

**[H142 · CLR2_N](../142-clr2/README.md)** · 9 ouvertures, U601.13 reliée à U110.4.

**[H141 · Commande RUN](../141-run/README.md)** · 10 ouvertures, cinq pastilles RUN reliées.

**[H140 · Rappel de GPIO12](../140-gpio12/README.md)** · 11 ouvertures, U110.3 isolée.

**[H139 · GPIO13](../139-gpio13/README.md)** · 12 ouvertures, GPIO13 raccordé.

**[H138 · Bus caméra SCCB](../138-sccb/README.md)** · 13 ouvertures. SIO_C et SIO_D raccordés, mesure de la marge de lecture requise.

**[H137 · Veille caméra PWDN](../137-veille/README.md)** · 14 ouvertures. Drain de Q2 raccordé à J2.17, GPIO13 encore ouvert.

**[H136 · Rappel de veille caméra](../136-pwdn/README.md)** · 15 ouvertures. J2.17 rejoint R39, drain Q2 encore isolé.

**[H135 · Réinitialisation RESETB](../135-reset/README.md)** · 16 ouvertures. RESETB raccordé aux sept pastilles, sensibilité à SCK à qualifier.

**[H134 · Commande EN_IO](../134-enio/README.md)** · 17 ouvertures. Trois commandes caméra raccordées, pont arrière V33 à qualifier.

**[H133 · Commande analogique EN_A](../133-ena/README.md)** · 18 ouvertures, EN_A raccordée et couplage étudié. EN_IO reste interrompue.

**[H132 · Requête analogique de la caméra](../132-reqa/README.md)** · 19 ouvertures, les trois requêtes rejoignent U301. EN_A et EN_IO restent interrompues.

**[H131 · Commande du cœur caméra](../131-core/README.md)** · 21 ouvertures, EN_CORE raccordé, EN_IO et EN_A à reprendre.

**[H130 · Rail AL2 et tensions à J2](../130-al2/README.md)** · 23 ouvertures, commandes caméra à raccorder.

**[H129 · Rail AL1 et mesure amont](../129-rails/README.md)** · 24 ouvertures, AL2 reste à raccorder.

**[H128 · Bus AXP et démarrage](../128-sda/README.md)** · 26 ouvertures, bus continu et niveaux à qualifier.

**[H127 · Horloge AXP et rail caméra](../127-axp/README.md)** · 31 ouvertures, SDA et commandes incomplètes.

**[H126 · Commandes et caméra](../126-camera/README.md)** · CT1, LED_A et ADC_A raccordés.

**[H125 · VLOGIC et sérigraphie](../125-passages/README.md)** · 43 connexions ouvertes, lisibilité après montage à vérifier.

**[H124 · Commandes et démarrage](../124-commandes/README.md)** · ESP_EN et SIO_D reliés, SIO_C incomplet.

**[H123 · Départs et vidéo](../123-departs/README.md)** · Onze voies reliées, connexions ouvertes.

**[H122 · Plans et découplage caméra](../122-couloirs/README.md)** · 75 connexions ouvertes, dont BAT et trois branches de VSYS.

**[H121 · Schéma complet et premier routage monocarte H72](../121-monocarte/README.md)** · 120 connexions ouvertes et 50 g non démontrés.

**[H119 · Profondeur de J2 et trajet du flex](../119-butee/README.md)** · La cote de butée impose de revoir H118. Vérifier la languette IADIY et la polarité avant montage.

**[H118 · Centrage de J2 et de la baie optique](../118-contour/README.md)** · Décalage vertical de 2,25 mm à qualifier. Extension locale écartée pour conflit avec la zone antenne.

**[H117 · Alerte sur le sens des contacts de J2](../117-module/README.md)** · Vérifier hors tension le croisement possible des contacts 10 et 15 avant tout essai caméra.

**[H116 · Nappe et retour de J2](../116-retour-j2/README.md)** · La géométrie de J2 ne garantit pas la cible de 1 nH. Contrôler le flex avant placement.

**[H115 · Motifs critiques des onze voies](../115-motifs/README.md)** · Comparer les quatre forces au retour de masse mesuré. Aucun passif ajouté.

**[H114 · Commutation de HREF et VSYNC](../114-synchro/README.md)** · PCLK 10 MHz à vérifier sur mire. Contrôler les fronts parasites et les excursions avant routage.

**[H113 · Préparation au front descendant](../113-temporisation/README.md)** · Le front descendant corrige le cas tardif sans ajout. La temporisation rejette la salve de 1 ms mais ne garantit pas la coupure sur perte de V33.

**[H112 · Durée de confirmation caméra](../112-duree-confirmation/README.md)** · Le RC déplacé rejette le parasite isolé mais accepte une salve longue. Un relâchement tardif de GPIO12 reste dangereux.

**[H111 · Deux conditions pour RESETB](../111-double-condition/README.md)** · Le parasite H110 est rejeté dans le banc. Une coïncidence avec la perte de GPIO12 reste dangereuse.

**[H110 · Effacement commun de la caméra](../110-effacement-gpio12/README.md)** · Le premier parasite après arrêt ne libère plus RESETB. Un parasite entre les ordres reste dangereux, y compris avec un contrôle logiciel juste avant le second front.

**[H109 · Maintien local du reset caméra](../109-reset-local/README.md)** · La porte tient le reset déjà inhibé. Le relais après libération de GPIO12 et la reprise de Q2 restent ouverts. Filtre RC écarté.

**[H108 · Comparaison V33 et DOVDD](../108-comparaison-rails/README.md)** · Le comparateur réduit le courant de retour, mais la coupure reste tardive et RESETB peut remonter. Variante écartée.

**[H107 · Isolation des commandes caméra](../107-isolation-commandes/README.md)** · Le délai de détection laisse passer un courant en panne rapide. RESETB reste à sécuriser. Aucun ajout produit.

**[H106 · Perte du cœur et retour vers V33](../106-effacement/README.md)** · Qualifier les défauts de DVDD en aval de J2 et les injections via les commandes. Vérifier U81 pendant la pointe de capture, y compris aux limites de seuil.

**[H105 · Autorisation des onze sorties](../105-autorisation-video/README.md)** · Qualifier la haute impédance avant coupure. Tout défaut impose de bloquer la capture, arrêter XCLK et remettre les deux bascules à zéro avant réarmement explicite.

**[H104 · Adaptation octuple du bus vidéo](../104-octet/README.md)** · Conserver le comparatif de coût et de surface avec le récepteur octuple. Vérifier la libération de toutes les données si PWDN reste bas.

**[H103 · Qualification vidéo aux tensions limites](../103-extremes-video/README.md)** · Comparer la liaison directe et la réception à hystérésis sur les onze lignes avant de sélectionner la BOM. Vérifier les délais à 2,8 V et les injections.

**[H102 · Commutation simultanée du bus vidéo](../102-retour-commun/README.md)** · Contrôler HREF, VSYNC et PCLK lors des transitions simultanées des huit données et qualifier la force du pilote avec la nappe verrouillée.

**[H101 · Fenêtres de mesure vidéo](../101-croisement/README.md)** · Couvrir les transitions de charge avec pré-déclenchement et corrélation des fronts vidéo. Deux croisements simulés, vérification sur module en attente.

**[H100 · Tolérances du pont de retour](../100-pont/README.md)** · Croiser les extrêmes du pont avec les deux conditions de source et la pointe de courant agrégée.

**[H99 · Réception vidéo à source haute](../99-pointe-haute/README.md)** · Vérifier les onze entrées avant, pendant et après la pointe, avec les tensions locales et les écarts de masse.

**[H98 · Séquence IO et AV](../98-commutateurs/README.md)** · Exiger la qualification aval avant chaque rail suivant et la coupure des voies avant les ALDO.

**[H97 · Réception du module caméra](../97-pointe/README.md)** · Vérifier les capacités effectives près du capteur et les impédances aller et retour avec J2 verrouillé. Répéter après vibrations. Mesurer les deux extrémités de la nappe.

**[H96 · Réarmement caméra](../96-inhibition/README.md)** · Vérifier la perte de chaque rail indépendamment de sa commande. Maintenir l’inhibition au retour de tension et contrôler les impulsions parasites. La lecture logique seule ne qualifie pas les rails.

**[H95 · Isolation vidéo](../95-video/README.md)** · Préserver le retour actif au niveau bas de XCLK en cas de défaut. Toute substitution doit démontrer la maîtrise des impulsions et des retours hors tension.

**[H94 · Capture et radio](../94-capture/README.md)** · Vérifier simultanément le niveau vidéo et le seuil du WROOM à la montée et à la retombée du courant. Conserver les contrôles de rails même avec envoi différé des images.

**[H93 · Commandes caméra](../93-commandes/README.md)** · Réserver I²C1 au capteur. Garder GPIO12, 13, 14 et 21 en drain ouvert sans rappel interne. Contrôler les transitions depuis le reset et la veille avant libération du routage.

**[H92 · Cadence caméra](../92-horloges/README.md)** · Vérifier la fréquence réelle dès la première impulsion, la source S3 et les six réglages PLL avant réveil et après tout changement de format. Interdire la simple substitution de 24 MHz dans le pilote actuel.

**[H91 · Force des sorties caméra](../91-force/README.md)** · Vérifier la force réellement appliquée avant et après sortie de veille, contrôler les retours SIOD et vidéo sur le même profil et inhiber la capture sur erreur.

**[H90 · Repos volontaire](../90-repos/README.md)** · Vérifier le niveau des onze entrées vidéo avant et après libération, la suppression des rappels avant reprise et le recours immédiat à la protection matérielle si le logiciel échoue.

**[H89 · Perte de DOVDD](../89-maintien/README.md)** · Vérifier la différence de tension entre chaque broche et DOVDD lors de la coupure, y compris si la broche est en haute impédance. Mesurer les retours et la diaphonie des réseaux éventuels.

**[H88 · Commande de coupure](../88-commutation/README.md)** · Vérifier simultanément le délai complet du détecteur à l’ouverture, les niveaux vidéo et la capacité ajoutée sur les commandes. Solution SN74CB3Q16244 écartée.

**[H87 · Perte du rail récepteur](../87-retours/README.md)** · Vérifier simultanément les courants de retour vidéo et commandes, la libération des sorties et l’ordre des rails pendant une capture interrompue.

**[H86 · Variante DVP](../86-adaptation/README.md)** · Vérifier la force des sorties, les seuils, les entrées flottantes et la coupure avant toute sélection du traducteur.

**[H85 · Priorité caméra](../85-ov3660/exigences.md)** · OV3660 et WROOM prioritaires. USB 5 V sans PD, seuil voisin de 6 V à valider. Aucune exigence de tenue prolongée à 9 ou 20 V. Préserver ESD et protections transitoires et inverses. Cette décision prévaut sur les explorations H82 et H83.

**[H84 · Fin et reprise de charge](../84-vbus-axp/exigences.md)** · Vérifier sur la carte vierge la protection TS du profil usine. Distinguer présence USB, droit de tirage, phases de charge et limitations à la restitution utilisateur.

**[H83 · Défauts successifs](../83-ovp/exigences.md)** · Distinguer une inhibition temporaire de l’acquittement du défaut de surintensité. Vérifier la combinaison des deux sur carte vierge et en veille.

**[H82 · Chaîne amont USB](../82-entree/exigences.md)** · Vérifier simultanément D5, C36, les pentes sur IN et les deux entrées de commande de U2 avant validation des protections.

**[A81 · Réception mécanique](../81-prise/exigences.md)** · Vérifier séparément la prise, la pression de branchement, le retrait et la fermeture sur la même face, dissipateur fixé. Inclure les accessoires captifs dans M50.

**[H80 · Essais de reprise](../80-reprise/essais.csv)** · Vérifier séparément la perte de présence, la descente de EN/UVLO, la reprise de charge et le maintien en veille. Qualifier les composants avant U2 pour chaque profil de défaut retenu.

**[H79 · Réception USB](../79-vbus/README.md)** · Vérifier les seuils avec la dérive thermique et les fuites en fin de vie, le délai de retrait et le réarmement après défaut. Distinguer détection VBUS, autorisation de courant et démarrage utilisateur.

**[H78 · Réception F1, F4, F5, F6 et F9](../78-autonomie/README.md)** · Vérifier simultanément la masse maximale, la tension de pointe, les températures et 36 000 images distinctes reçues sur deux heures. Documenter les tailles JPEG et les durées réelles de traitement et de transfert.

**[A77 · Assemblage et port sans vision](../77-acces/exigences.md)** · Pince PA11 réversible, sans outil ni pièce libre. Capot facile, J2 et J3 sur la même face, dissipateur et carte en place. Préassemblage JLCPCB à confirmer, raccordement local limité à la caméra et au pack. Essais utilisateurs et M50 obligatoires.

**[H76 · Profil usine et découplage](../76-axp/README.md)** · Vérifier les séquences normales et rapides ainsi que les dépendances des sorties auxiliaires avant de valider le raccordement des convertisseurs inutilisés.


**M50 · exigence impérative du propriétaire au 1er janvier 2027.** La masse maximale du produit complet prêt à porter est de 50,00 g au pire cas, pince comprise, pour chaque variante et configuration. Inclure pack protégé et sonde, câblage et connecteurs, PCBA complet, caméra et nappe, boîtier, boutons, joints, fixations, plaque aluminium, pâte thermique, isolant et tous les consommables restant assemblés. Cumuler les maxima garantis et les tolérances sans compensation statistique. Réserver la marge de mesure et vérifier au banc sur balance étalonnée. Toute limite manquante maintient V6 ouvert.

Cette révision gouverne les études suivantes. Les variantes P1E, P1F, P1G et H01 à H48 restent des témoins. Leurs conclusions ne sont applicables que pour les hypothèses conservées. Aucune dérogation implicite. La version physique historique ne met pas en œuvre cette spécification.
Voir aussi [la branche pilote de chaque fonction et les feuilles matérielles prévues](../53-integration/branches.csv) et [les conditions de réception du dossier KiCad](../53-integration/README.md).


## Lire dans l’ordre

1. [Exigences et réception V1 à V18](fonctions.csv), puis [allocation des responsabilités](allocation.csv).
2. [Contrat ESP32, Android et maintenance](interface.md). Les temporisations et profondeurs de journal sont des propositions d’essai.
3. [AMDEC de révision](AMDEC.csv), [traçabilité](cycleV.csv) et [registre historique à réexaminer](heritage.csv). Régénérer avec python3 tracabilite.py depuis ce dossier. Une référence documentaire ne vaut pas validation.

## Architecture de référence

Un PCB pour touches, sondes et alimentation, quatre couches cuivre au plus, plan de masse continu. Pour les formats impériaux concernés, 0402 à 1206 inclus. Priorité au catalogue JLCPCB avec équivalences documentées avant exception. Enveloppe RFQ du 30 décembre, fichiers cyclope-p1.blend et coupe integration.blend, sans agrandissement. Maximum 100 × 29 × 16 mm hors pince. Contour initial 42 × 19 mm à vérifier en volume utile. USB par dessous, accès bilatéral aux touches, maintien antivibratoire et joints. Valider la plaque aluminium et la pâte isolante avec contrôle de pression, isolement, écart antenne, échauffement peau et cellule.

USB-C 5 V avec protection ESD sur interfaces accessibles, limitation d’appel, surtension, surintensité et court-circuit avant AXP2101. Vérifier la capacité effectivement vue au branchement. Respect du courant autorisé dès la carte vierge. Pack 1S protégé avec CTN. SYS vers TPS63802 puis ESP32-S3. Rappels du bus énergie 2,2 kΩ uniquement après validation des niveaux et des retours. Points de mesure accessibles, ponts 0 Ω utiles à l’isolement et rappels 10 kΩ sur GPIO libres compatibles après revue des straps. Aucun verrou externe. La consommation de veille AXP est à mesurer sans seuil éliminatoire. Maintenir les deux heures en fonctionnement.

Caméra OV3660 sans IR. Candidat [H48](../48-veille/README.md) à deux rails 2,8 V commutés et LDO cœur 1,5 V. Mesurer avant interrupteurs, vérifier après commutation sous charge, tenir RESET actif et horloge inhibée pendant les transitions. Justifier chaque chute et dissipation sur batterie, courant et température. Vérifier le sens inverse, y compris via signaux. GPIO14 SDA, 21 SCL, 12 RESET et 13 PWDN en drain ouvert, quatre rappels DOVDD commuté sans rappel 3,3 V. GPIO11 vers tampon MCLK isolant, comparer fronts à 24 MHz et les onze retours directs avec nappe. L’affectation des entrées ADC et les marges DVP restent à prouver. LED en façade près de l’objectif, RGB optionnelle, indication de charge autonome.

## Identification et test

Chaque composant, emplacement facultatif compris, et chaque point de test reçoit un repère unique et complet sur la sérigraphie blanche. Aucun nom de signal ni valeur sur la sérigraphie. Le schéma conserve tous les noms de réseaux. Le dossier de test relie les repères aux signaux. Les mentions BLIND SYSTEMS, Cyclope GEN3 et révision peuvent être réparties entre les deux faces. Le logo officiel blanc sans fond bleu est facultatif si l’espace manque. Voir [le contrôle des repères](../53-integration/README.md) et [l’option de maintenance de B2](../54-configurations/README.md).

## Conditions de passage

- Avant schéma produit, prouver amorçage et arrêt avec profil usine, rebranchement, touche coincée, défaut et watchdog. Fermer les incertitudes de niveaux, énergie USB, séquencement, isolation et température par calcul, LTspice et mesures sur matériel représentatif lorsque les modèles manquent. Un modèle de seuil n’identifie pas un comportement interne inconnu.
- Avant routage, présenter bilan monocarte, écarts, BOM à périmètre égal, coûts et disponibilité, valider empilage, jeux, antenne et ERC. Les 103 pièces et 45 références envisagées en H48 sont incomplètes. Comparer à 84/34 en P1E et 208/66 en P1G refusée. Aucun gain compté en retirant une protection.
- Après routage, contrôler parité schéma et PCB, DRC sans liaison ouverte, règles JLCPCB, retours de courant, pistes, vias, RF et implantation 3D. Refaire les essais aux limites et la revue de risques sur la révision réelle. Aucun envoi en fabrication.
- Essais système ESD selon IEC 61000-4-2, objectifs projet ±8 kV contact et ±15 kV air sur points applicables. Inclure décharges indirectes, charge, veille et flux actif, les deux polarités, surveillance rails et journaux, absence d’activation involontaire et contrôle après stress. Faire préciser le plan de conformité par le laboratoire.

## Revues après établissement des exigences

Consulter [le suivi des 18 essais](suivi.csv) et [les risques associés à H50–H56](risques-complementaires.csv), régénérés par python3 suivi.py. Les risques supplémentaires précisent les mécanismes de défaillance déjà recensés. Les nombres de lignes des différents registres ne s’additionnent pas pour mesurer le risque.

La [voie native AXP](../51-interruption/README.md) est prioritaire pour vérification sur banc. Le [partage par diode](../50-boutons/README.md) est un comparatif. Le [journal et le repli OTA](../52-maintenance/README.md) sont des modèles de référence à porter sur la cible. Aucun de ces essais ne ferme une exigence système à lui seul.

### Coupure et reset

La variante [H56](../56-double-surveillance/README.md) complète V2, V7 et V9. Elle surveille EN en plus de PG. Ne pas supposer que la détection de chute suffit pour mettre la caméra en sécurité. Vérifier la réaction sans code avant toute décision de schéma. Avec la protection SYS conservée, le [chiffrage de cette variante](../56-double-surveillance/budget.csv) compte 109 poses et 47 références. Ses [141 identifiants](../56-double-surveillance/reperes.csv) couvrent aussi deux options de montage et 30 points de test. L’allocation définit les fonctions à réaliser. Le choix du circuit reste conditionnel.

[H57](../57-arret-camera/README.md) complète V2, V3, V7 et V18. Refuser une temporisation RC seule. Vérifier les retours vers les ALDO et la séquence même si le pilote passe en haute impédance.

Pour V9, appliquer le [contrôle H58](../58-marquage/README.md) à la carte routée puis relire les Gerber. Chaque repère doit rester identifiable, quelle que soit sa longueur.

Pour V2, V3, V7 et V18, [H59](../59-inhibition/README.md) évalue un repli matériel. Garantir aussi la tenue de RESETB pendant la montée et vérifier les ouvertures de circuit avant qualification.

Pour V2, V3, V7 et V18, [H60](../60-autorisation/README.md) distingue la perte de commande de celle du rail physique. Toute perte de validité doit annuler les autorisations de capture. Exiger une nouvelle séquence complète après rétablissement des tensions. Le [contrat des deux fronts](../60-autorisation/interface.md) demeure expérimental.

Pour V2, V3, V7 et V18, [H61](../61-surveillance-camera/README.md) impose de démontrer que la détection précède la sortie de plage tout en permettant le démarrage au minimum en charge. La détection des pertes franches ne suffit pas. Le [contrat des temporisations](../61-surveillance-camera/interface.md) est une hypothèse de banc.

Pour V2, V3, V7 et V18, [H62](../62-mesure-camera/README.md) exige de distinguer le seuil côté carte de la tension au capteur et de vérifier la limite de courant inverse de chaque régulateur. Le [contrat de surveillance programmable](../62-mesure-camera/interface.md) demeure une variante. Aucune nouvelle consigne de rail approuvée.

Pour V2, V3, V7 et V18, [H63](../63-protection-retour/README.md) distingue les retours vers la source de ceux entre régulateurs. Vérifier le courant des rappels en veille et la validité de PG sur toute la chute de VIN.

Pour V2, V3, V7, V9 et V18, [H64](../64-masses-nappe/README.md) distingue la tension carte de celle au module. Qualifier les retours communs, la capacité effective et la retenue de la nappe. Mesurer la longueur des chemins de cuivre après routage. Voir le [protocole de charge](../64-masses-nappe/banc.md).

Pour V3, V4, V7, V9 et V18, [H65](../65-interface-dvp/README.md) exige de distinguer la marge de chaque ligne au GPIO de la mesure de tension carte. Contrôler les affectations du modèle constructeur contre le boîtier avant import et vérifier la reprise après perte des deux alimentations.

Pour V1, V2, V7, V9 et V18, [H66](../66-autorisation-usb/README.md) sépare l’accord du port, la protection de l’entrée, la charge et la mise en service. Distinguer le retour à 5 V après une surtension du débranchement complet. Vérifier la révocation au connecteur et l’amorçage ROM sur pack faible selon le [protocole](../66-autorisation-usb/interface.md).

Pour V1, V7, V9 et V18, [H67](../67-usb-esp/README.md) distingue ROM, Serial/JTAG et USB-OTG. Vérifier le retrait avec toute la capacité aval réellement couplée et mesurer séparément l’autorisation PC et la charge autonome.

Pour V1, V7, V9 et V18, [H68](../68-isolement-usb/README.md) demande de mesurer le retrait depuis le contact physique jusque sur l’entrée logique et de relever séparément le courant inverse pendant la décharge lente.

Pour V6 et V9, [H69](../69-surface/README.md) impose de contrôler les espaces entre caractères et de réserver les mentions produit et chaque repère sur les deux faces disponibles. Toute renumérotation doit rester cohérente du schéma aux rapports de test.

Pour V1, V3, V6, V8 et V9, [H70](../70-acces-marquage/README.md) vérifie la projection des accès, le repérage des premières pastilles de J2 et J3 et les distances bouton–TVS. Réserver les repères en même temps que les composants.

Pour V2, V3, V4, V6, V9 et V18, [H71](../71-esp32-s3/README.md) compare le WROOM au PICO et au S3R8. Le propriétaire impose U4 ESP32-S3-WROOM-1-N16R8, flash 16 Mio et PSRAM 8 Mio, avec son antenne intégrée. PICO et S3R8 restent uniquement des témoins. Vérifier la tension mémoire et les partitions sur cible sur le module imposé.

Pour V1, V3 à V6, V8 et V9, [H72](../72-wroom/README.md) étudie les dimensions du PCBA et les interfaces mécaniques. La base reste 100 × 29 × 16 mm hors pince tant que le propriétaire ne valide pas de nouvelles cotes. La variante 105,5 × 30 × 17 mm est un gabarit à comparer sur maquette.

Pour V5, V6 et V9, [H74](../74-masse/README.md) ventile la masse, les tolérances et le compromis thermique. La configuration X5.5 du gabarit H72 reste une option. Le scénario de plafonds de masse reste à démontrer. Pour V2, V3, V7 et V9, [H73](../73-sequenceur/README.md) écarte le remplacement direct de la logique caméra par les seuils fixes intégrés.

Pour V6, V8 et V9, [H75](../75-pcba/README.md) maintient 1 mm comme référence de calcul de la monocarte à quatre couches. Le budget conditionnel de 7,90 g inclut toute la brasure, les touches, les prises et le WROOM. Vérifier la déformation sous B2 et B3, la retenue et le jeu de la colonne. Toute nouvelle fixation reste comptée dans M50.
