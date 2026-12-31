# F1, F5 et F8 · Reprendre la charge après inhibition

**Décision pour le prototype instrumenté** — Remplacer R120 de 2,2 kΩ par 1,33 kΩ sur la [carte Reserve](KiCad/Reserve/Principal.kicad_pro). Conserver le double rappel de CE du [lot 63](../63-inhibition/README.md). La réduction de R120 accélère la coupure, mais une sonde TS privée de courant lorsque CE est haut empêcherait toujours la recharge. La première mesure à réaliser est celle du courant TS.

[Comparaison à 1,5 kΩ](KiCad/Seuil/Principal.kicad_pro) · [Nomenclature retenue](nomenclature.csv) · [Achats des trois cartes](ensemble.csv) · [Boîtier inchangé](../63-inhibition/Cyclope-Double.blend)

## Pourquoi la mesure est décisive

À la mise sous tension, les résistances R101 et R125 tirent CE vers le haut et interdisent la charge. La CTN doit produire une tension comprise entre HOT et COLD pour que le LM393LV libère BLOCK. La grille de Q101 monte ensuite par R117 et Q101 ramène CE à la masse.

Le [BQ24074, tableau 8.5 et §9.3.6](https://www.ti.com/lit/ds/symlink/bq24074.pdf) spécifie 72 à 78 µA sous conditions de détection de tension. Le descriptif précise le fonctionnement pendant la charge. Il manque un chronogramme de démarrage avec CE maintenu haut. Si la polarisation attendait CE bas, les deux conditions s’attendraient mutuellement. Un courant ajouté arbitrairement sur TS déplacerait aussi les seuils de sécurité de la CTN.

Le [premier banc](demarrage64.cir) fait dépendre la tension TS du courant injecté et de la résistance de sonde. Il compare trois valeurs de R120, douze scénarios, deux tensions finales, deux ensembles de dispersions et deux seuils de grille. Les 288 lignes incluent des répétitions avant le changement de tension. Ces combinaisons ne couvrent pas toutes les dispersions indépendantes.

|Essai|Observation à 1,33 kΩ sur huit séquences par scénario|
|---|---|
|0 · 25 °C et courant dès détection|Huit autorisations à 290 ms|
|1 · Courant uniquement avec CE bas|Aucune autorisation à 940 ms. Contre-exemple théorique|
|2 · Polarisation à 120 ms|Sept autorisations à 290 ms, huit à 410 ms|
|3 et 4 · Départ à 50 ou −5 °C|CE haut avant retour à 25 °C, huit reprises par température à 940 ms|
|5 et 11 · Échauffement à 300 ms, avec puis sans R101|Retour à CE haut en moins de 4,56 ms cumulées sous 1,4 V, huit reprises par cas après refroidissement|
|6 et 7 · CTN en court-circuit ou débranchée|Aucune autorisation dans le modèle. La saturation TS à 3,3 V est une hypothèse|
|8 · Fuite de 10 kΩ de VBUS vers GATE|Huit inhibitions à 410 ms contre six avec 2,2 kΩ|
|9 · Fuite de 1 kΩ|Huit échecs de coupure, y compris avec 1,33 kΩ|
|10 · VBUS à 4,31 V puis retour à 4,4 ou 5,25 V|Huit reprises à 940 ms. Départ hors plage recommandée, VBAT imposée à 4,2 V|

Ces [séquences](sequences.csv) reproduisent la commande CE. Le courant de la cellule, la boucle de limitation, le filtrage interne, les annonces utilisateur et la montée réelle de SYS restent à mesurer. Les huit autorisations du scénario 9 ne prouvent pas que la protection interne du chargeur laisserait passer le courant.

## Choisir R120

En décharge de C105, diminuer R120 réduit le temps pendant lequel Q101 peut rester passant. En contrepartie le courant absorbé par le comparateur augmente. Le [LM393LV, §5.9](https://www.ti.com/lit/ds/symlink/lm393lv.pdf) spécifie un niveau bas maximal de 300 mV au point de mesure de 4 mA sur la plage de température. Les 4 mA constituent ici un repère de dimensionnement. Ils ne représentent pas une limite absolue.

Le [second banc](mouillage64.cir) impose trois niveaux bas, six résistances de fuite, deux rails, deux tolérances de R120 et trois valeurs nominales. VCOMP est majorée par son diviseur à vide. Le critère de 0,99 V vient du seuil bas exploratoire de 1 V avec 10 mV d’hystérésis. Il ne garantit pas le blocage de tous les 2N7002.

|R120|Grille maximale à 51 ms sous fuite de 10 kΩ|Pic maximal sur toutes les fuites|Choix|
|---|---:|---:|---|
|2,2 kΩ|1,310 V|2,390 mA|Témoin|
|1,5 kΩ|1,040 V|3,504 mA|Référence déjà utilisée sur R23. Seuil dépassé|
|1,33 kΩ|0,968 V|3,952 mA|Meilleure des trois au seuil retenu. Marge étroite|

La référence [Yageo C276261](https://jlcpcb.com/partdetail/C276261) ajoute une référence d’achat au lieu de réutiliser [C25867](https://jlcpcb.com/partdetail/C25867). Les deux étaient indiquées disponibles lors du [relevé](catalogue.csv). Le coût de pose et les frais de chargement restent à chiffrer. Les [216 résultats](fuites.csv) montrent déjà 1,074 V à 8,2 kΩ. Maintenir les exigences d’étanchéité et de coupure thermique indépendante du pack. TH1, TH2, IN11, IN12 et IN21 restent ouverts.

## Mesurer IN12 sur émulateur

1. Travailler sans cellule, sur alimentation limitée avec émulateur de batterie capable d’absorber le courant. Remplacer la CTN par une résistance de précision proche de 10 kΩ entre J3.2 et J3.3. Consigner sa valeur mesurée. Garder le produit éteint. Surveiller en parallèle TP45 et TP5 pour contrôler l’absence de réveil.
2. Enregistrer VBUS sur TP11, BAT au plus près de J3.1, CE sur R125.2 et TS sur J3.2 par rapport à la masse locale. Utiliser une sonde à haute impédance. Dater l’acquisition et conserver l’original, la révision, le numéro de carte et les incertitudes.
3. Isoler un palier stable de 10 ms au minimum avec CE haut après établissement de VBUS, avant l’autorisation. Exporter selon le [gabarit](gabarit.csv) avec point décimal et pas maximal de 100 µs. Éviter les fronts capacitifs. Si le palier est trop court, caractériser la montée à l’oscilloscope et classer l’essai comme indéterminé.
4. Lancer par exemple `python3 polarisation.py capture.csv 10000 10 10000000 100000 0.001`. Remplacer les cinq arguments par R, son incertitude, la résistance de la sonde, son incertitude en ohms et la borne commune d’erreur de tension en volts. Le [lecteur](polarisation.py) estime le courant apparent par TS × (1/R + 1/Rsonde). Un courant parasite du circuit peut fausser cette estimation. Toute plage chevauchant une limite doit être reprise. Le lecteur ne ferme aucun risque.
5. Refaire la mesure batterie basse, à mi-charge puis proche de la pleine charge, avant et après défaut thermique simulé. Mesurer aussi courant batterie, températures et notification à la reprise. Si le courant de sonde manque avec entrée valide, suspendre la validation de cette architecture et obtenir une caractérisation du fabricant.

## Reproduire les contrôles

Lancer bash verifier.sh sous KiCad 9 avec pcbnew, puis relancer les deux fichiers .cir dans LTspice et exécuter python3 bilan.py. Le script compare le cuivre des deux variantes au fichier d’origine octet par octet après substitution de la seule valeur de R120. Les deux ERC et DRC sont vierges, sans liaison ouverte ni écart de parité. La vérification contrôle désormais ensemble les alimentations de R403, U401 et U302, dont deux étaient masquées par une clé Python dupliquée. Les 16 interfaces de caméra restent inchangées.

Lancer python3 tester.py pour les [12 tests logiciels](tests.txt) sur données synthétiques. Aucun essai physique n’est archivé ici.
