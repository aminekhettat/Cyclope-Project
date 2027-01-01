# H233 · Inductance des retours et découplage sur H227

**La qualité du découplage reste à établir en priorité sur U3, puis entre J2 et le module caméra.** La [carte](../227-sda/Liaisons/Cyclope.kicad_pro) reste intacte. Aucune des tensions suivantes ne constitue une mesure ou un maximum garanti. L’objectif est de dimensionner les contrôles avant de décider d’un changement.

## Fronts de courant et partage

Le [tableau des 19 boucles](Boucles.csv) sépare longueurs d’aller, retours, changements de couche, inductance estimée et L·ΔI/Δt. Le calcul des [banques de condensateurs](Banques.csv) inclut les mutuelles des chemins partagés, 0,5 nH d’ESL et 20 mΩ d’ESR par condensateur, valeurs d’essai. Pour les lignes ci-dessous, la capacité effective est la moitié de la valeur nominale. Le courant imposé monte linéairement, sans contribution de l’alimentation amont pendant la rampe. Les budgets de 5 et 50 mV servent au tri des risques.

| Boucle | Courant et durée supposés | L équivalente | Excursion du modèle | Front dix fois plus lent |
|---|---|---:|---:|---:|
| U3, entrée C7 C5 C6 | 650 mA en 5 ns | 5,33 nH | 718 mV | 134 mV |
| U3, sortie C8 à C11 | 410 mA en 5 ns | 3,72 nH | 311 mV | 49 mV |
| WROOM, retour U4.1 | 260 mA en 100 ns | 7,95 nH | 55,5 mV | 33,2 mV |
| DOVDD, J2.14 et J2.10 | 60 mA en 10 ns | 20,07 nH | 122 mV | 21,3 mV |
| AVDD, J2.21 et J2.23 | 40 mA en 10 ns | 5,00 nH | 22,3 mV | 8,8 mV |
| DVDD, J2.15 et J2.10 | 100 mA en 10 ns | 12,83 nH | 133 mV | 42,2 mV |
| U161, alimentation de l’horloge | 42,93 mA en 0,5 ns | 4,09 nH | 352 mV | 38,1 mV |

Le calcul sans couplage mutuel donne 2,83 nH au lieu de 5,33 nH à l’entrée U3. Le [couplage C5/C7](Mutuelles.csv) atteint 0,74 dans la géométrie retenue. Une capacité ajoutée sur le même trajet pourrait donc apporter moins de gain qu’attendu. Sur la radio, la branche C22 seule donne 36,4 mV purement inductifs pour ce front. À 50 nF, la charge de la rampe seule demanderait encore 260 mV à cette capacité isolée. Les [termes séparés](Fronts.csv) sont à comparer au partage réel. Ne pas additionner les maxima des essais isolés aux chutes DC ou aux résultats LTspice.

## Cas particulier de la bobine

LX1 et LX2 sont reliés dans le calcul par des segments idéalisés aux bornes de L1 et U3. L’estimation de boucle vaut 2,94 nH hors inductance fonctionnelle. Le test de 470 mA en 5 ns inscrit dans la table est une sollicitation artificielle de commutation. Il ne décrit pas la pente dans le bobinage. La [fiche Murata DFE201610P-R47M=P2](https://www.murata.com/~/media/webrenewal/products/inductor/chip/tokoproducts/wirewoundmetalalloychiptype/m_dfe201610p.ashx) donne 470 nH ±20 %. Pour 4,4 V supposés aux bornes, [L1 à 376 nH](Bobine.csv) donne 11,70 A/µs et environ 34,4 mV sur 2,94 nH. Confirmer l’inductance sous polarisation et en température. Les courants commutés localement dans les transistors et les capacités parasites ont des pentes distinctes.

## Portée de la méthode

1. [Recherche de chemins](chemins.py) sur les quatre couches de cuivre, pistes, pastilles et plans, avec transitions par les perçages. Les hauteurs entre couches de 0,13 / 0,74 / 0,13 mm reprennent H156. Chaque [chemin](Chemins.csv) relie les centres des pads en restant dans l’union du cuivre et des trous métallisés correspondants, avec échantillonnage de 0,20 mm et points supplémentaires sur les axes. Une transition compte un intervalle entre couches, plusieurs intervalles pouvant traverser le même via. Une première grille à 0,50 mm ne reliait pas C12 à U4.2. Le maillage affiné relie les 38 trajets. La distance minimale sur ce graphe ne prouve pas le trajet de retour à haute fréquence.
2. [Calcul de boucle](inductance.py) par intégrale de Neumann discrétisée sur deux chemins fermés entre eux par des segments droits. Noyau régularisé par 1/√(distance² + rayon²), rayon de référence 75 µm. Les longueurs en mm introduisent le facteur 0,1 pour obtenir des nH. Sensibilités à 50 et 125 µm, puis à 185,5 µm de séparation externe en conservant 1 mm total. Contrôle du cercle de rayon 5 mm contre la formule de boucle mince de [Rosa et Grover](https://nvlpubs.nist.gov/nistpubs/bulletin/08/nbsbulletinv8n1p1_A2b.pdf), 26,888 contre 26,887 nH. Passer de 50 à 25 µm de pas modifie les valeurs de moins de 0,1 %. Cette précision numérique ne couvre pas l’erreur de géométrie.
3. [Réponse couplée](partage.py) par matrice symétrique définie positive, intégration par exponentielle matricielle et contrôle de la somme des courants sur 201 instants. Les [conseils TI sur les parasites](https://www.ti.com/lit/an/snva689a/snva689a.pdf) et le [routage du TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf#page=28) motivent le contrôle des boucles locales. Aucune simulation pleine onde. Les plans répartis, les masses parallèles U4.40 et U4.41, les inductances internes du module, les condensateurs sur la nappe et le modèle fréquence-température des composants ne sont pas représentés intégralement.

**Essais nécessaires après autorisation.** Mesurer simultanément courant et tensions différentielles locales sur U3, U4, J2 et la caméra, avec sonde à faible boucle et bande passante précisée. Vérifier les fronts, la sonnerie, les marges pendant émission et la stabilité du convertisseur. Ne modifier le routage qu’après identification de la boucle limitante. Les [marges de conduction](../232-courant/README.md) et les limites de masse restent applicables.

Sous jetable.py à priorité basse, lancer successivement `python3 cpu.py chemins python3 chemins.py`, `python3 cpu.py inductance python3 inductance.py`, `python3 cpu.py partage python3 partage.py` puis `python3 cpu.py controle python3 controle.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
