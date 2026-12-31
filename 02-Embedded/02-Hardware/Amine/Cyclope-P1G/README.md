# Cyclope GEN3 · Développement P1G

**Contraintes obligatoires dès le lot 108** — [Quatre couches de cuivre maximum et formats impériaux de 0402 à 1206 inclus](108-contraintes/README.md). Les cartes principales 90 et 107 à huit couches sont exclues de la fabrication. Les conserver uniquement pour comparaison.
[Base principale quatre couches 112](112-arret/README.md) · [Projet KiCad](112-arret/KiCad/Quatre/Principal.kicad_pro) · [Réseaux à reprendre](112-arret/reprise.csv). Routage incomplet, fabrication interdite.


**Banc uniquement.** Ne pas commander cette carte, brancher le capteur ou effectuer d’essais portés. Le travail de conception et la qualification se poursuivent. La référence de départ reste [P1E](../Cyclope-P1E/Dossier/LISEZ-MOI.md).

## Référence historique de banc à huit couches

[Carte principale 90](90-fronts/KiCad/Marge/Principal.kicad_pro) · [Verrou avec surveillance 90](90-fronts/KiCad/Protege.kicad_pro) · [Deux sondes 67 de 10 kΩ](67-plages/Sonde/KiCad/Sonde.kicad_pro) · [Touches 21](21-humidite/KiCad/Limite/Touches.kicad_pro) · [Assemblage 3D](95-faisceau/Banc90.blend) · [Composants](90-fronts/ensemble.csv) · [17 fils](95-faisceau/cablage.csv)

Commencer par le [bilan autonomie et thermique](105-chronometrage/README.md), le [budget thermique actualisé](104-ailettes/README.md), les [limites thermiques](65-tempe/README.md), les [défauts du faisceau et les incompatibilités de sonde](67-plages/README.md) et le [registre des preuves](10-suivi/index.html). Les versions antérieures ci-dessous documentent les arbitrages.

**Ne pas mélanger les révisions.** Depuis le lot 85, J4.6 et J1.6 portent INH. Le montage 77 avec verrou 80 et maquette 82 est historique. Consulter le [contrôle de compatibilité et le retrait USB](94-retrait/README.md).

Pour étudier la protection du faisceau, commencer par le [comparatif avec régulateur 103](103-regulateur/README.md), le [câblage 101](101-retour/README.md) et les [limites impulsionnelles 102](102-milieu/README.md). Les coupons restent externes à la maquette.

Pour les essais de coupure et de retour USB, ouvrir la [paire 90](90-fronts/README.md), sa [figure](90-fronts/maintien.svg) et la [fiche de mesure](90-fronts/mesures.csv). Comparer au [témoin 88B](88-impulsion/README.md). La broche 6 a changé de fonction au lot 85.

Pour le banc de défauts caméra, comparer la [variante Filtre 71](71-rappels/README.md) au témoin 64 avec la [séquence 70](70-sequence/README.md). Pour la perte de commande GPIO39, ouvrir [Marge 72](72-reset/README.md).

[Essai de montage 75](75-integration/README.md) · [Vue de dessous et coupe](75-integration/integration.svg) · [Carte de commande double face](75-integration/KiCad/Touches.kicad_pro)

## Parcours de lecture

**Comparaison des jauges sur banc** · [Décision du lot 56](56-jauge/README.md) · [Cuivre de la carte séparée](56-jauge/Cuivre.png)

**Carte d’étude P1G-55 et banc de jauge** · [Décisions et limites](55-telemetrie/README.md) · [Schéma](55-telemetrie/Schema.pdf) · [Projet KiCad](55-telemetrie/KiCad/Telemetrie/Principal.kicad_pro) · [Composants](55-telemetrie/ensemble.csv)

**Variante pour la reprise de charge P1G-54** · [Résultats et limites](54-reprise/README.md) · [Schéma](54-reprise/Schema.pdf) · [Projet KiCad](54-reprise/KiCad/Reprise/Principal.kicad_pro) · [Gabarit spécifique](54-reprise/Points.html)

**Carte principale P1G-52B** · [Projet KiCad](52-retours/KiCad/Separes/Principal.kicad_pro) · [Retours ESD et limites](52-retours/README.md) · [24 points de test](52-retours/Points.html)

**Point d’entrée pour les élèves** · [Maquette actuelle](52-retours/Cyclope-Separes.blend) · [Schéma intégré](52-retours/Schema52B.pdf) · [Inventaire actuel](52-retours/ensemble.csv) · [Décisions et limites](20-reception/README.md) · [Registre interactif hors ligne](10-suivi/index.html) · [Guide de vérification](10-suivi/README.md) · [AMDEC consolidée](10-suivi/AMDEC.csv)

1. Lire les [besoins système](../Cyclope-P1F/Documents-R3/01-Systeme.md) puis le [rapport initial](01-validation/Cyclope-P1G.pdf). Il explique les arbitrages et les blocages.
2. Choisir une fonction dans la [matrice du cycle en V](01-validation/Mesures/CycleV.csv). Identifier le critère associé et les [modes de défaillance](01-validation/AMDEC.pdf).
3. Rejouer les [bancs et contrôles](01-validation/LIRE.md). Comparer les résultats et expliquer les limites avant de proposer une modification.

## Journal des étapes

|Étape|Référence|Résultat et décision|
|---|---|---|
|01 · Revue de conception|P1E, P1F R3, R4|27 exigences, 48 scénarios. DRC sans erreur après remplissage. Dix erreurs ERC. Défaut fugitif reproduit. Conserver ESP32-S3-WROOM-1-N16R8. Tester le verrou et les protections indépendamment.|
|02 · [ESD et routage des retours](02-esd/README.md)|Trois variantes KiCad, 84 cas LTspice|C retenue comme essai. Cinq risques ESD ajoutés. Vérification IEC sur appareil ouverte.|
|03 · [Pistes de puissance](03-puissance/README.md)|KiCad BAT6 et 24 cas LTspice|Chute BAT calculée de 70 mV à 1,2 A contre 147 mV sur P1E. Schéma historique maintenu pour comparaison.|
|04 · [Maquette Blender](04-coque/README.md)|Trois largeurs, 48 cas thermiques, 12 gabarits de prise|18 mm étudiés. Insertion et thermique non validées. Découpe refusée au DRC.|
|05 · [Verrou de marche](05-verrou/README.md)|Deux ERC, 144 cas LTspice|Isolation de SAFE améliorée. Deux démarrages sur six interrompus par la temporisation. Versions rejetées.|
|06 · [Commande au relâchement](06-relachement/README.md)|108 cas LTspice, banc KiCad routé|Aucun départ avant relâchement observé. Coupure sur blocage en marche jusqu’à 10,05 s.|
|06b · [Retours de masse](06-relachement/README.md#06b--révision-des-retours)|Deux couches, 12 cas LTspice|42 vias, DRC et parité sans défaut. Chute continue estimée comparable.|
|07 · [Prise et coque](07-usb/README.md)|KiCad, Blender, 324 combinaisons et 12 essais LTspice|9/12 gabarits au nominal. Retrait du surmoulage proposé ≥ 0,7 mm. Dix erreurs ERC sur U1.|
|08 · [Charge et jauge](08-charge/README.md)|Schéma isolé, 153 cas LTspice|BQ24074 et MAX17048 à l’étude. La CTN seule dépasse la plage supposée dans 24 cas sur 27.|
|09 · [Fenêtre de température](09-temperature/README.md)|Deux ERC, 1 056 cas LTspice et 3 072 calculs indépendants|Référence fixe retenue pour étude. Deux défauts simples neutralisent la seconde protection.|
|10 · [Registre de vérification](10-suivi/README.md)|55 scénarios et 27 obligations|Suivi des preuves par fonction. Aucune clôture matérielle sur une simulation seule.|
|11 · [Alimentations caméra](11-camera/README.md)|Trois ERC, 212 cas LTspice|Une surintensité persistante et une surtension exigent des protections distinctes. Variante à cœur interne conditionnelle.|
|12 · [Interface ESP32 et caméra](12-interface/README.md)|136 broches vérifiées, 51 cas LTspice et compilation passive|16 GPIO différents. Profil généré pour diagnostic uniquement. Adaptation de niveaux sur banc distinct.|
|13 · [Verrou supervisé](13-superviseur/README.md)|Quatre ERC, un banc routé et 307 cas LTspice|Départs prématurés reproduits sous variation de SYS. Régulation et nouvelle commande EN retenues pour banc.|
|14 · [Commandes supérieures](14-commandes/README.md)|Carte 34 × 8 mm, maquette Blender, 126 essais LTspice|Accès des deux côtés. Un film conducteur de 1 kΩ peut toujours simuler un appui.|
|15 · [Budget thermique et radio](15-budget/README.md)|576 simulations et contrôles KiCad du lot 07|La diffusion longitudinale réchauffe la cellule. Mesurer les temps actifs.|
|16 · [Paire USB](16-paire/README.md)|171 vias et 72 cas LTspice|Détour D− supprimé. Impédance et ESD à mesurer.|
|17 · [Protection avant U2](17-entree/README.md)|Quatre ERC et 288 cas LTspice|RC 4,7 µF à tester. Surtension durable et courant d’appel encore ouverts.|
|18 · [Intégration et verrou latéral](18-integration/README.md)|Carte 41 × 20 mm, Blender et 120 cas LTspice|Prévoir le rappel EN à la réception. Le faisceau et la fixation restent à intégrer.|
|19 · [Nomenclature et substitution](19-catalogue/README.md)|53 fiches, empreinte TI et 90 essais LTspice|52 références indiquées disponibles après changement de boîtier du TCA9406.|
|20 · [Revue d’intégration](20-reception/README.md)|28 projets audités, 60 risques, 27 obligations|Les cartes restent des bancs séparés. Validation physique indispensable.|
|21 · [Fuite sur la commande](21-humidite/README.md)|Quatre cartes et 624 simulations|68 Ω, 330 Ω et 100 nF retenus pour le banc. Échec à 100 Ω de fuite.|
|22 · [Appuis et vibrations](22-maintien/README.md)|Blender, KiCad et 48 réponses fréquentielles LTspice|Portée libre de 20 mm. Le gonflement réel du pack reste à confirmer.|
|23 · [Réception et preuves](20-reception/README.md)|Registre et contrôles sur archive|Le formulaire conserve la décision de revue.|
|24 · [Détrompage](24-detrompage/README.md)|90 simulations, KiCad et gabarit Blender|Deux interfaces distinctes. Vérifier les cassettes et la continuité sur banc.|
|25 · [Contrats électriques](25-interfaces/README.md)|10 contrôles de netlist et 324 cas LTspice|J3 harmonisé, rappel EANA rétabli, activation caméra filtrée.|
|26 · [Carte principale](26-commande/README.md)|8 feuilles, 140 broches contrôlées indépendamment, 144 cas LTspice|Vérifier la perte de commande I²C. Schéma de banc sans routage intégré.|
|27 · [Boîtiers des traducteurs](27-format/README.md)|KiCad et 144 cas LTspice|Conserver PW en première intention. Alternative RJW plus compacte et plus chère.|
|28 · [Placement intégré](28-placement/README.md)|157 empreintes, 144 cas LTspice|Variante RJW sur le contour du lot 16. 376 liaisons à router.|
|29 · [Convertisseur](29-conversion/README.md)|KiCad et 96 cas LTspice|LX1 et LX2 sous 2 mm. Carte partiellement routée, 349 liaisons manquantes.|
|30 · [Deux routages quatre couches](30-liaisons/README.md)|144 cas LTspice et deux cartes partielles|115 liaisons ouvertes sur le profil fin. Renforcer BAT et reprendre la paire USB.|
|31 · [Distribution batterie](31-batterie/README.md)|Trois cartes et 144 cas LTspice|Couloir BAT sur In3 pour le prochain essai. 71,74 mV au pire simulé. 112 liaisons ouvertes.|
|32 · [Routage interne](32-interne/README.md)|Deux cartes et 72 cas USB sous LTspice|87 à 91 liaisons ouvertes. Revoir la distribution VIO et le retour des signaux.|
|33 · [Plan VIO et PCLK](33-vio/README.md)|Deux cartes et 168 cas LTspice|Continuité VIO, GND et PCLK. 80 connexions ouvertes. Reprendre AVDD et les horloges.|
|34 · [Horloges et AVDD](34-horloges/README.md)|Trois cartes et 240 cas LTspice|Supprimer la dérivation de R312. R311 et AVDD restent trop longs. 81 à 85 liaisons ouvertes.|
|35 · [Retours de masse et horloges](35-distribution/README.md)|Deux cartes et 160 cas LTspice|AVDD à 16,08 mm et dérivation R311 à 3,66 mm. IN7 reste ouvert.|
|36 · [Commande XCLK](36-commande-xclk/README.md)|Deux contrôles KiCad, 160 cas LTspice et diagnostic compilé|Mesurer les quatre réglages de GPIO11 sur charge fictive. Aucun flash.|
|37 · [Bus image et vias remplis](37-donnees/README.md)|Deux cartes et 108 cas LTspice|46 connexions ouvertes sur huit couches. Seulement deux bits complets. Faire qualifier le procédé POFV.|
|38 · [Huit bits et intégration](38-dvp/README.md)|KiCad, Blender et 216 cas LTspice|40 connexions ouvertes. Vérifier la fiche de J3 et la synchronisation.|
|39 · [Synchronisation côté ESP32](39-commandes/README.md)|KiCad et 520 cas LTspice|33 connexions ouvertes. Amortissement des fronts à étudier sur la carte.|
|40 · [Amortissement à la source](40-amortissement/README.md)|KiCad, Blender et 440 cas LTspice|22 Ω sur trois sorties de U302. 34 connexions ouvertes dont TP12. Reprendre C203.|
|41 · [Arrêt et télémétrie](41-arret/README.md)|KiCad et 216 cas LTspice|STOP et BAT_SCL reliés. 30 connexions ouvertes. Tester la perte de R402 et du faisceau.|
|42 · [Charge et retours](42-charge/README.md)|KiCad, Blender et 306 cas LTspice|Trois résistances supprimées. 25 connexions ouvertes. Tester la fuite vers USB500.|
|43 · [Rappels USB500 et STOP](43-rappels/README.md)|Trois variantes KiCad et 576 cas LTspice|680 Ω retenus pour essais. Fuite de 1 kΩ et rupture du chemin d’arrêt non couvertes.|
|44 · [Bouton et mesure du convertisseur](44-commutation/README.md)|KiCad, Blender et 96 cas LTspice|BTN3 et TP42 reliés. 23 connexions ouvertes. Utiliser une sonde de 10 MΩ.|
|45 · [Alimentation USB-C](45-entree/README.md)|KiCad, Blender et 216 cas LTspice|USB5, RC et VBUS reliés. 17 connexions ouvertes. Charge réduite possible et défaut 20 V non couvert.|
|46 · [USB-C et retour ESD](46-configuration/README.md)|KiCad, Blender et 408 cas LTspice|CC2 reliée. 15 connexions ouvertes. Vérifier la dissymétrie USB et les fuites sur prise humide.|
|47 · [Inhibition de charge](47-inhibition/README.md)|KiCad, Blender et 400 cas LTspice|GATE reliée. 14 connexions ouvertes. Vérifier la rupture de R101 et la polarisation de TS.|
|48 · [Synchronisation caméra](48-references/README.md)|KiCad, Blender et 592 cas LTspice|HREF et VSYNC reliés. R313 et R314 supprimées. 10 connexions ouvertes et fronts caméra à caractériser.|
|49 · [Repos du capteur](49-capteur/README.md)|KiCad, Blender et 776 cas LTspice|R305 et R306 à 2,2 kΩ. Six connexions ouvertes dont les deux commandes côté ESP32.|
|50 · [Commandes et configuration](50-pilotage/README.md)|KiCad, Blender et 744 cas LTspice|Seize signaux caméra reliés. Deux ouvertures sur BAT et INT_N. R303 et R304 à 2,2 kΩ.|
|51 · [Continuité et sondage](51-continuite/README.md)|KiCad, Blender et 276 cas LTspice|Zéro connexion ouverte. TP12 et INT_N reliés. Fabrication suspendue.|
|52 · [Retours USB et marge de protection](52-retours/README.md)|Deux variantes KiCad, Blender et 1 044 cas LTspice|52B retenue pour étude. Pas de marge garantie entre U5 et U2.|
|53 · [Reprise de charge et limites de commande](53-entree/README.md)|Deux tests KiCad et 192 cas LTspice|R17 à 39,2 kΩ écartée. Revoir la protection amont de U2 et U103.|
|54 · [Reprise de charge et alimentation de U103](54-reprise/README.md)|KiCad, Blender et 848 cas LTspice|Variante à deux résistances supplémentaires. Reprise à 5,25 V simulée. Protection sous défaut à revoir.|
|55 · [Sonde et information de charge](55-telemetrie/README.md)|KiCad, 1 680 cas LTspice et banc ESP32-S3 compilé|Rappels à 2,2 kΩ. CHG bas reste ambigu. Protection thermique indépendante à qualifier.|
|56 · [Jauge et courant signé](56-jauge/README.md)|Carte de banc KiCad, 668 cas LTspice et lecteur compilé|BQ27421-G1A à tester sur émulateur. La carte 55 conserve sa MAX17048.|
|57 · [Jeux et point chaud](57-coque/README.md)|Blender, trois cartes KiCad et 288 cas LTspice|Isolant déplacé. Pont thermique seul écarté pour le port sur la tempe.|
|58 · [Protection D+ en ligne](58-esd/README.md)|KiCad, Blender et 224 cas LTspice|D1 en face avant, retours séparés. Couplage avec V33 et immunité IEC à mesurer.|
|59 · [Protection D− et transmissions](59-paire/README.md)|KiCad, Blender et 168 cas LTspice|D2 en ligne dans les deux sens. La paire reste trop dispersée et les plans sont à reprendre.|
|60 · [USB sur In5](60-usb/README.md)|KiCad et 360 cas LTspice|16 mm en parallèle sur référence vérifiée par échantillonnage. Onze vias de plus. Impédance à confirmer.|
|61 · [Empilages JLCPCB et impédance](61-empilage/README.md)|10 contrôles KiCad, calcul de champ et 160 cas LTspice|Jeu de 125 µm étudié. Dispersion encore excessive sur 3313.|
|62 · [Impédance et passage USB](62-marges/README.md)|KiCad, 288 cas LTspice, 1 944 positions Blender|1080 et jeu de 145 µm pour essai. Conserver la coque initiale si la fiche retenue passe.|
|63 · [Inhibition de charge](63-inhibition/README.md)|KiCad, Blender et 1 912 cas LTspice|R125 de 5,1 kΩ couvre une ouverture simple. Le contact CE reste critique.|
|64 · [Reprise thermique](64-reprise/README.md)|Deux cartes KiCad et 504 cas LTspice|R120 de 1,33 kΩ à essayer. Contrôler la polarisation de TS avec CE haut.|
|65 · [Arrêt thermique au contact](65-tempe/README.md)|KiCad, Blender et 784 cas LTspice|Le verrou reste arrêté au refroidissement dans le modèle. Budget thermique incompatible avec deux heures garanties à 35 °C.|
|66 · [Sondes passives et verrou](66-fils/README.md)|Deux cartes KiCad, Blender et 528 cas LTspice|Quatre ruptures simples détectées à sec. Un pont entre signaux reste critique.|
|67 · [Plages distinctes des sondes](67-plages/README.md)|KiCad et 1 032 cas LTspice|Verrou 67 et deux CTN de 10 kΩ uniquement. Le pont franc est détecté. Des ponts résistifs masquent encore la surchauffe.|
|68 · [Écran côté tempe](68-ecran/README.md)|Blender, quatre projets KiCad et 96 cas LTspice|Variante écartée. L’écran refroidit la surface accessible mais réchauffe la coque sous les sondes.|
|69 · [Recadrage et cadence](69-cadrage/README.md)|KiCad, Arduino, test C++ et 216 cas LTspice|Tampon partagé et attente résiduelle en HTTPS. Les 5 Hz et la thermique restent à mesurer.|
|70 · [Commande progressive caméra](70-sequence/README.md)|KiCad, Arduino, injections C++ et 81 cas LTspice|Limiter les sorties de U401 au besoin courant. Une fuite peut encore alimenter la caméra après reset.|
|71 · [Rappels caméra](71-rappels/README.md)|Deux cartes KiCad et 144 cas LTspice|Filtre pour comparaison IN29. Gain à 10 kΩ contre 28 mW supplémentaires en service.|
|72 · [Retour au repos de U401](72-reset/README.md)|Trois variantes KiCad et 528 cas LTspice|R401 à 1,33 kΩ pour le banc. Une broche bloquée haute exige une autre protection.|
|73 · [Chien de garde matériel](73-veille/README.md)|Carte de laboratoire KiCad et 186 cas LTspice|Commande de MR_N indépendante de GPIO39. Le démarrage et le signal de vie doivent être qualifiés.|
|74 · [Signal de vie et fraîcheur](74-vigilance/README.md)|Deux compilations, deux projets KiCad et 162 cas LTspice|TP21 sur banc, envoi HTTPS daté, arrêt en cas de perte de progression. Réception Android à vérifier.|
|75 · [Surveillance au verso des touches](75-integration/README.md)|KiCad, Blender et 168 cas LTspice|Carte de 34 × 8 mm conservée. Jeu de 1,05 mm à vérifier sous appui. Amortir WDI au départ.|
|76 · [Amortissement du signal de vie](76-depart/README.md)|KiCad, Blender et 144 cas LTspice|Relier TP46 à J13. R404 de 68 Ω préserve les niveaux simulés. Vérifier la tenue du fil.|
|77 · [Fil coupé et couplage](77-parasites/README.md)|Deux cartes KiCad, Blender et 504 cas LTspice|R404 passe à 330 Ω avec C3 de 3,3 nF. Un pont de 1 kΩ peut encore imiter un signal valide.|
|78 · [Faisceau des touches](78-faisceau/README.md)|Blender, KiCad et 112 cas LTspice|Dix conducteurs. La coupure de V33 ou de MR_N laisse les touches actives et supprime la surveillance.|
|79 · [Surveillance sur le verrou](79-local/README.md)|KiCad, Blender et 381 cas LTspice|Sept fils pour commandes et surveillance. VALID bloquée masque deux demandes de coupure.|
|80 · [Effacement direct](80-effacement/README.md)|KiCad, Blender et 318 cas LTspice|VALID ne peut plus bloquer les arrêts simulés en marche. Un pont sur SAFE peut encore les empêcher.|
|81 · [Deux voies d’arrêt](81-voies/README.md)|KiCad, Blender et LTspice|Variante écartée. Un appui maintenu pendant la surchauffe peut remettre le produit en marche au relâchement.|
|82 · [Faisceau du verrou](82-liaison/README.md)|Blender, KiCad et 216 cas LTspice|Six fils passent dans la cloison. Vérifier le rayon de courbure et la perte de masse.|
|83 · [Maintien à zéro](83-blocage/README.md)|KiCad, Blender et 208 cas LTspice|Q1 limite la fuite continue sur EN. Des pointes persistent au branchement.|
|84 · [Filtre du récepteur](84-recepteur/README.md)|KiCad et 408 cas LTspice|C41 à 2,2 µF réduit les pointes mais ralentit la décharge après rupture.|
|85 · [Blocage local](85-interdit/README.md)|Deux cartes KiCad, Blender et 736 cas LTspice|Utiliser exclusivement les deux cartes 85 ensemble. J4.6 commande INH. Le retour après décharge reste à qualifier.|
|86 · [Isolement de RUN](86-isolement/README.md)|Deux cartes KiCad, Blender et 708 cas LTspice|D5 limite le retour de courant. Vérifier le front de 5 µs et la marge de marche à froid.|
|87 · [Blocage accéléré](87-marges/README.md)|Deux cartes KiCad, Blender et 856 cas LTspice|Variante écartée. Défaut C42 et charge de R27.|
|88 · [Impulsions de commande](88-impulsion/README.md)|Deux cartes KiCad, Blender et 1 264 cas LTspice|88B est la base de mesure. Vérifier les reprises rapides et le maintien sous fuite.|
|89 · [Double rappel](89-polarisation/README.md)|Deux cartes KiCad, Blender et 818 cas LTspice|Variante rejetée. Retour entre VBUS et SYS et échec sur montée simultanée.|
|90 · [Fronts USB](90-fronts/README.md)|Deux cartes KiCad, Blender et 2 042 cas LTspice|Mesurer la vitesse de SYS et le maintien de V33. Le gain de Q2 change le diagnostic sur les fronts rapides.|
|91 · [Commande du fusible](91-uvlo/README.md)|592 cas LTspice, KiCad et Blender|Filtre efficace sur insertion, insuffisant en défaut prolongé ou sous contamination.|
|92 · [Limitation directe de EN](92-limiteur/README.md)|2 304 cas LTspice, KiCad et Blender|Variante écartée. La polarité, les fuites et le seuil bas rendent le démarrage incertain.|
|93 · [Protection intégrée](93-protection/README.md)|BQ24315, 1 225 cas LTspice, KiCad et Blender|Trois positions de moins. Retour vers USB, tension négative et mesure de cellule à traiter.|
|94 · [Retrait USB et faisceau](94-retrait/README.md)|620 cas LTspice, cinq cartes par montage, 17 fils|Conserver la paire 90 pour le banc. Réserve de déplacement et blocage inverse à mesurer.|
|95 · [Écartement des fils](95-faisceau/README.md)|160 cas LTspice, KiCad et Blender|Aucun contact entre fils dans la grille à ±0,25 mm. Vérifier les défauts résistifs et la tenue réelle.|
|96 · [Départ vers le verrou](96-depart/README.md)|692 cas LTspice, TPS22946 routé, contrôle des billes et du faisceau|Conserver comme variante. CL flottante, reprise et perte de EN à vérifier.|
|97 · [Coupure mémorisée](97-surintensite/README.md)|416 cas LTspice et coupon KiCad|La recharge déclenche la coupure sans défaut. Ne pas intégrer.|
|98 · [Filtrage du courant](98-filtrage/README.md)|640 cas et coupon KiCad|128 démarrages sans coupure. C4 en court-circuit masque le défaut.|
|99 · [Filtres](99-redondance/README.md)|336 cas LTspice et deux cartes KiCad|Double détecte les fuites après court-circuit mais une ouverture peut bloquer le démarrage.|
|100 · [Réarmement](100-rearmement/README.md)|128 cas et coupon KiCad|Deux contacts distincts pour le banc. RAZ maintenu bas expose à des réinjections.|
|101 · [Retour du verrou](101-retour/README.md)|80 cas et trois cartes KiCad|Aucun redémarrage simulé pendant la reprise. Nouvel appui efficace après disparition du défaut.|
|102 · [Point milieu commun](102-milieu/README.md)|744 cas et coupon KiCad|Une ouverture bloque encore un démarrage. Tenue impulsionnelle de R1 à qualifier.|
|103 · [Charge du verrou](103-regulateur/README.md)|608 simulations, quatre cartes KiCad et 48 configurations de mesure|Branches séparées à essayer. Décharge de AON à vérifier.|
|104 · [Nervures et bilan thermique](104-ailettes/README.md)|Deux maquettes Blender, quatre contrôles KiCad et 240 cas|Conserver la coque lisse. Budget de capture à vérifier sur mannequin.|
|105 · [Autonomie et temps par image](105-chronometrage/README.md)|180 scénarios électriques et thermiques, firmware instrumenté|À 35 °C aucun profil étudié ne garantit le service sous le seuil nominal.|
|106 · [Recadrage JPEG](106-jpeg/README.md)|27 images synthétiques, 324 cas LTspice et deux cartes KiCad|Coefficients préservés, volume radio variable. Essais caméra et téléphone requis.|
|107 · [Retour ESD D−](107-retour-esd/README.md)|Carte principale routée et 192 cas LTspice|Une descente de masse supplémentaire. Contrôler la susceptibilité de CE_N.|
|108 · [Contraintes de fabrication](108-contraintes/README.md)|Audit KiCad de 114 cartes|58 fichiers écartés. Contrôle bloquant pour les nouvelles cartes.|
|109 · [Reprise quatre couches](109-quatre-couches/README.md)|164 empreintes et 72 cas BAT|Format et couches conformes. 101 liaisons et 150 vias à reprendre.|
|110 · [Distribution](110-distribution/README.md)|KiCad et 216 cas LTspice|BAT, V33 et VIO continus. 90 liaisons et 150 vias à reprendre.|
|111 · [Commandes et arrêt](111-commandes/README.md)|KiCad et 584 cas LTspice|STOP, ISET et BLOCK continus. 69 liaisons ouvertes. Revoir la chute V33.|
|112 · [Arrêt et démarrage à froid](112-arret/README.md)|KiCad et 1 004 cas LTspice|Commandes continues. 51 liaisons ouvertes. Risque USB et chute V33 à traiter.|

Le dossier 01 est un instantané de la revue. Les étapes suivantes documentent leurs propres mesures, sans écraser celles du témoin. Une ligne de l’AMDEC est clôturée uniquement lorsque les critères de son scénario sont effectivement démontrés et la preuve identifiée.
