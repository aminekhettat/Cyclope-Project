# F2, F4, F5 et F6 · Quel courant peut-on dissiper en deux heures ?

**Décision de conception.** Garder le monobloc comme banc. Écarter l’ajout d’une lame conductrice pour l’instant. Elle reporte une partie de la chaleur sur la cellule et ne résout pas la situation chaude. Aucun seuil de port humain n’est validé.

## Méthode et contrôles

Les deux cartes thermiques LTspice reprennent les dimensions du lot 04. Un volt représente un degré Celsius, un ampère un watt. Toute la puissance électrique du pack (3,7 V × courant) devient chaleur. La cellule en dissipe 0,22 × I². Les pertes de pistes sont déjà incluses. Le pont est une résistance thermique en parallèle du chemin longitudinal de 55 K/W. Pour un trajet de 50 mm sur 20 mm et une conductivité supposée de 190 W/(m·K), L/(k × section) donne 44 et 22 K/W à 0,3 et 0,6 mm. Les interfaces sont négligées. À 1 K/W on explore une limite optimiste, à 10⁶ le témoin.

- Lancer diffusion.cir et profil.cir en batch dans LTspice puis bash verifier.sh dans ce dossier. Le premier part de l’équilibre, le second démarre à température ambiante. Sur 288 paires l’écart maximal à deux heures vaut 0,008 °C en arrondissant par excès. Le résultat du lot 04 correspondait à l’équilibre.
- [Limites](limites.csv) donne le dernier point de grille qui reste sous chaque seuil exploratoire pour les deux faces et les quatre couples convection/obstruction. Zéro signifie qu’aucun point testé ne passe. À 35 °C et 250 mA, passer de 10⁶ à 22 K/W réduit le pire avant de 56,60 à 53,79 °C et augmente le pire pack de 48,57 à 49,99 °C. Même à 1 K/W, l’avant atteint 51,13 °C. Si l’équipe adopte 42 °C comme filtre exploratoire, 80 mA passent sur le témoin et 100 mA échouent. Ces valeurs ne fixent aucune limite de sécurité.
- KiCad vérifie l’unique carte commune du lot 07, inchangée pour ces hypothèses. DRC et parité sans défaut signalé, dix erreurs ERC maintenues. Les 74,31 mΩ du trajet BAT + VSYS à 20 °C servent à calculer R × moyenne(I²) hors retour. KiCad ne valide ni le refroidissement, ni la compatibilité RF d’une lame.

## Essai à confier au binôme radio et thermique

[Radio](radio.csv) retient uniquement les cadences atteignables en série avec 40 ms de capture et traitement à 200 mA, transfert à 320 mA, attente à 60 mA. Courants pack hypothétiques, taille JPEG après recadrage 640 × 640, ko décimaux. Tester les deux radios à débit **utile** mesuré. À 5 images/s et 10 ko, 1 Mbit/s donne 192 mA contre 108,8 mA à 5 Mbit/s. Une radio plus lente peut coûter davantage en énergie par image. Même sans transfert, 40 ms à 5 Hz imposent ici 88 mA. Pour atteindre 80 mA à 5 Mbit/s et 10 ko il faudrait réduire l’attente à 20 mA ou moins. L’autonomie théorique suppose 80 % de capacité disponible, sans modéliser la tension de coupure.

Mesurer sur mannequin instrumenté à 25 et 35 °C, sans charge USB, dans les deux orientations. Relever courant synchronisé aux images, débit utile, taille et âge au 95e centile, température de contact, port, calculateur et CTN pendant deux heures. Arrêter selon les limites approuvées avant essai. Recaler les résistances thermiques sur les mesures et rejouer le pire cas avec le pack retenu. Si incompatible, comparer la séparation des boîtiers et la réduction des temps actifs à service égal. Une plus grosse batterie seule ne réduit pas la puissance à dissiper. Risques M1, M2, M6 et T2 ouverts.
