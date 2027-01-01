# H159 · Passage des commandes caméra sur In2

[Projet KiCad de travail](Passage/Cyclope.kicad_pro) issu de [H157](../157-camera/README.md). La sérigraphie H156 reste celle du témoin. Identifier la variante par son dossier. Ni fabrication ni mise sous tension.

## Décision de routage

Le passage entre les vias BOOT et RUN manquait de 9,25 µm sur [H156 Angle](../156-distribution/README.md). Déplacer BOOT de 25 µm vers le haut et IO45_PD de 8 µm vers la droite et 25,5 µm vers le haut libère le passage. Le second via contraint SDA à gauche du couloir. Les coudes ARM_N et CLR2_N préservent les distances aux perçages. ESP_EN arrive 58 µm à gauche du centre de son via, dans la zone de perçage nominale de rayon 100 µm. Vérifier l’accrochage après chaque reprise de cette piste.

| Profil KiCad | H155 | H156 Angle | H157 | H159 |
|---|---:|---:|---:|---:|
| Référence du projet | 108 | 107 | 107 | [106](reference.json) |
| Expérimental H155 | 0 | 0 | 0 | [0](experimental.json) |
| 0,1016 mm entre signaux concernés | 12 | 0 | 0 | [0](1016.json) |
| 0,11 mm entre signaux concernés | non rejoué | 32 | 32 | [0](110.json) |

Le profil de référence conserve 39 écarts de largeur, 45 de jeu et 22 de retrait. Les essais spécifiques reprennent le profil expérimental H155 sur copie temporaire et durcissent uniquement les quatre jeux du couloir. Ils conservent notamment les dérogations de bord. Aucun changement de règle sur le projet. Le jeu minimal de 110 µm correspond exactement à la cible, avec 8,4 µm de plus que quatre mil. La marge de procédé reste à qualifier. Le retrait VRTC et CHGLED reste à 0,25 mm au lieu des 0,30 mm visés. Voir les [limites de fabrication](../156-distribution/Procede.md).

Les premiers essais après modification des deux vias ont révélé des conflits sur les deux faces. Après correction, [A](essais/A/reference.json) et [B](essais/B/reference.json) ont passé le contrôle à 0,11 mm mais porté le bilan initial à 111 et 109. L’entraxe horizontal entre départs des diagonales successives passe finalement à 111 µm. Il évite que les extrémités de deux sections horizontales soient trop proches. Les fichiers passage.py archivés sous A et B sont des témoins des paramètres, à rejouer uniquement dans une copie séparée du dossier.

## Intégration et risques

[ERC](erc.json), connectivité et parité sont contrôlés avec KiCad 9.0.8. [Comparaison des segments](Signaux.csv) et [inventaire des vias](Vias.csv). Conserver les 319 vias, dont 68 GND et 28 V33. Gain nul. L’enveloppe, les 166 implantations et les quatre couches restent identiques. La comparaison de contour et de composants ne constitue pas un essai d’accès ni une qualification mécanique. Le dépassement de masse au pire cas, la température de contact et les [risques électriques](AMDEC.csv) restent ouverts.

## Alimentation après remplissage

Sur les [17 réseaux contrôlés](Plans.csv), seules les surfaces de GND sur In1 et V33 sur In2 changent. La différence symétrique vaut respectivement 0,073 et 0,083 mm². Les [deux maillages](Convergence.csv) couvrent treize ports de masse et six ports V33. Les quinze autres géométries de puissance restent identiques. Les matrices VSYS et DOVDD et les modèles de charge sont ceux de [H158](../158-retours/README.md).

Sur [144 cas par carte](Marges.csv), 18 passent le filtre statique sur H159 et H157, contre 15 sur H155 et H156. Ce balayage contient des scénarios de contrainte volontairement sévères. Les fractions ne donnent pas une probabilité de réussite. Aucun changement de verdict depuis H157. L’écart maximal entre H157 et H159 est de 0,180 mV, comparable à l’écart entre maillages de H159 qui atteint 0,149 mV. Aucun gain électrique revendiqué.

Le [contre-calcul LTspice](R159.txt) reprend le [banc H158](R159.cir) avec le modèle TI du TLV75515P. Entre 14 et 15 ms, le [minimum IO module](Recoupement.csv) vaut 2,70276 V, la logique locale 2,70610 V, AV 2,69878 V, le cœur 1,47860 V et le WROOM 3,08346 V. Conditions Fiche, sans TX, 70 °C sur le cuivre, boucle de 80 mΩ à 25 °C et ALDO imposé à 2,716 V. Le modèle du cœur donne 34,38 mV de plus au plateau que le calcul en tolérance basse. Garder la valeur basse pour dimensionner. Les sources ALDO et interrupteurs restent modélisés par hypothèses. Les tests de défaut et l’ordre de démarrage de [H157](../157-camera/README.md) restent applicables et exigent une confirmation aval avant validation.

## Pourquoi un seul changement ne suffit pas

[108 scénarios de budget](Budget.csv) intègrent le rappel PWDN et, en acquittement, les deux rappels SCCB. Les 18 mA auxiliaires incluent les rappels. Le plafond de résistance série à chaud est la somme initiale AL1 et U151 augmentée de la marge de tension divisée par le courant IO total. Les charges sont imposées. La garde de 5 mV est exploratoire. Un résultat négatif pour un composant signifie que son remplacement par un court-circuit idéal ne suffirait pas.

| Profil à 3,32 V, boucle 80 mΩ, bus au repos, 18 mA auxiliaires | AL1 + U151 admissibles à chaud | Marge avec garde | SYS |
|---|---:|---:|---:|
| Fiche, batterie | 256,1 mΩ | −2,23 mV | 3,206 V |
| Fiche, USB 500 mA | 229,6 mΩ | −2,87 mV | 4,400 V |
| Capture, batterie | 137,7 mΩ | −6,51 mV | 3,192 V |
| Capture, USB 500 mA | 116,8 mΩ | −7,15 mV | 4,400 V |

AL1 atteint à lui seul 174,0 mΩ à 70 °C. L’hypothèse U151 est de 175 mΩ. En Capture à 18 mA, ni la seule reprise de piste ni le seul remplacement de U151 ne suffit sur batterie ou sous USB pour cette boucle. Sur batterie, SYS manque aussi de 8,2 mV par rapport au critère de 3,2 V. Mesurer les courants de la logique et du module, la résistance de nappe et la chute de U151 avant modification. Aucun changement de composant ni hausse de consigne. Les pointes observées dans [H64](../64-masses-nappe/README.md) imposent de conserver la limite supérieure.

## Reproduction

Dans une copie d’étude propre avec les dépendances de H156 à H158, lancer sous jetable.py à priorité basse `bash suite.sh` puis `bash simulation.sh`. Le premier script exige une destination sans matrices 159 préexistantes, car les extractions refusent tout écrasement. Le second contrôle le modèle et la signature du circuit avant de réutiliser un résultat. Le [journal](ChargeCPU.csv) conserve les admissions sur cinq secondes, les suspensions du seul calcul local et les reprises. Les fichiers sources et témoins précédents restent intacts.

## Domaine de fonctionnement sans substitution

[216 configurations](Domaine.csv) à cuivre 70 °C. Pour chacune, le [calcul](domaine.py) croise six répartitions du courant logique et trois états SCCB. Il évalue les tensions à résistance de nappe nulle puis à 100 mΩ. La relation affine à courant imposé donne une borne de boucle pour chaque rail. Le programme reteste les deux côtés de la borne lorsque les autres critères passent. La concentration de tout le courant logique sur un circuit est un essai de sensibilité. Les valeurs sont des hypothèses et des critères de banc, pas des limites garanties sur le module.

**Résultat.** Avec la garde de 5 mV sur IO et logique, 50 configurations passent à 40 mΩ et 42 à 80 mΩ. Aucune configuration Capture ne passe à 80 mΩ. À 40 mΩ les huit cas Capture favorables utilisent uniquement la batterie et supposent 6 mA auxiliaires au total. Aucun cas Pointe ne passe à ces deux valeurs. La somme des trois rappels simultanément bas peut déjà atteindre 5,49 mA. Il resterait alors seulement 0,51 mA dans les 6 mA pour le reste de la logique. Il faut mesurer la charge réelle.

| Capture sans TX, cellule 3,70 V et 140 mΩ | Boucle J2 et nappe max à 25 °C sur batterie | Sous USB 500 mA |
|---|---:|---:|
| 6 mA auxiliaires | 47,5 mΩ | 37,7 mΩ |
| 10 mA auxiliaires | 21,9 mΩ | 12,0 mΩ |
| 18 mA auxiliaires | Échec même sans nappe | Échec même sans nappe |

Pour le scénario à 6 mA, la borne basse calculée de tension à vide pour maintenir SYS à 3,20 V sur batterie passe de 3,323 à 3,458 V avec TX pour une cellule de 140 mΩ. À 400 mΩ elle passe de 3,399 à 3,619 V. La dichotomie sur 3,0 à 4,2 V a une résolution de 0,15 mV. Lorsque USB suffit à alimenter SYS, la valeur 3,0 V indique seulement la borne inférieure du balayage. Ne pas programmer ces valeurs comme seuils de coupure. La tension mesurée en charge, les transitoires, l’hystérésis, la protection du pack et les températures nécessitent une qualification distincte. Le calcul du complément USB ne modélise pas la fin de charge à 4,2 V.

**Point de reprise.** Conserver la séquence conditionnelle de H157. Sur banc à prévoir, relever le courant réel des cinq circuits locaux et des rappels en acquisition et en acquittement, la résistance quatre fils de chaque conducteur avec J2, puis le décalage entre les masses locales. Si ces valeurs sortent du domaine, une qualification de la solution à consigne inchangée exigera une reprise de la distribution. Le choix du contrôle aval reste soumis à arbitrage. Reproduction par `python3 cpu.py domaine python3 domaine.py` dans le même environnement.
