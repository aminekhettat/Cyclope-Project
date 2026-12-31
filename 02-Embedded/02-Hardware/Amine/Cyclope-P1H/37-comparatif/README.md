# H37 · Comparatif conservé avant le choix produit

**Décision du propriétaire, 31 décembre.** L’AXP2101 devient la cible de la monocarte. Les architectures BQ24074 et BQ25628 restent des témoins. Le présent relevé fige la comparaison antérieure à l’optimisation de l’appui long et à l’étude d’une LED RGB. Les nombres de poses ne décrivent pas une carte qualifiée.

[Nomenclatures par repère](pieces.csv) · [Changements](ecarts.csv) · [Coûts et encombrement](ensemble.csv) · [Autonomie](usage.csv) · [JPEG](flux.csv) · [Essais du convertisseur](../36-autonomie/essais.md)

## 1. Périmètre des composants

|Configuration|État|Codes distincts|Pièces codées|Indication USD|Rectangles cumulés en mm²|
|---|---|---:|---:|---:|---:|
|P1E|Référence implantée|34|84|8,72 à 13,81|1 047,77|
|Ac|AXP2101, verrou T3, trois LDO caméra|51|118|11,82 à 18,83|1 194,87|
|B|BQ25628, MAX17048, verrou T3, trois LDO caméra|52|117|14,62 à 22,85|1 172,69|

Les [projections H35](../35-pack/projection.csv) conservent 101 repères et codes identiques. Les 17 poses propres à Ac comprennent U1, R5, R6 et 14 condensateurs. Les 16 poses propres à B comprennent U91, U102, L91, huit condensateurs et cinq résistances. B intègre déjà la proposition de sonde MF55 et R92 unique du lot H35. Ce résultat ne s’applique pas au réseau TS de l’AXP2101. Les 34 poses supplémentaires de Ac face à P1E restent une difficulté. Le TPS3424 seul représente 1,31 à 1,96 USD des deux projections.

Les prix sont les bornes par fiche aux dates des relevés JLCPCB H19 à H35. La différence de 2,80 à 4,01 USD compare les bornes de même rang. Elle ne constitue pas un devis de série. Les 21 points de cuivre, le pack avec sa CTN, le faisceau, la caméra sur nappe, la coque, les frais de pose et les tests sont exclus des trois lignes. La somme des rectangles KiCad sur les deux faces inclut du vide et ne prouve aucun placement global. Les codes sont rapprochés des références fabricant des catalogues archivés, sans garantie du stock actuel ni des fusibles du lot.

Le [BQ24074](../05-comparaison/README.md) reste une référence fonctionnelle et thermique. Son sous-total de 2,99 à 5,04 USD dans H05 couvre trois circuits hors verrou. Aucun total monocarte à périmètre équivalent n’est établi pour ce chargeur. Le témoin P1G à cinq cartes et 208 pièces est conservé hors cible.

## 2. Interprétation électrique et thermique

Avec la plaque du plan, 35 °C, une pointe de 858 mA et une réserve utile initiale à 80 %, [H36](../36-autonomie/README.md) donne 110 cas sur 135 au-dessus du critère de 3,20 V après deux heures pour A et R, 117 pour B. Les trois comptent 18 cas respectant aussi le critère côté peau de 37,35 °C. Aucun ne satisfait celui de 35,56 °C sur cette grille. Les résistances de chemin sont hypothétiques et l’égalité R/A provient de la même valeur retenue. La température locale de la plaque peut dépasser celle du flanc côté peau. Ne pas déduire une garantie d’autonomie de ces comptes.

Les neuf points LTspice de H35 et H36 isolent le chemin vers le TPS63802. Les résistances y sont regroupées et le PMIC n’y est pas simulé. Pour la comparaison par architecture, employer le tableau usage.csv avec ses hypothèses de résistance. Ne pas présenter ces points comme des mesures faites sur un AXP2101 ou un BQ25628.

## 3. Contrainte sur les images recadrées

Les fichiers reprennent les 27 tailles JPEG de [l’essai 106](../../Cyclope-P1G/106-jpeg/README.md). Le calcul vérifie d’abord les 324 durées radio de cet essai avec 384 octets ajoutés par trame. Il compare ensuite les tailles de la colonne sortie au nombre d’octets permis par les temps d’émission H36. Ce calcul ne prédit pas la durée réelle du recadrage sur l’ESP.

Pour A à 35 °C, charge initiale 80 %, cellule 400 mΩ, faisceau 70 mΩ, 5 images/s, acquisition 15 ms, attente équivalente à 5 mA et limite d’étude de 37,35 °C sur les trois surfaces, le temps disponible par image est de 8,45 ms avec plaque ou 13,44 ms sans plaque.

|Débit utile supposé en Mbit/s|Tailles compatibles avec plaque sur 27|Sans plaque sur 27|
|---|---:|---:|
|2|0|0|
|10|0|0|
|20|3|11|
|40|14|17|

Le jeu synthétique n’est pas une distribution d’usage. Aucune hypothèse de débit Wi-Fi ou BLE garanti. Pour un temps d’acquisition de 40 ms avec la plaque, la borne d’émission est déjà négative dans ce scénario. Vérifier capture, traitement, temps radio effectif, octets reçus et échauffement sur les mêmes séquences de scène.

## 4. Reproduction

Exécuter python3 comparer.py avec pcbnew de KiCad 9.0.8. Les [empreintes de contrôle](sources.csv) identifient les tableaux utilisés. Le calcul part de H28, remplace les blocs T3 et BQ testés par H32 et H35 puis mesure le rectangle du JST ACH. Les fichiers sources restent inchangés. Aucun nouveau schéma ni routage dans cette comparaison.

[Grille LTspice vérifiée](../36-autonomie/chemins.csv) · Les neuf configurations ont un résultat et la première a été rejouée avec les deux solveurs.
