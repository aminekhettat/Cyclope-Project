# H238 · Druid 1.2.0 et recuit CadMustNeo sur H227

**Garder H227. Aucune copie n’est libérable.** Les trois projets sont complets et indépendants. Les profils ont été appliqués séparément sur duplications temporaires avec le même fichier projet. Ils restent externes aux projets conservés pour ne pas remplacer leurs contraintes au chargement.

| Projet | DRC initial | Druid JLCPCB | Druid PCBWay | Vias sous 0,125 / 0,150 mm de couronne | Masse In1, mm² |
|---|---:|---:|---:|---:|---:|
| [H227](../227-sda/Liaisons/Cyclope.kicad_pro) | 96 | 966 | 732 | 318 / 318 | 859,385 |
| [A · JLCPCB](A/Cyclope.kicad_pro) | 96 | 964 | 730 | 255 / 318 | 856,542 |
| [B · PCBWay](B/Cyclope.kicad_pro) | 96 | 964 | 730 | 312 / 312 | 858,792 |
| [C · CadMustNeo](C/Cyclope.kicad_pro) | 96 | 966 | 732 | 318 / 318 | 859,385 |
| [H237 A à D](../237-placements/README.md), chacune | 96 | 966 | 732 | 318 / 318 | Voir H237 |

[Rapports séparés](test-reports) et [exemple des empreintes SHA256](test-reports/A/Profils.csv). Zéro connexion restante, zéro écart de parité sur les 24 DRC et zéro violation ERC sur les trois nouvelles copies. Les 96 défauts initiaux sont conservés comme critères de refus. Certaines catégories atteignent 199 entrées même quand davantage d’objets sont concernés. Les colonnes DRC comptent les signalements retournés, sans sommer les profils. Le [recomptage](Audit.csv) mesure les 318 vias directement sur chaque carte. La couronne nominale vaut la moitié de la différence entre diamètre et perçage. Ce calcul ne prédit pas la couronne après fabrication.

## Règles à retenir et arbitrages

Les fichiers lus dans `~/.local/share/kicad/9.0/Druid-1.2.0` sont `JLCPCB/JLCPCB.kicad_dru` et `PCBWay/PCBWay.kicad_dru`. Leurs en-têtes donnent quatre couches, 1 oz externe et 0,5 oz interne. Les règles personnalisées peuvent prendre le dessus localement dans KiCad. Le DRC initial reste donc obligatoire et indépendant.

- **A.** Les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) annoncent un supplément pour un trou de 0,20 mm et un diamètre inférieur à 0,45 mm. Les vias initiaux de 0,40 mm présentent déjà 0,20 mm de différence avec le trou, au-dessus des 0,15 mm préférés. La règle Druid « Avoid 4-Wire Kelvin Test » reste un objectif économique. Le coût et le test exacts restent à confirmer. Les 63 passages élargis ne font pas disparaître le supplément potentiel. Position de trou ±0,075 mm, tolérance PTH −0,08/+0,13 mm et métallisation moyenne de 18 µm. Il manque la borne minimale garantie des fûts.
- **B.** [PCBWay](https://www.pcbway.com/capabilities.html) publie 0,15 mm de couronne pour les pastilles avec via central et ±0,08 mm pour les trous métallisés. Druid demande 0,15 mm sur les vias. Garder cette contrainte pour l’essai. Six sites acceptent 0,50 mm avec le criblage conservateur. Les 312 restants exigent reprise ou confirmation technique. Le profil de 0,5 oz interne ne prouve pas l’offre de cet empilage à 1 mm. Voir [H230](../230-fabricabilite/README.md) pour les seuils par classe et les 34 conflits si le cuivre interne passe à 35 µm.
- **A et B.** Les déports de 30 µm sur ARM_N et ESP_EN écartent deux pistes des pattes métalliques de J1. Le nombre d’écarts d’isolement passe de 33 à 31 sous chaque profil, dont cinq écarts historiques en classe Default. Aucun changement de largeur ou de trou. Les [candidats A](A-Vias.csv) et [B](B-Vias.csv) évaluent simultanément les voisins au diamètre cible, avec 0,154 mm d’écart entre réseaux, 0,501 mm au bord et 0,050 mm au cuivre de pastille du même réseau. Ce filtre prudent ne démontre pas une impossibilité d’élargir d’autres vias. Les [diamètres retenus](Anneaux.csv) ont été relus après remplissage.
- **Marquages.** 168 textes échouent sur l’épaisseur dans les deux profils et sur la hauteur pour JLCPCB. Garder les références et points de test. L’augmentation de l’encre implique un nouveau placement des marquages et une vérification face au masque. Les 84 écarts entre trous et les 49 écarts d’isolement de trou dans le profil PCBWay restent ouverts. Le rayon du contour, les défauts de courant et la masse totale de [H231](../231-decision/README.md) restent bloquants.

## C · Recuit réellement exécuté

Le [lanceur](recuit.py) copie uniquement les quatre modules de calcul installés dans un répertoire jetable et appelle `CadMustNeo.annealer.run_sa`. Chaque empreinte de code est enregistrée. Le moteur utilise le générateur Python initialisé avec 2382027 et PYTHONHASHSEED vaut 0. Paramètres enregistrés dans [Trajet-Recuit.json](Trajet-Recuit.json), avec 80 mouvements par température, 120 itérations maximales par phase initiale, un réchauffement et un départ.

Le [premier essai](Propositions.csv) sur huit éléments donne des mouvements incompatibles avec les zones réservées. Le moteur n’a reconnu aucune exclusion dans l’empreinte radio. Le [second essai](Local-Propositions.csv) restreint les mouvements aux deux points de test BTN2 et BTN3. Les essais TS et Couloir, également conservés, montrent que les pénalités ne suffisent pas à retenir les pièces dans la fenêtre. La dernière exécution enregistre les [états intermédiaires compatibles](Etapes.csv) par rappel du moteur. Le minimum final du coût ferait passer TP9 en (98,975 / 68,275), à environ 0,247 mm de l’axe TS pour un rayon de pastille de 0,5 mm. Risque de court-circuit de la sonde. Rejeter ce point.

Retenir l’état intermédiaire qui avance TP8 de 50 µm vers le haut et conserve TP9. Seule la fin de BTN2 est reroutée. Sa longueur augmente de 0,035 mm. La diminution de 0,202 % du coût final du moteur concerne la proposition rejetée. Aucun bénéfice industriel démontré pour C.

L’[audit](audit.py) vérifie que les 166 empreintes gardent leur brochage, que les quatre couches et l’épaisseur restent identiques, et que seul TP8 bouge sur C. Il retrouve le rectangle d’exclusion de U4, de (74 / 41,95) à (122 / 62,95) mm, sans intersection de piste, via ou des treize réseaux d’alimentation contrôlés. Le WROOM, les interfaces, les alimentations et les condensateurs restent fixes. Les [surfaces](Surfaces.csv) de C sont identiques à celles de H227 sur ces réseaux. La masse In1 reste d’un seul tenant, sans piste signal. La [projection des axes](Retours.csv) sur In1 n’est pas un calcul d’impédance. Elle est inchangée pour USB et les horloges surveillées. Sur A, la projection de BTN2 hors masse augmente de 0,104 mm. Les élargissements d’antipastilles restent à examiner.

## Reproduction et limites d’utilisation

Sous jetable.py à priorité basse et avec les dépendances H232, exécuter `python3 cpu.py base python3 profils.py H227`, puis `PYTHONHASHSEED=0 python3 cpu.py trajectoire python3 recuit.py local Trajet`, `bash suite.sh A B C` et `python3 cpu.py audit python3 audit.py`. Pour les quatre copies précédentes utiliser `python3 cpu.py H237-A python3 profils.py H237-A` en adaptant la lettre.

Les modules installés ont été inspectés localement. JLCPCB Tools version 2026.12.10 propose la préparation de nomenclature. Le code de KiCadToPCBWay prépare un transfert et une ouverture de navigateur. Aucun appel à ces actions. Les [guides de préparation](../237-placements/README.md) sont indépendants des profils de règles. Aucun dossier de production transmis.

### Lecture des rapports

Le [tableau des huit cartes](Profils.csv) contient les empreintes exactes des PCB, les compteurs par profil et les trois contrôles de connectivité et de cohérence. Le [classement](Classement.csv) distingue avertissements et erreurs. Le [détail des isolements](Isolements.csv) donne les deux objets en cause et leurs coordonnées. Sous PCBWay, 43 écarts concernent les trous de vias face aux pistes et six les trous métallisés de pastilles face aux pistes. Le [registre des risques](AMDEC.csv) conserve les observations ouvertes. Contrôler les rapports par `python3 cpu.py synthese python3 synthese.py`.

## Test de préparation de l’assemblage

Le [contrôle de pose](Assemblage.csv) utilise l’export local KiCad 9.0.8 en millimètres, sur les deux faces avec exclusion DNP. Les huit cartes donnent les 135 références CMS de la nomenclature, aucune en trop, sans R33 ni les 30 points de test. [Écarts des centroïdes](Pose.csv). Les faces et les rotations de l’export ne changent pas. La coordonnée Y est signée selon la convention de l’export. Aucune validation des rotations de la machine de pose ou du stock fournisseur. Les fichiers de pose temporaires ont été supprimés par le lanceur.

La [mesure du masque](Masque.csv) reproduit H230 sur les 168 textes. Le repère C19 passe de 0,150666 mm par rapport à C17.2 à 0,143661 mm par rapport à C17.1 sur H237-B et D. Ces deux copies ont 74 textes sous 0,150 mm contre 73 pour les six autres. Leur DRC initial identique ne garantit donc pas la même marge d’assemblage. Le minimum général reste 0,073232 mm. Reproduire par `python3 cpu.py assemblage python3 assemblage.py`. Aucun module fournisseur utilisé.

## Comparaison électrique à excitation identique

Les [68 empreintes de cuivre](Cuivres.csv) identifient les réseaux réutilisables de H232 après remplissage. Pour les géométries modifiées, 16 matrices ont été recalculées sur A et 8 sur B pour les deux hypothèses de fabrication. Les [160 résultats](Phases.csv) couvrent quatre phases de Capture_TX sur **200 ms**, cinq tensions par phase, quatre cartes et deux hypothèses. Le premier contrôle confondait le nombre de résultats et la durée. Il vérifie désormais les deux séparément. Température du cuivre imposée à 70 °C. Les maxima incluent le retour de masse commun et peuvent survenir à des phases différentes.

| Copie | Pertes cuivre J / P (mW) | Chute VSYS J / P (mV) | Chute WROOM J / P (mV) | Chute DOVDD J / P (mV) |
|---|---:|---:|---:|---:|
| H227 | 8,998 / 5,862 | 46,502 / 39,649 | 44,485 / 24,161 | 8,585 / 8,575 |
| A | 9,005 / 5,865 | 46,471 / 39,618 | 44,652 / 24,239 | 8,581 / 8,571 |
| B | 9,000 / 5,863 | 46,502 / 39,649 | 44,485 / 24,161 | 8,583 / 8,572 |
| C | 8,998 / 5,862 | 46,502 / 39,649 | 44,485 / 24,161 | 8,585 / 8,575 |

La [synthèse](Comparaison.csv) chiffre séparément la paire LX à 4,937 mΩ et 8,230 mW au courant efficace de calcul. Les [boucles](Boucles.csv) reprennent les hypothèses H233 avec mutuelles. A réduit la boucle de sortie de 3,722 à 3,709 nH au prix de 0,166 mV de chute supplémentaire au WROOM sur J. B gagne moins de 0,001 nH sur la radio. C reproduit exactement les valeurs électriques retenues de H227. Les écarts de pertes restent sous 7 µW. Ils ne démontrent aucun gain de température peau ou cellule. La boucle IO reste à 20,071 nH dans le modèle. Aucun changement ne justifie de réviser la marge caméra H236, calculée avec une excitation différente.

**Décision** — conserver les trois copies pour traçabilité et H227 comme référence. Les deux diagnostics Druid évités sur A et B ne compensent pas la perte de surface de masse et ne résolvent aucun des 96 écarts initiaux.

Sous jetable.py à priorité basse, exécuter `bash extraction.sh`, puis `python3 cpu.py boucles-A python3 boucles.py A` et les équivalents B et C. Terminer par `python3 cpu.py comparaison python3 comparer.py`. [Surveillance CPU](ChargeCPU.csv).
