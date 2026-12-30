# Cyclope GEN 3, complément du 30 décembre 2026

## Décisions pour la première maquette

Conserver la paire AWG 24 de 30 cm et contrôler la boucle à quatre fils, objectif 110 mΩ avec les contacts. Mesurer aussi la masse séparément. Prévoir des emplacements pour deux 22 µF sur VSYS, deux 10 µF à l’arrivée et trois 22 µF sur le 3,3 V. Les cibles en fonctionnement sont respectivement 22, 10 et 33 µF effectifs. Les vérifier sous tension et à froid. Essayer aussi une seule 22 µF nominale en sortie selon la recommandation TI, puis contrôler la réponse au front, le démarrage et le régime à faible charge. Les besoins du convertisseur et des charges locales s’additionnent dans ce bilan.

Le modèle moyen asservit la sortie à la consigne avec une correction proportionnelle et une copie filtrée du courant demandé. Il impose son rendement et conserve la régulation tant que VIN le permet. Il explique pourquoi la sortie varie peu quand la résistance du câble change. Il ne prédit pas la stabilité de la boucle TI. Les mesures de tension en entrée, de courant et de dissipation sont déterminantes.

## Pointes de 50 millisecondes

Reserve.csv contient seize cas démarrés en régime établi, avec un courant initial de 193 mA, un front de 20 µs et 50 ms de sollicitation. La cellule usée présente 180 mΩ plus 40 mΩ de polarisation sur 10 ms. BATFET à 120 mΩ, interrupteur passant à 75 mΩ, boucle de 200,52 mΩ, rendement de 85 % et consigne haute de 3,40 V. Charge à puissance constante. Cette extrapolation ignore la limitation et le décrochage. Les points sous 2,5 V sur SYS, au-delà de la limitation ou sous 1,5 V à l’entrée quantifient une demande impossible. Les valeurs après franchissement ne prédisent pas le matériel.

À 3,2 V à vide et 910 mA demandés, SYS passe de 2,686 à 2,6045 V. Le courant de ligne demandé atteint 1,707 A. Le seuil possible du TPS2553 est compris entre 1,61 et 1,80 A. Limiter la consommation est prioritaire. À 453 mA, SYS reste à 2,965 V et la liaison demande 651 mA. À 3 V et 600 mA, il ne reste que 39 mV sur 2,6 V. Valider sur émulateur le passage à un mode réduit avant d’atteindre ces conditions. La tension à vide et celle mesurée en charge diffèrent.

Garde.csv compare douze cas avec deux seuils. Le registre 24h de l’AXP2101 code de 2,6 à 3,3 V par 100 mV. Vérifier la valeur EFUSE au démarrage. Le filtre de 100 µs et la mémoire analogique qui réduit le courant demandé sont des hypothèses. Une alarme proche de 1 matérialise la demande de coupure. À 3,2 V et 910 mA, elle apparaît pour 2,8 V mais reste absente pour 2,6 V. Le courant résiduel du modèle après déclenchement ne représente pas la veille réelle.

## Sonde de batterie

Sonde.cir interpole le tableau 6-3 de la fiche AXP2101 pour une TH11-3H103F de 10 kΩ à 25 °C. Quatorze températures et trois réglages de la source donnent 42 cas. À 50 µA, les tensions calculées à 0, 25 et 45 °C valent 1,3245, 0,500 et 0,2462 V. À 40 ou 60 µA, le point à 25 °C devient 0,400 ou 0,600 V. Le modèle ignore la saturation de la source, la quantification et les défauts de sonde. Confirmer la courbe de la cellule choisie et les registres 50h, 54h à 57h. Ne pas programmer des limites de charge sur ce seul exemple.

## Courant parasite et retour de masse

Veille.csv étudie les deux lignes tirées au repos avec la caméra hors tension. La diode de corps du BSS138 offre un chemin du 1,8 V vers le 3,3 V éteint. Avec 10 kΩ équivalents sur ce dernier, le point continu atteint 1,095 V pour 110 µA prélevés. Avec 100 kΩ, il atteint 1,381 V. Forcer la source basse et les grilles à zéro supprime cet apport dans le banc. Une alimentation simplement flottante peut se comporter autrement. Prévoir une isolation garantie hors tension ou une commande des tirages avec validation des deux alimentations. Tester aussi les lignes IRQ et les protections internes des broches.

Retour.csv utilise le modèle onsemi à 25 °C, une seule ligne et trois courants imposés de 1,288, 1,31 et 1,65 A. La masse locale monte de 72, 93 ou 167 mV. À 200 pF le front montant dure environ 0,55 µs, à 400 pF environ 0,93 µs. Le niveau bas vu par l’ESP atteint −104 mV dans le cas dégradé. Vérifier les transitoires et les limites des entrées. Le modèle ignore les diodes de broche et l’inductance de la ligne de données. LTspice avertit sur la largeur interne du transistor. Le niveau bas côté AXP reste sous la limite de 0,8 V du tableau électrique.

## Sources et limites

Le journal sources/complements/journal.csv consigne les nouveaux accès. Archive TI identique à la copie initiale, courant IADIY de 98 mA retrouvé. Les accès directs Torex et Nexperia ont renvoyé HTTP 403. La page Murata accessible ne fournit pas directement le modèle recherché. Les équivalents de la v04 restent nécessaires. Le texte extrait automatiquement de la fiche AXP a des erreurs de polices. Utiliser le PDF original pour les figures. Aucun modèle complet de la jauge, de la logique numérique, des protections thermiques ou du logiciel caméra n’a été validé.

## Banc intégré et incertitude sur le bus

Liaison.cir couple le modèle moyen du convertisseur, le TPS2553 TI, le TLV75515P TI, le XC6206 équivalent, les charges séparées et une ligne de commande. Les deux fils de puissance portent chacun la moitié des résistances et inductances. Utiliser V(out,g), V(vin,g) et V(b,g) pour les tensions locales. Le tirage 1,8 V et la grille sont activés après la montée du 3,3 V. Les cas 1 et 3 reprennent le nominal et le cas dégradé à consigne haute de Marges. Le courant de stress dure 200 µs. Les quatre courbes relues confirment les extrema calculés.

À 3,2 V, le minimum nominal sur le 3,3 V atteint 3,238 V et SYS reste au-dessus de 2,981 V. En dégradé, la sortie monte à 3,536 V et SYS descend à 2,680 V. À 3 V en dégradé, SYS passe à 2,455 V. Le modèle ne coupe pas. Écarter la sortie calculée après ce franchissement.

Le banc Couplage avec transistor onsemi et tirage permanent a été interrompu pour stagnation du solveur. Le banc Commande remplace le transistor par un interrupteur et une diode. Les pointes proches de 2 V sur la masse coïncident avec la commutation idéale et une relaxation de tolérance. Ces deux essais restent hors du décompte. Liaison emploie une conductance progressive, une diode, des capacités parasites et des commandes sur 100 ns. Les excursions simulées restent très sensibles au modèle. Le niveau bas côté AXP atteint 0,758 V à 3,2 V en dégradé, soit seulement 42 mV sous 0,8 V. Retour donne environ 0,225 V avec un autre modèle et un courant imposé. Mesurer sur les deux cartes avant de valider le BSS138 à 1,8 V. Ne pas utiliser les pics simulés pour qualifier les protections.

Le bilan de puissance de Reserve confirme une résistance totale de 276,52 mΩ entre SYS et VIN sur les quinze plateaux hors écrêtage. Elle inclut 75 mΩ d’interrupteur, 200,52 mΩ de boucle et 1 mΩ de résistance série par défaut de LTspice sur Lwire. Compter aussi 1 mΩ par inductance sans Rser explicite dans les autres bancs. Les pertes de câble des anciens tableaux concernent la résistance spécifiée seule.

## Nomenclature et approvisionnement

Le fichier BOM.csv liste 40 lignes dont 33 avec code JLCPCB. Les 24 références distinctes ont été relues le 30 décembre. Disponibilite.csv donne le relevé. Pour l’AXP2101 C3036461, 64 pièces affichées et canPresaleNumber à zéro. Vérifier la possibilité d’assemblage et la programmation usine avant de figer la carte. Les compteurs ne garantissent aucune réservation. Ajouter au poste BAT1 une sonde qualifiée et au poste AUX2 une isolation du bus hors tension. La connectique, le pack, le module et les auxiliaires restent ouverts. La BOM ne doit pas servir telle quelle à une commande.
