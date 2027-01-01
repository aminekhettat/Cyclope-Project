# H174 · Courant de l’horloge et des traducteurs pendant la capture

**Conserver la carte H164 et ses résistances.** La marge IO est trop proche de zéro pour qualifier une boucle de 40 mΩ sur le calcul seul. Le seuil de 2,705 V est une garde interne de 5 mV au-dessus de la limite projet de 2,70 V. Une excursion sous cette garde ne démontre pas à elle seule une panne du capteur.

## Pourquoi séparer les charges ?

Dans [H164](../164-diodes/domaine.py), les rappels sont déduits d’un courant auxiliaire total imposé. Ce modèle est adapté à la recherche d’un budget total. À total fixe, chaque charge ajoutée sur le bus réduit d’autant la part attribuée aux circuits. Ici, leurs consommations restent indépendantes des rappels. Le profil Capture conserve ses charges fictives de 12,8 mA IO, 80 mA cœur et 35 mA analogique. Batterie à vide de 3,70 V, cellule de 140 mΩ, sans USB, cuivre à 70 °C. Conditions de tension basse de H164.

- Les [connexions](../154-chgled/connexions.csv) et la [BOM](../154-chgled/BOM.csv) montrent R95 de 1 kΩ à la masse sur DRV avant R32. À 50 % et 2,8 V, avec 990 Ω, elle consomme en moyenne 1,414 mA. Son retour est extrait à R95.2, distinct du retour de U161. Ne pas supprimer ce rappel sur un calcul d’énergie. Vérifier la décharge de l’horloge en perte de source.
- Pour U161, le [74LVC1G08 de Nexperia](https://assets.nexperia.com/documents/data-sheet/74LVC1G08.pdf#page=6) publie 16 pF typiques de capacité de dissipation à 3,3 V. Extrapolation à 2,8 V avec 8, 15 ou 30 pF externes. À 20 MHz et 15 pF, (16 + 15) pF × 2,8 V × 20 MHz donne 1,736 mA en plus de R95.
- Les trois [TXU0104 TI](https://www.ti.com/lit/ds/symlink/txu0104.pdf#page=17) fonctionnent de A vers B. Approximation par voie active de 2 pF sur A et de 13 pF sur B, plus 10 pF externes sur B. Valeurs typiques à 10 MHz, extrapolées en tension et fréquence. PCLK compte un cycle par période, les huit données, HREF et VSYNC prennent 0,25 ou 0,5 cycle par période. La quatrième entrée de U97 est à la masse. Le courant des sorties B est imputé à V33. Le courant de charge des entrées vidéo côté capteur reste inclus par hypothèse dans le forfait IO.
- En vidéo, RESETB et GPIO12 sont hauts, PWDN est bas. R39 débite, puis R24 et R25 s’ajoutent lors du niveau bas simultané. On distingue les deux drains locaux du cas où le capteur absorbe le courant de R25. Hypothèse 2,716 V sur 1 485 Ω par rappel. Les courants statiques propres des portes, les fuites, les excursions de sortie réelles et les défauts de configuration restent à mesurer.

## Domaine statique

Le [calcul](modele174.py) prolonge H164 avec les deux [extractions](extraire.py) GND à 71 244 et 102 488 nœuds. Quatre essais à charges identiques retrouvent les valeurs de H164 sur la matrice commune. La différence de tension IO entre les deux maillages de masse reste inférieure à 1,2 µV. Cette convergence ne couvre pas l’incertitude des composants.

La [grille de 144 points](Grille.csv) utilise les couples XCLK/PCLK 20/10, 24/10, 24/12 et 24/24 MHz. Seul 20/10 est le témoin initial de [H92](../92-horloges/README.md). Trois charges MCLK, deux activités et deux niveaux radio par couple. Le plafond de résistance est la somme symétrique des deux branches J2 et nappe à 25 °C, extrapolée à chaud avec le coefficient du cuivre. Les extrema proviennent de cas différents.

| Bus | Auxiliaires IO | Plafond de boucle | Garde tenue à 40 mΩ | À 80 mΩ |
|---|---:|---:|---:|---:|
| Repos | 4,78 à 7,14 mA | 47,43 à 63,57 mΩ | 48/48 | 0/48 |
| Deux drains locaux | 8,44 à 10,80 mA | 27,36 à 43,51 mΩ | 11/48 | 0/48 |
| Acquittement distant | 8,44 à 10,80 mA | 26,75 à 42,63 mΩ | 7/48 | 0/48 |

Le courant calculé sur B va de 2,66 à 10,93 mA. Ces estimations ne sont pas des maxima. Les fréquences réelles, les courants vidéo, le rapport cyclique et le niveau bas des drains restent à confirmer.

## Vérification LTspice

Le [banc](spice.py) utilise les matrices inversées de DOVDD et GND avec les courants du convertisseur et du pack imposés aux plateaux de H174. Il ne valide pas la réponse de l’AXP ou du convertisseur. Cas 20/10 MHz, activité de 0,5, charge de 15 pF, radio à 355 mA, boucle de 40 mΩ à 25 °C. Les ordres bas simultanés durent environ 1,25 puis 5 µs, suivis d’un plateau prolongé. Ils reproduisent la charge des lignes, sans transaction SCCB complète ni garantie sur la cadence admissible. Le courant de R95 et la charge des portes sont initialement moyennés.

[Fixe](Fixe.txt) reproduit les sources de courant statiques au repos et sur le plateau à moins de 0,01 µV. [Bus](Bus.txt) remplace les courants de rappel par les résistances, deux drains de 15 Ω et 47 pF par ligne. [Fin](Fin.txt) réduit le pas maximal de 2 à 0,5 ns. La tension minimale passe de 2,705112 V pendant la première fenêtre à 2,704987 V pendant la seconde. La réduction du pas modifie ces minima de moins de 0,02 µV. [Reduit](Reduit.txt) divise par deux les capacités de découplage IO. Même la première fenêtre descend à 2,704996 V. Ni la marge de 112 µV ni les déficits de quelques microvolts ne sont exploitables comme garanties.

## Effet des fronts de l’horloge

[Front](Front.txt) et [FrontFin](FrontFin.txt) remplacent les deux courants moyens de l’horloge par des impulsions. R95 est sollicitée pendant la moitié de chaque période. La charge dynamique de 86,8 pC est répartie sur un trapèze de 3 ns équivalentes. C’est une hypothèse de forme et de phase. Les moyennes vérifiées sur les 100 dernières périodes retrouvent 1,736 et 1,414 mA. La tension moyenne sur le plateau est encore de 2,704989 V. Le minimum descend à 2,704843 V, soit 157 µV sous la garde. Le passage de 0,25 à 0,125 ns modifie les minima des deux fenêtres de moins de 0,7 µV. Le relevé instantané à 34,9 µs dépasse la garde de 93 µV. Cet exemple montre comment une lecture synchronisée peut masquer le creux. Les impulsions des TXU, l’inductance de nappe, la réponse des régulateurs et les autres phases restent à caractériser.

**Décision.** Mesurer au module dans les trois états du bus, avec et sans trame. Tester les échanges SCCB hors acquisition quand le logiciel le permet. Une commande d’urgence ne doit pas dépendre de l’obtention d’un créneau libre. Ne relever aucune consigne de tension sur cette seule base. [AMDEC](AMDEC.csv) ouverte.

## Reproduction

[Marges LTspice](Resultats.csv), [surveillance CPU](ChargeCPU.csv), [affinité](Affinite.csv). Depuis ce dossier sous jetable.py à priorité basse, lancer `bash suite.sh`. Utiliser une copie sans les deux CSV GND et les six journaux txt pour refaire les extractions et simulations. Les bancs reprennent le modèle résistif H164 et les capacités typiques documentées. Aucune modification du schéma, du routage ou des composants.
