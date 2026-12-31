# H47 · Couper après la perte d’un premier 3,3 V valide

**Décision F7.** Retenir le [montage NAND avec résistance de grille](serie/Verrou.pdf) pour essais sur banc. Il économise deux poses face à H34 et détecte plus tôt la perte de PG dans les cas simulés. Son coût, la disponibilité des portes et la couverture des défauts restent insuffisants pour le figer. Le témoin Ac et les originaux sont conservés.

[Budget à périmètre égal](budget.csv) · [AMDEC](AMDEC.csv) · [Résultats](bilan.txt) · [Banc de capture H45](../45-pwrok/banc.md)

## 1. Principe électrique

Après un appui long accepté, PILOTE lance le TPS63802. Pendant une partie du démarrage, le [TPS3424](https://www.ti.com/lit/ds/symlink/tps3424.pdf) ignore KILL. Le but est de couper pendant cette fenêtre si le 3,3 V a déjà été valide et disparaît. Il faut distinguer le zéro initial normal de PG d’une panne ultérieure.

Le [TPS63802, tableau 9-1](https://www.ti.com/lit/ds/symlink/tps63802.pdf) libère sa sortie à drain ouvert après le franchissement du seuil de validité. R11 de 39 kΩ rappelle PG_KILL vers PILOTE. Les quatre portes du [SN74HCS00-Q1](https://www.ti.com/lit/ds/symlink/sn74hcs00-q1.pdf) U471 partagent SYS et un découplage local de 100 nF.

|Sortie|Équation|Rôle|
|---|---|---|
|NPG|NON PG_KILL|Un seul seuil montant pour toute la logique de surveillance|
|VU|NON (NPG ET QN)|Mémoriser le premier PG haut|
|QN|NON (VU ET PILOTE)|Effacer la mémoire quand la commande disparaît et PG redevient bas|
|FAUTE_N|NON (NPG ET VU)|Demander l’arrêt à U81 à travers R471 de 1 kΩ|

STOP_N est aussi tiré à zéro par Q281 pour l’arrêt logiciel. Le [MAX811T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) efface ARM et MEM. Le relais par KILL reste en place. Conserver l’appui long sur la même touche pour marche, arrêt normal et forçage, avec nouvel appui exigé après défaut. Ne pas utiliser l’insertion USB comme signal de marche. L’AXP2101, la charge autonome et le bloc caméra sont hors des modèles H47.

## 2. Essais LTspice 26.2.1

1 026 exécutions comportementales. Les modèles logiques et MOS ont été construits pour cette étude. Les temps, seuils et capacités sont des hypothèses de sensibilité. Les essais ne remplacent pas une caractérisation du lot. Raisonner sur les situations couvertes, sans déduire une probabilité de panne de la grille.

* [NOR, 216 cas](nor.csv). Le [SN74HCS02](https://www.ti.com/lit/ds/symlink/sn74hcs02.pdf) reçoit PG sur deux entrées distinctes. Si la mémoire bascule à 45 % de SYS et le détecteur à 60 %, les 12 démarrages sains échouent par faux défaut. Les seuils simplifiés explorent le décalage. Écarter cette architecture.
* [NAND, 288 cas](nand.csv). SYS de 3,16 à 4,8 V, capacité 15 ou 220 pF, fuite imposée ±1,225 µA, bascule initiale à 69 % et retour à 26 % de SYS. Après 100 µs, 500 µs ou 3 ms de libération de PG, une chute de 100 µs provoque 36 coupures sur 36 avec 39 kΩ, 36 avec 100 kΩ et 33 avec 320 kΩ. Le [témoin H34](../34-memoire/README.md) manquait au moins cinq cas sur sa grille, avec des modèles de déclenchement différents. Le maximum de PG moins SYS vaut respectivement −38, +38 et +296 mV pour les trois rappels H47. La marge de 38 mV dépend du niveau haut supposé SYS moins 100 mV. Une source plus proche de SYS impose de revérifier ce point. À 4,8 V et 38,61 kΩ, la charge du rappel pendant PG bas est majorée à 125 µA hors fuites. Cette charge s’annule idéalement avec PILOTE bas.
* [Cycle de vie, 66 cas](vie.csv). Six essais par scène. Menu court sans extinction en scène 0. Arrêt forcé en 1, arrêt commandé en 2. Le défaut en 3 interrompt le premier démarrage puis un autre appui volontaire est injecté. Aucun départ pour touche tenue, USB seul, appui trop court ou touche tenue avec USB, scènes 4, 5, 6 et 9. Arrêt en scène 7 pendant le second appui. En 8, coupure après environ 100 ms de marche, sans retour lors des reconnexions USB. En 10 PG ne monte jamais, deux appuis produisent au total 0,990 à 1,210 s de commande avant expiration des fenêtres KILL. Cette exposition reste bloquante. Les variations USB agissent sur SYS déjà valide ou sur le stimulus logique. Les impulsions parasites de PWROK, le démarrage sous 2 V, les retours par lignes de données et la dynamique réelle du convertisseur restent à tester.
* [Défauts, 96 cas](panne.csv). Référence saine en 0. R11 ouverte en 1 donne un nœud flottant et des excursions non physiques dans le modèle sans écrêtage. Ne pas exploiter les tensions de ce cas. Le drain PG déconnecté en 2 masque la perte. PG bloqué bas en 3 empêche l’armement. R471 ouverte en 4 et sortie constamment haute en 5 laissent passer la panne. La sortie basse en 6 interdit le départ. Témoin sans perte en 7. Le banc court se termine à 4,5 ms et ne crédite aucune action de KILL.
* [Commande de Q281, 144 cas](stop.csv). Mode 0 sans nouvelle commande, 1 avec sortie haute, 2 avec ordre de défaut de 100 µs. Impulsion logicielle de 100 µs suffisante dans le modèle nominal. Une impulsion de 2 µs reste insuffisante. Le couplage grille-drain et une fuite de grille peuvent fausser l’arrêt. Réserver GPIO45 à cette commande après échantillonnage des broches de configuration. Ne jamais le relier directement au domaine SYS.
* [Front initial, 96 cas](front.csv), [pas de 0,5 ns, 96 cas](precision.csv) et [contre-essai à 0,1 ns, 24 cas](controle.csv). Le premier pas maximal de 1 µs donne des excursions non reproduites au pas fin. Les deux contrôles rapides isolent la commutation à SYS établi avec commande de 5 µs. Ils comparent le front et le courant, sans qualifier la durée MR. À 0,5 ns le pic de courant de drain passe de 561 mA avec liaison presque directe à 37,73 mA avec R472 de 1 kΩ, contre 19,95 mA avec 2,2 kΩ. Les minima à la grille sont respectivement 2,493, 2,225 et 1,957 V. Le choix intermédiaire préserve davantage de commande de grille. À 0,1 ns le pic avec 1 kΩ vaut 37,73 mA et l’écart maximal entre cas appariés est 0,12 mA. Le courant établi fourni par la porte lors de l’arrêt atteint 4,85 mA. Contrôler sa capacité de source, les pointes réelles, la décharge du 3,3 V et la dispersion de Q281 au banc.

La qualification MR est approchée par une intégration de 10 µs sous 0,25 SYS et un maintien simulé dans le banc de vie. Le délai de propagation réel, les impulsions limites, les ouvertures de piste et les relâchements pendant les défauts nécessitent une mesure. Les essais sur la durée de PG ne couvrent pas les creux de V33 plus courts que le temps de détection du convertisseur.

## 3. Intégration et fabrication

|Étude|Broches contrôlées|Liaisons ouvertes|Poses / codes Ac|
|---|---:|---:|---:|
|[NOR](nor/Verrou.pdf)|94|62|120 / 51|
|[NAND, STOP externe au bloc](nand/Verrou.pdf)|95|64|121 / 50|
|[Q281 direct](direct/Verrou.pdf)|100|68|121 / 50|
|[Q281 avec R472](serie/Verrou.pdf)|102|69|122 / 50|

Les quatre projections temporaires sur 42 × 19 mm ont quatre couches. ERC, parité et DRC géométriques à 0,15 et 0,20 mm sans écart. Code 5 attendu pour liaisons ouvertes. Aucun routage produit. Les rectangles cumulés de la version série atteignent 1 214,10 mm², contre 1 229,48 mm² en H34. Ce cumul ne démontre ni l’implantation double face, ni l’intégration mécanique, ni la fabricabilité. Enveloppe imposée inchangée. Le comparatif inclut Q281 et R28 une seule fois et exclut l’option RGB. P1E reste à 84 poses et 34 codes.

Le [C4469587](https://jlcpcb.com/partdetail/C4469587) déjà choisi pour U83 ne disposait que de 15 unités à la consultation, soit sept ensembles au maximum avant pertes avec U471. Le [C4471167](catalogue.csv) disposait de 209 unités mais réalise une autre fonction. Comparer les boîtiers DYY avant tout approvisionnement externe. Aucun achat.

## 4. Reproduction

Lancer python3 generation.py pour régénérer les sept variantes à partir du cas NOR et des témoins H28 et H34. Exécuter les huit fichiers *H47.cir en batch LTspice puis python3 controle.py pour contrôler les journaux et régénérer les CSV. Les colonnes de bilan.txt suivent les impressions de controle.py. Lancer python3 kicad.py puis python3 bilan.py sous KiCad 9 avec pcbnew. Les quatre sous-répertoires contiennent les schémas, nomenclatures, rapports et scripts de projection.
