# H103 · La force des sorties peut-elle suffire pour les onze lignes ?

**Décision avant routage.** Donner la priorité au banc avec trois TXU0104 et porte XCLK séparée de [H95](../95-video/README.md), à PCLK 10 MHz. Conserver la liaison directe comme témoin économique. À 2,70 V locaux et VOH de 95 %, elle perd déjà 33,75 mV en continu avant perturbation. Les 80 configurations directes à ce point échouent indépendamment de la pente. Aucune modification du produit. Le routage reste suspendu.

[Cas détaillés](cas.csv) · [Critères par tension](tensions.csv) · [Bilan temporel](bilan.csv) · [AMDEC](AMDEC.csv) · [Rejeu LTspice](chargeH103.log)

## 1. Décision de réception

À V33 maximal de 3,465 V, le seuil haut du WROOM vaut 2,59875 V dans le modèle de [H85](../85-ov3660/README.md). À 2,70 V, il faut au moins 96,25 % de DOVDD pour le franchir à masses alignées, ou 98,11 % pour réserver 50 mV. La fiche du capteur ne garantit pas cette excursion au point de travail retenu. La garantie à 1,8 V ne se transpose pas directement.

| Interface et tension IO | VOH à 90 % | VOH à 95 % | VOH à 100 % |
|---|---:|---:|---:|
|Direct, 2,70 V|0|0|76|
|Direct, 2,80 V|0|66|80|
|Direct, 2,884 V|0|76|78|
|Direct, 3,00 V|74|76|76|
|Hystérésis, 2,70 V|80|80|80|
|Hystérésis, 2,80 V|79|80|80|
|Hystérésis, 2,884 V|79|80|80|
|Hystérésis, 3,00 V|78|80|80|

Chaque cellule compte sur 80 essais les cas où le niveau statique, les deux fenêtres de capture, le nombre de fronts montants PCLK et le solde de temps sont acceptables dans le modèle. Le délai interne de capture et la gigue réelle du WROOM restent à déduire. Le test supplémentaire « continu » écarte aussi les rebonds des données aux seuils extrêmes et les sorties de plage des commandes maintenues pendant toute la trace. Les nombres de combinaisons ne sont pas des taux de réussite en production. La limite de 3 V est une sensibilité et ne modifie pas la consigne de 2,8 V.

| Réception | Critère capture | Critère continu |
|---|---:|---:|
|Directe, 10 pF|602 / 960|372 / 960|
|Avec hystérésis, 5,5 pF|956 / 960|904 / 960|

**Quatre écarts temporels.** À 24 MHz, 35 Ω, retour commun de 5 nH et VOH de 90 %, le solde tombe à −0,005 ns à 3 V avec rampe de 1 ns. Avec 2 ns, il vaut −0,100 ns à 2,8 V, −0,180 ns à 2,884 V et −0,280 ns à 3 V. Ces valeurs sont proches de zéro. À 10 MHz, la pire réserve calculée sur les quatre rampes est de 28,89 ns avec hystérésis. Avec une rampe de 4 ns les 120 cas par cadence passent les deux critères. À 24 MHz, il reste seulement 1,88 ns au pire. Une rampe de générateur ne permet pas de choisir le code 0x302C sans essais sur module.

## 2. Conditions et limites

- Même transition simultanée 00 vers FF puis FF vers 00 et mêmes onze longueurs témoins que [H102](../102-retour-commun/README.md). Deux résistances de pilote, cinq inductances résiduelles de retour, quatre rampes de 0,6 à 4 ns et deux cadences. Les niveaux bas et haut valent respectivement (1 − f) et f fois DOVDD. La tension de masse continue est supposée nulle. Ajouter les écarts H64 pour la réception physique.
- Pour le direct, balayer 21 seuils entre 0,7735 et 2,59875 V. Pour la variante inspirée du [TXU0104, caractéristiques électriques et commutation](https://www.ti.com/lit/ds/symlink/txu0104.pdf), vérifier cinq couples de seuils de Schmitt. Les limites de 0,56 et 1,92 V combinent des valeurs publiées à 2,3 et 3 V. Ce couple extrême sert au calcul de fenêtre. La charge de 5,5 pF est une hypothèse globale incluant le récepteur et les connexions. Les deux chemins ont des charges différentes.
- Vérifier le niveau des huit bits, de HREF et de VSYNC entre les passages extrêmes de PCLK avec garde de 35 ps. Pour les données, retirer 50 ps avant et après lecture et plafonner la tenue à la prochaine commande théorique. Le solde de la variante adaptée retire en plus 11,5 ns de dispersion et 3,7252 ns pour la sortie, selon H95. Les délais utilisés ne sont pas spécifiés pour toute la plage VCCA étudiée. La seconde partie de la liaison vers le WROOM est couverte par un budget, sans modèle RUT qualifié.
- Le contrôle logique ignore les limites absolues. Même avec 4 ns, le cas à 3 V, pleine excursion, 35 Ω et 5 nH descend vers −0,302 V à l’entrée du traducteur. Les rampes plus courtes donnent jusqu’à −1,28 et +4,51 V sans écrêtage. Mesurer les protections, le courant injecté et la charge effective. La forme d’onde réelle dépend des non-linéarités et des couplages de nappe.
- Le [budget H95](../95-video/budget.csv) ajoute 10 poses, un code, 37,02 mm² de rectangles et 0,93 à 1,88 USD pour la solution à trois TXU0104, porte active conservée. Le [relevé JLCPCB H95](../95-video/catalogue.csv) identifie C5187176. Comparer les coûts à la preuve VOH du fournisseur, puis revalider l’implantation, la consommation et les retours hors tension avant sélection définitive.

## 3. Contrôles indépendants et reproduction

Le banc LTspice 26.2.1 rejoue dix réseaux à 2,70 V, excursion de 10 à 90 %, PCLK 24 MHz et rampe de 4 ns, avec 5,5 pF par voie. Les [120 formes](ecarts.csv) incluant la masse commune diffèrent du calcul spectral de moins de 1,33 mV. Les 80 cas directs à 2,80 V et 95 % reproduisent les marges de capture H102 à 0,026 mV près. Le balayage de 1 920 cas utilise les matrices de lignes sans pertes et une grille de 5 ps. Les sources sont comportementales.

Avec Python 3 et NumPy, lancer generer.py puis chargeH103.cir sous LTspice au format RAW binaire standard. Lancer recouper.py DOSSIER_RAW, balayage.py, puis synthese.py. Le dernier script contrôle les données archivées avec la seule bibliothèque standard.
