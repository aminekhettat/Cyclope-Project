# H80 · Reprise de charge et défauts USB

**Écarter la référence série.** Elle permettrait de retrouver la charge à 5,00 V au seul regard des seuils statiques. Une ouverture de cette référence désarme la détection de surtension et la marge de tension admissible au branchement est insuffisante. Aucune modification du schéma produit. Les deux variantes sans référence de [H79](../79-vbus/README.md) restent à comparer au banc.

[Exigences](exigences.md) · [Connexion réelle de la prise](usb.csv) · [AMDEC](AMDEC.csv) · [Essais à réaliser](essais.csv)

## 1. Trois événements distincts

Le [TPS259474L](https://www.ti.com/lit/ds/symlink/tps25947.pdf), sections 6.1, 6.5, 7.3.3 et 7.3.9, attend la descente de OVLO sous le seuil de retour après surtension. Un défaut verrouillé demande une coupure de la source ou une descente de EN/UVLO sous le seuil d’arrêt profond. La seule indication USB_PRESENT ne suffit à établir aucun de ces deux franchissements.

- **Source qui revient à 5 V sans retrait.** Le pont H79 de 10,2 kΩ et 2,94 kΩ peut relâcher la condition OV entre 4,7820 et 5,0161 V. À 5,00 V il manque une garantie sur une partie des unités. Ne pas forcer une réinitialisation de U2 avec l’ESP32.
- **Retrait physique.** Vérifier l’état logique bas en moins de 3 ms selon le [guide ESP-USB](https://docs.espressif.com/projects/esp-usb/en/latest/esp32s3/usb_device.html), puis contrôler séparément la décharge de EN/UVLO. Le seuil minimal de 0,45 V sur cette broche correspond à environ 1,560 V côté prise dans le coin étudié.
- **Rebranchement après défaut.** Confirmer au banc la disparition du défaut, le retour de la tension protégée, puis la charge effective si le courant est autorisé. L’ESP32 conserve les inhibitions de démarrage de H49. Le verrou interne de protection de U2 est indépendant de l’ancien verrou de marche supprimé.

## 2. Décharge sans pièce ajoutée

[24 transitoires LTspice](retrait.csv) après isolement instantané à 5,5 V. Valeurs de C36 effectives de 264 ou 470 nF, courant de retour imposé de 0 à 200 µA. La charge aval ne participe plus après isolement. Aucun crédit pour la consommation propre de U2. Le retour constant est une sensibilité, sans prétention de reproduire la fuite réelle à basse tension.

|Réseau|Plafond de temps à 100 µA|À 200 µA|Retour maximal pour 10 ms|
|---|---:|---:|---:|
|0 · Détection H68 et OVLO P1E|24,88 ms|Sans borne|25,74 µA|
|1 · Détection H68 et OVLO H79|7,07 ms|Sans borne|152,41 µA|
|2 · Détection H79 et OVLO H79|4,19 ms|6,01 ms|263,73 µA|

[Calcul majorant](limites.csv) pour 470 nF, dispersion de ±0,35 % et 125 nA de fuite auxiliaire. Majorer séparément la résistance équivalente et le seuil à atteindre. Après isolement, la tension évolue vers R × I avec une constante R × C. Si cette asymptote dépasse 1,560 V, le modèle ne garantit aucun délai fini. Ajouter le temps réel de séparation, la qualification du niveau bas et les délais internes. Les 10 ms sont un repère de comparaison, aucune durée d’attente n’est imposée à l’utilisateur.

Pour le réseau 1 à 200 µA et 470 nF, SENSE vaut 0,309 V à 3 ms, alors que UV reste à 0,470 V à 50 ms. Le réseau 2 améliore cette décharge au prix d’environ 315 µA supplémentaires dans les ponts à 5,5 V. Conserver le réseau 1 pour le premier essai si la fuite mesurée permet le réarmement. Le réseau 2 reste conditionné à la suspension USB et aux dispersions plus sévères de H79.

## 3. Pourquoi la référence série est écartée

Pour préserver l’indépendance des ponts, le modèle intercale une [LM4040A20IDBZR](https://www.ti.com/lit/ds/symlink/lm4040.pdf) entre USB5 et R17, cathode vers la prise. La tension de déclenchement devient VZ + seuil × (1 + R17/R18) + fuite × R17. La référence réduit l’amplitude d’hystérésis ramenée à la prise. La fiche, §6.5, donne 2,048 V à 100 µA, ±15 mV sur température, variation supplémentaire de 1 mV jusqu’à 1 mA et polarisation minimale à prévoir de 80 µA.

|R17 / R18|Coupure en V|Réarmement en V|Courant de référence aux seuils|OV à 20 V dans le modèle|
|---|---|---|---|---|
|17,8 kΩ / 10 kΩ|5,304 à 5,481|5,008 à 5,182|107 à 123 µA|6,493 V|
|13,7 kΩ / 7,68 kΩ|5,309 à 5,485|5,013 à 5,186|140 à 160 µA|6,484 V|

[48 calculs de seuil](seuils.csv), dont des témoins sans référence, et [synthèse](bilan.csv). Les chiffres ci-dessus utilisent ±0,35 % et ±100 nA. L’hypothèse de fuite à OV très au-dessus du seuil extrapole le domaine garanti par TI. Même dans ce modèle optimiste la limite absolue de 6,5 V est trop proche. Le retour à 5,25 V reste sans garantie.

[64 essais dynamiques](chocs.csv) avec 2 ou 20 pF sur OV, réponse hypothétique de référence de 1 ns à 10 µs et démarrage à 0 ou 5 V. Le cas de montée en 100 ns vers 20 V dépasse les 100 V/µs admissibles sur IN de U2 et est isolé dans la colonne hors_pente. Sur les 32 cas à pente admissible de 10 µs, quatre démarrages à froid dépassent 6,5 V, jusqu’à 6,776 V. Le calcul analytique par morceaux retrouve le classement de chaque cas, écart maximal 4,82 mV. La source est imposée à la broche pour étudier une limite de composant, sans modéliser D5 ni prétendre que la carte résiste à cette sollicitation.

Les [modèles TI](https://www.ti.com/product/LM4040A) SLOM230 et SLVM093 trouvés concernent la version C20 et sont chiffrés pour TINA ou PSpice. Les bancs utilisent donc une enveloppe comportementale. Les [défauts idéalisés](pannes.csv) montrent que la référence ouverte ramène OV à zéro. Le gain de reprise ne justifie ni ce risque ni une pose de plus. Le [relevé JLCPCB](catalogue.csv) indique 1,2632 à 2,1905 USD pour cette seule référence, hors assemblage.

## 4. Protection en amont de U2

La lecture KiCad confirme les connexions J1, D5, C36, R4, R17, TP10 et U2.5 sur USB5. L’entrée VBUS de U1 se trouve après U2. Le [contrôle du témoin P1E](kicad.csv) retrouve dix erreurs ERC sur U1, zéro erreur DRC, zéro liaison ouverte parmi les nets déclarés et parité correcte. Les variantes refusées ne sont pas implantées.

- [TPD1E10B06](https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf) sur D5. Tension de service 5,5 V. Les valeurs d’écrêtage sur onde 8/20 µs et les essais ESD du composant ne garantissent pas la tenue d’une source de 9 ou 20 V maintenue. U2 ne peut isoler D5 de la prise.
- [TVS1800](https://www.ti.com/lit/ds/symlink/tvs1800.pdf). Tension de service 18 V, insuffisante pour revendiquer 20 V permanents.
- [TVS2200](https://www.ti.com/lit/ds/symlink/tvs2200.pdf). Tension de service 22 V. À 40 A sur onde 8/20 µs, la limite d’écrêtage annoncée de 28,4 V dépasse les 28 V absolus de U2 et la tension nominale de 25 V de C36. Cette onde comparative ne constitue pas un niveau d’essai produit retenu. Revoir aussi les ponts avant de proposer cette substitution.

Aucune de ces comparaisons n’autorise un essai destructif. Définir avec le propriétaire le profil de surtension durable acceptable pour le périphérique USB 5 V avant qualification. Maintenir les essais IEC 61000-4-2 sur produit fini séparés des essais d’injection continue.

## 5. Reproduction

Dans ce dossier, lancer `python3 -B retrait.py` pour contrôler les trois journaux et régénérer les tableaux. Pour refaire les mesures, utiliser LTspice 26.2.1 en mode batch sur retourH80.cir, chocH80.cir et retraitH80.cir. Relire le témoin par `/usr/bin/python3 -B broches.py`, puis `python3 -B kcontrole.py`. Le catalogue est daté. Pour l’actualiser, appeler catalogue.py sur une copie avec un dossier cache vide.
