# 97 · Couper et mémoriser une surintensité sur le départ du verrou

**Résultat négatif sur le démarrage.** Le seuil fixe distingue la fuite de 100 Ω du courant permanent du bouton dans les cas alimentés. La recharge des condensateurs déclenche aussi la coupure. Garder ce coupon comme témoin. Aucune intégration au produit ou connexion à une cellule.

## Du besoin à la carte

Ouvrir le [schéma](Depart.pdf), le [projet KiCad](KiCad/Depart.kicad_pro), le [rendu du circuit nu](Cuivre.png) et la [nomenclature](nomenclature.csv). Le coupon autonome de 26 × 22 mm à deux couches sert à évaluer une fonction avant d’occuper de la place dans le boîtier. Il ne fait pas partie de la maquette portée. Sur le produit une protection devra être en amont du fil à protéger.

- J1 reçoit SYS d’un émulateur limité en énergie. J2 est la masse. Le [TPS22919](https://www.ti.com/lit/ds/symlink/tps22919.pdf) U2 commute cette alimentation vers MES, accessible en J6. Sa décharge QOD est reliée à la sortie. R1 de 1 Ω est en série vers J3, le départ SYS_V.
- L’[INA300](https://www.ti.com/lit/ds/symlink/ina300.pdf) U1 mesure la chute sur R1 par deux pistes dédiées. Le courant de référence de 20 µA traverse R2 de 1,24 kΩ. Le seuil nominal vaut donc 24,8 mV, soit 24,8 mA. DELAY et LATCH sont au niveau haut. Le délai nominal est de 100 µs. LATCH maintient la coupure tant que SYS alimente le comparateur.
- R3, R4 et C3 ralentissent la montée de la commande. R5 et R6 abaissent le niveau bas maximal de l’alerte, car U1 peut annoncer 0,4 V alors que U2 requiert au plus 0,35 V. J4 surveille ALERTE et J5 surveille ON. Ces repères appartiennent uniquement au coupon.
- Sur défaut établi, retirer la fuite ou rebrancher l’USB sans interrompre SYS ne doit pas rendre le départ actif. La perte complète de SYS efface cet état. Le maintien de la batterie peut donc rendre le produit indisponible après un faux déclenchement. La procédure de récupération reste à concevoir.

Les [rapports ERC](erc.rpt), [DRC et parité](drc.rpt) ne signalent aucune anomalie. Le [contrôle](controle.txt) retrouve les connexions attendues et les pistes de mesure sur la face avant. Les [dix références JLCPCB](catalogue.csv) étaient en stock pour onze positions, estimées entre 0,925 et 1,387 USD hors montage, carte et câblage. Les 16 vias ont un diamètre de 0,6 mm et un trou de 0,3 mm. La règle de largeur et d’isolement est de 0,15 mm. Revoir les [capacités du fabricant](https://jlcpcb.com/capabilities/pcb-capabilities/) lors du changement de carte.

## Essais LTspice

|Banc|Question|Résultat|
|---|---|---|
|[Défauts](verrou97.cir) · [168 cas](verrou.csv)|Le courant résiduel est-il coupé après 1 ms et le défaut reste-t-il mémorisé après retrait à 43 ms ?|Pour chaque résistance, 6 cas sur 24 ont déjà coupé avant le défaut. Pour 50 mΩ, 10 Ω, 47 Ω et 100 Ω, les 18 autres cas sont en défaut à 25 ms et le restent à 55 ms. À 150 Ω, seuls 12 sur 18 coupent avant le changement de SYS.|
|[Deux domaines](domaines97.cir) · [128 cas](domaines.csv)|Les capacités réelles de part et d’autre du [TLV75528](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) peuvent-elles provoquer un faux arrêt ?|32 coupures avant 23 ms. Parmi les 96 autres, deux coupures lors des transitions de 150 µs avant 42 ms.|
|[Commande](commande97.cir) · [120 cas](commande.csv)|ON est-il bas pendant la première milliseconde et après une alerte ?|Sans fuite, 8 dépassements de 0,35 V pendant la première milliseconde sur 24. En régime établi, ON est compris entre 1,187 et 1,693 V puis entre 0,270 et 0,274 V sur défaut. Une fuite de 100 kΩ vers SYS suffit à dépasser le niveau bas garanti.|

Les bancs de puissance imposent 3,2 ou 4,4 V et deux jeux de paramètres combinés. L’un associe le seuil bas, la montée rapide et un délai de 90 µs. L’autre associe le seuil haut, la montée lente et 110 µs. La détection chronomètre un dépassement continu. Le composant réel compare dix fenêtres consécutives de 10 µs. Le modèle de courant de court-circuit impose une limite instantanée simplifiée. La source parfaite ne reproduit ni l’effondrement du chargeur ni une remise sous tension du comparateur. Les valeurs d’énergie du [bilan](bilan.txt) ne constituent pas une qualification thermique.

La colonne abus signale la mémorisation avant injection. trip mesure la mémoire à 25 ms, usb à 42 ms et fin à 55 ms. Q représente ici le défaut du comparateur. La logique de mise en marche, l’ESP32-S3 et la caméra sont hors du modèle. La coupure du départ ne suffit pas à démontrer leur extinction.

## Répéter et décider

Depuis ce dossier, exécuter les trois .cir avec LTspice 26.2.1 en mode batch puis `bash verifier.sh` avec KiCad 9.0.8 et Python 3 avec NumPy. Le catalogue peut être relu par `python3 catalogue.py dossier` avec une page locale par code. Sur émulateur, observer SYS, ON, ALERTE, MES et SYS_V, puis mesurer Q, EN et V33 sur une charge simulant le verrou. Exiger zéro arrêt intempestif sur les démarrages et aucune remise en marche de la caméra après défaut sans action volontaire. Vérifier la tension minimale du comparateur, le court-circuit déjà présent avant alimentation et les voies de réalimentation par les autres fils. IN53 et IN55 restent ouverts.
