# H05 · Comparaison propriétaire du 31 décembre

Le plan local etude-cyclope.md, empreinte SHA-256 `6138703c6cc10f1259e6313188e051b3045882d2f029bd8dfc2ed65baf74a814`, pilote cette étude. Travaux locaux uniquement. Préserver les témoins. Aucun achat, fabrication, publication ou envoi. Un PCB de départ 42 × 19 mm, deux ou quatre couches, formats impériaux 0402 à 1206 inclus lorsqu’ils s’appliquent, enveloppe inchangée. Aucun nouveau routage avant revue de faisabilité et nomenclature complète.

## Premier filtre électrique

|Cas|Charge et mesure|Commande|Conversion|Sous-total des CI indiqués en USD|
|---|---|---|---|---:|
|R témoin|BQ24074 et MAX17048|Verrou historique à compter séparément|TPS63802|2,99–5,04 hors verrou|
|A|AXP2101 avec jauge et LDO|TPS3424|TPS63802|2,58–4,10|
|B|BQ25628RYKR et MAX17048|TPS3424|TPS63802|5,36–8,05|

Ces [sous-totaux](coeurs.csv) isolent les achats de circuits principaux. Ils ne permettent aucun classement en coût assemblé. La jauge de B reste utile pour le SOC indépendamment du convertisseur analogique du chargeur. A doit prouver son profil de cellule et ses valeurs usine. B exige une inductance de charge et des alimentations caméra séparées. Maintenir les protections, verrouillages et interfaces communs. Compter aussi les options non montées à part et chaque placement, y compris les sondes intégrées sur la carte.

Les [fiches JLCPCB locales](catalogue.csv) et [relevés H02](../02-axp/catalogue.csv) concordent sur les six références. Les fichiers de recherche du propriétaire indiquent 67 AXP, 441 TPS3424 et 5 620 BQ25628RYKR via jlcsearch. Le relevé direct AXP H02 indiquait seulement 9 unités. Stock assemblable à reconfirmer sur un même lot. Le BQ25628E n’est pas assimilé au BQ25628.

## B · Charge sans logiciel

La [fiche TI du BQ25628](https://www.ti.com/lit/ds/symlink/bq25628.pdf), §5, §8.3.3 et §8.6, distingue ce modèle du BQ25629 à détection D+/D−. Valeurs POR à vérifier sur carte vierge, notamment après expiration du watchdog et retrait de la source.

|Grandeur|Réglage initial|
|---|---:|
|Courant batterie, précharge, terminaison|320, 30, 20 mA|
|Tension de charge, reprise typique|4,20 V, 100 mV sous la consigne|
|VSYS minimal programmé, VINDPM|3,52 V, 4,6 V|
|IINDPM, EN_EXTILIM|3,2 A, actif|

[45 cas LTspice](limiteH05.csv) appliquent le minimum de la limite registre et de KILIM/RILIM, plus 0,5 mA hypothétique en amont. Pour 24,9 kΩ à 1 %, le courant total peut atteindre 112,06 mA. Quatre combinaisons sur neuf demandent une valeur sous la plage de 100 mA. Pour 6,19 kΩ, on obtient 360,39 à 449,25 mA. Pour 2 kΩ, 1,114 à 1,389 A. KILIM de 2 250 à 2 750 AΩ est spécifié à 1,6 A. L’extrapolation vers les petits courants est une sensibilité, sans garantie. Filtre série 1,2 kΩ et 330 nF en parallèle sur RILIM exigé pour un réglage sous 400 mA ou au-dessus de 2 A avec 2,2 µH. Réserver le filtre pour la piste basse. Le banc statique ne simule ni ce filtre ni la boucle.

Bloquer l’admission tant que la source n’est pas identifiée. Aucun courant de 500 mA présumé avant énumération. La suspension, le repli, les appels de courant, l’OVP, la protection contre les courts-circuits et la décharge inverse restent à démontrer. Pour R et A, conserver [H03](../03-courant/README.md) et [les limites usine AXP](../02-axp/README.md). Exiger la terminaison puis la reprise avec ESP et caméra éteints, y compris sur plusieurs rebranchements.

## A et B · Verrou commun

Le [TPS3424A11C13ADRLR](https://www.ti.com/lit/ds/symlink/tps3424.pdf), figure 4-3, possède une entrée active basse, RESET push-pull actif haut mémorisé, deux durées programmables, interruptions de 50 et 100 ms et KILL de 500 ms. À 330 pF et 4,7 nF, les durées nominales sont 139 ms et 1,983 s. Le tableau 6.6 imprime −20 % aux deux extrêmes de tLP ajustable. Demander confirmation de la borne haute avant qualification. Ne pas laisser les deux capacités absentes, les deux temporisations tomberaient à 50 ms.

La fenêtre d’ignorance de KILL après l’événement court vaut 495 à 605 ms avec les tolérances de ±10 %. Le [banc P1F](../../Cyclope-P1F/Simulations/TPS3424/Index.csv) avait déjà identifié le risque à 520 ms. Un maintien par firmware seul exclurait la programmation prolongée d’un ESP vierge. Étudier un rappel sur le domaine du contrôleur et des commandes d’arrêt à drain ouvert, avec défaut prioritaire mémorisé. Le signal RESET du TPS3424 est une demande de marche. Il ne remplace ni le reset ESP ni la preuve que SYS est stable. À 3 V et 5 mA, ses niveaux de 2,1 V minimum et 0,3 V maximum donnent 0,9 et 0,1 V de marge par rapport aux seuils EN de 1,2 et 0,4 V du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf). Vérifier toute la plage et les rampes. Alimenter le convertisseur sur SYS, indépendamment de tout LDO programmable.

[120 cas LTspice](maintienH05.csv) examinent uniquement les niveaux de KILL. Les instants sont accélérés. Le modèle ne simule pas la mémoire du composant. Cinq tensions SYS, trois rappels et deux demandes par configuration. Une diode hypothétique sur GPIO éteint réinjecte jusqu’à 425 µA. Le drain de commande seul maintient correctement KILL au démarrage mais échoue aux 15 demandes de défaut indépendant. Avec un second drain activé par une source de défaut idéale, les 15 demandes normales et 15 défauts abaissent correctement KILL. Le rappel coupé échoue aux 30 démarrages du modèle. La fuite de 25 nA est orientée vers la masse, le cas opposé reste à tester.

Un appui bloqué à la mise sous tension peut ressembler à un front. Un défaut durant la fenêtre masquée peut être ignoré. Exiger une preuve de relâchement avant armement et une inhibition EN indépendante avec mémoire jusqu’au nouvel appui, y compris en perte lente de SYS. Un appui long commence par un événement court. Vérifier la priorité sur toute demande de redémarrage, plantage, pack absent et insertion USB. Aucun accord pour câbler directement RESET vers EN.

## Contrôles et reproductibilité

[KiCad 9.0.8 sur copies](controles.txt). P1E, fichier P1A, présente [dix erreurs ERC](P1A-erc.rpt) U1 à traiter individuellement. DRC et parité sans erreur. Les témoins Principal et Protege du lot 90 passent ERC, DRC et parité. Aucun contrôle supprimé ici. Les deux cartes historiques ne constituent pas une réalisation monocarte. A et B sont encore au stade simulation. ERC, DRC, parité, qualifications JLCPCB et intégration 3D de ces variantes restent à exécuter après revue.

Exécuter `bash temoins.sh > controles.txt`, les deux .cir en mode batch LTspice 26.2.1, puis `python3 -B controle.py > bilan.txt`. Le script catalogue.py lit les trois pages enregistrées dans le dossier du plan passé en argument. Les [mesures de simulation](bilan.txt) ne constituent pas des essais physiques. Suite prioritaire au même périmètre, comparer les 180 cas sans et avec aluminium, la charge hors port et les allocations de sécurité.
