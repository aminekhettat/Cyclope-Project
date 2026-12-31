# H53 · Responsabilités, dossier KiCad et accès de test

La variante [H56](../56-double-surveillance/README.md) étend le plan de test. Sa sortie PG_MR combine la détection de EN et PG. Pour cette variante, consulter [sa liste de repères](../56-double-surveillance/reperes.csv). Les chiffres de H54 ci-dessous restent une base de comparaison.

## Répartition dans le dépôt

[18 fonctions et leurs pilotes](branches.csv) · [Branches inspectées](revisions.csv) · [Plan des feuilles](feuilles.csv). Chaque fonction possède une seule branche responsable et garde les contributions transversales de [H49](../49-specification/allocation.csv). Les noms suivent le README du dépôt. Les révisions sont celles des références origin disponibles localement. BG_WORK porte le dossier de travail. Cette allocation ne modifie aucune branche d’équipe et ne signifie pas que son contenu est intégré.

Le rattachement proposé du protocole mobile et du diagnostic à AndroidVision découle de sa responsabilité de réception du flux. Navigation consomme les événements communs. L’application garde les décisions de menu, l’ESP32 traite les gestes et l’arrêt. La branche 3D contient notamment des fichiers SolidWorks historiques. Les [sources RFQ datées](../01-faisabilite/sources.txt) demeurent l’enveloppe imposée. L’existence d’un répertoire de branche ne prouve pas sa mise à jour.

## Dossier attendu avant routage

Une page de garde et onze feuilles fonctionnelles proposées, reliées par ports nommés. Une fonction matérielle par feuille. Regrouper les fonctions internes inséparables du même circuit par unités de symbole si nécessaire, avec une seule empreinte physique et une seule occurrence de chaque broche. Ne jamais dupliquer la représentation électrique d’un même régulateur.

Chaque page porte BLIND SYSTEMS, Cyclope GEN3, titre et identifiant de fonction, révision, date, auteur, état de validation et numéro de feuille sur total. Les ports et nœuds locaux portent des noms explicites, notamment avant et après protection ou commutation. Identifier les niveaux actifs bas, domaines, tensions et hypothèses de démarrage. Aucun nom automatique anonyme sur un réseau fonctionnel. Inscrire les valeurs, références, options montées et non montées, polarités, sens de nappe et renvois aux essais. Vérifier le PDF à taille réelle, la cohérence des symboles et empreintes et le cartouche de chaque page.

Passage au PCB seulement après vérification des simulations, bilan monocarte, compatibilité des composants et ERC. Quatre couches au plus, formats impériaux 0402 à 1206 inclus lorsqu’applicables. Valider dimensions, empilage JLCPCB et retour continu, USB différentiel, DVP et MCLK, surface des boucles commutées, antenne et jeux. Pour chaque famille de pistes, enregistrer courant maximal et efficace, cuivre, chute permise, échauffement, vitesse de front, impédance si applicable, largeur, longueur et vias. Justifier chaque transition évitable et conserver les vias nécessaires à la masse, au courant ou au transfert thermique. Contrôler parité, DRC, cuivre, masque de soudure, sérigraphie, perçages et Gerber après routage.

## Accès physique et options

[Plan d’instrumentation](instrumentation.csv) · [Relevé de la P1E](pointes.csv) · [Précontrôle d’accès](acces.csv). Les 21 points de P1E concordent avec leurs réseaux. Avec une pointe de diamètre 0,5 mm, un corps de 1,3 mm et une erreur latérale supposée de 0,15 mm, la marge sur le disque de contact est de 0,10 mm. La plus faible marge latérale du corps est de 0,245 mm, aux points TP7, TP12 et TP14. Ce calcul compare des rectangles d’empreintes et de pastilles sur la face de test. Vérifier encore le gabarit complet, les hauteurs, le contour, le faisceau et la simultanéité des contacts en CAO. Les neuf nouveaux accès ne sont pas placés.

Dans le témoin H51, les deux options 0 Ω R32 et R33 sont présentes dans la projection [H51](../51-interruption/pieces.csv). R32 permet de déconnecter MCLK ou d’essayer un amortissement série. Depuis H54, R33 sélectionne la liaison de service et RESETB est direct. Vérifier le repli en l’absence du pont avant d’alimenter. Ne pas court-circuiter les chemins de protection et ne pas créer de branche morte sur les signaux rapides. Chaque configuration aura sa table de montage et ses essais dédiés.

## Sérigraphie blanche

[Capacités JLCPCB, rubrique Silkscreen](https://jlcpcb.com/capabilities/pcb-capabilities/). Hauteur de caractère minimale de 1 mm, trait minimal de 0,15 mm et distance pastille à sérigraphie de 0,15 mm. Vérifier aussi les ouvertures de masque réelles. Repères des composants et des points de test obligatoires et lisibles après assemblage. Répartir BLIND SYSTEMS, Cyclope GEN3 et la révision réelle sur les deux faces suivant la place. Conserver uniquement les formes blanches du logo officiel si l’espace le permet, sans fond bleu. Ne pas utiliser une image inventée. L’inscription REV P1H est un gabarit de mesure.

Le [témoin P1E](reperes.csv) possède 35 repères F.Fab et 70 B.Fab, aucun imprimé par les champs de référence. Les seuls textes libres sur sérigraphie sont + et 1. Les 171 vias recensés constituent une référence historique. Ces chiffres ne décrivent pas une implantation H51.

**Règle propriétaire applicable à toutes les variantes.** Imprimer la référence complète de chaque composant et de chaque point de test, y compris les emplacements de configuration non montés. Garder la même référence dans le schéma, la carte, le plan d’assemblage, la nomenclature et la procédure de test. Aucune longueur maximale arbitraire. Les valeurs et noms des signaux restent dans le dossier. Les identifiants TP1 à TP30 sont distincts même lorsque plusieurs pointes partagent une masse. Les symboles de polarité, les repères de nappe et les mentions produit restent requis.

La [projection H54](../54-configurations/README.md) actualise le sélecteur. R33 est une option UART non montée dans la version produit et R34 relie B2 à GPIO44. L’ancien trajet RESETB de R33 appartient au témoin H51. En particulier, TP1 correspond désormais à TP1_RX côté banc. Voir les [106 emplacements de composants](identifiants.csv), les [30 points et leurs signaux](plan-sondes.csv) et les [textes à imprimer](textes-courts.csv). Les 136 identifiants sont uniques, dont 105 composants montés, R33 non montée et 30 points. La surface des cadres de texte atteint 790,95 mm² avec les mentions produit, soit 49,6 % des 1 596 mm² bruts double face de 42 × 19 mm. L’étude antérieure avec noms de signaux ou alias est caduque. Les cadres contiennent du vide et ne prouvent pas la faisabilité du placement.

À chaque révision, contrôler l’égalité des ensembles de repères du schéma, du PCB, de la nomenclature comprenant les options et du plan de test. Ajouter tout nouveau repère à cette vérification. Vérifier la lisibilité des deux Gerber de sérigraphie à l’échelle réelle, sans texte rogné par une ouverture de masque ni caché par une pièce. L’absence d’un seul repère reste un écart. La suppression du logo est la seule concession graphique autorisée si la place manque.

## Reproduction

Exécuter python3 branches.py, python3 caracterisation.py puis python3 acces.py et python3 serigraphie.py avec pcbnew de KiCad 9 dans ce répertoire. Les anciens scénarios de textes sont conservés pour comparaison historique. Seul textes-courts.csv définit les inscriptions prévues. Les fichiers de la carte témoin sont lus sans sauvegarde. Le [point LTspice intermédiaire](avance.csv) est extrait avec le script avance.py de H50. Les cas 4 et 5 sous 3,3 V imposés pendant 500 µs atteignent environ 3,365 V sur la charge de 1 kΩ. Ce résultat exclut toute conclusion sur une coupure durable, l’autonomie ou la charge radio.
