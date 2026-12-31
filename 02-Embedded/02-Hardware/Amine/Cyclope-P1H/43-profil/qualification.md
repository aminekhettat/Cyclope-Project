# Vérifier le profil de livraison avant toute mise sous tension du produit

Ce formulaire concerne le code [C3036461](https://jlcpcb.com/partdetail/C3036461). Il reste local. Aucune commande ni prise de contact n’a été effectuée.

## Dossier attendu du fabricant et de l’assembleur

1. Obtenir la désignation complète, la révision de silicium, le marquage, les codes de lot et la matrice des options programmées. Demander comment garantir le même profil sur les réapprovisionnements. Un numéro commercial seul ne donne pas les valeurs eFuse.
2. Confirmer le mode PWRON, le comportement de BATFET sur batterie seule après première insertion et après arrêt, les fronts capables de réveiller U1, et le comportement d’une touche maintenue à travers l’arrêt forcé. Demander le sens des bits de REG22 compte tenu du désaccord signalé dans H39. Exiger les caractéristiques de la sortie PWROK, sa polarisation, son état hors tension et ses délais réels.
3. Demander les séquences de toutes les sorties au démarrage, y compris au branchement USB, ainsi que le traitement autorisé des broches FB1 à FB4, LX1 à LX4, GPIO1/FB5 et SW si les cinq convertisseurs sont inutilisés. Exiger la garantie d’inactivité avant toute écriture.
4. Clarifier la tension réelle du seuil chaud au POR, la précision de la source TS, sa tension de conformité, l’action d’un fil ouvert ou court-circuité, les marges des comparateurs, la fonction JEITA, la terminaison et la reprise autonome sans ESP. Obtenir la fiche de la cellule précise, les courants de précharge, charge et terminaison admissibles, le profil CTN avec tolérances, la plage de charge et la position physique du capteur.
5. Pour le port USB, identifier la limitation indépendante active avant détection de la source et avant énumération. Une valeur de REG16 ne démontre ni l’autorisation du port ni le courant réellement tiré.

## Dossier de banc à conserver par échantillon

Sur montage de laboratoire isolé avec émulateur de cellule et de CTN, commencer sans cellule lithium réelle. Employer une alimentation limitée et une interface de mesure à niveaux compatibles validés hors tension. Vérifier que les sondes, l’adaptateur I²C et le câble de données ne réalimentent aucun rail. Ne pas initialiser U1 via une bibliothèque avant le relevé.

Enregistrer identifiant de carte, lot, état vierge ou programmé, tension et courant des sources, température, chronologie, version des instruments, largeur de bande, traces brutes et transaction I²C horodatée. Distinguer une première mise sous tension complète d’un simple redémarrage du système. La lecture peut elle-même perturber le montage. Faire une prise sans bus, puis une prise avec bus pour comparer.

|Événement|Preuve requise|
|---|---|
|Insertion batterie seule, touche relâchée puis maintenue|SYS disponible pour la détection, aucun départ du 3,3 V ou de la caméra avant une nouvelle commande volontaire|
|Premier appui long puis arrêt normal et forcé|Durées, ordre de coupure, absence de rebond et d’auto-maintien|
|Insertion, retrait, réinsertion USB, touche coincée, IRQ basse, batterie franchissant 3,3 V|Déclenchements sur EN, 3,3 V, CHIP_PU et rails caméra, courant VBUS et batterie, relevé de 20h si accessible|
|CTN simulée froide, normale, chaude, ouverte, court-circuitée|Courant cellule en fonction de TS, deux coupures, deux reprises, fonctionnement sans hôte|
|Fin de charge puis baisse progressive de la tension de cellule|Courant de terminaison et tension de reprise à comparer au pack, CHGLED et absence de réveil simultanés|
|Défaut ou perte de source puis retour|Aucune remise en marche avant relâchement et nouvel appui, contrôle des lignes de données|

Reporter chaque instant lisible dans une copie distincte de releve.csv. Conserver un relevé incomplet comme tel. La présence d’un 0 dans REG20 ne prouve pas l’absence d’un événement passé ou d’une option de réveil active.
