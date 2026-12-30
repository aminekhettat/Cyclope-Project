# 09 · F1 et F5 · Seconde fenêtre de température sur la CTN

**Révision 09b** · Le brochage de J3 est désormais 1 BAT, 2 TS et 3 GND. [Contrôle des interfaces](../25-interfaces/README.md).

**Retenir la référence fixe pour le banc. Ne pas charger une cellule à ce stade.** Le circuit ajoute une deuxième décision mais partage la CTN du chargeur. Un défaut de contact thermique de la sonde peut donc tromper les deux voies.

## Lecture du circuit

Le [LM393LV](https://www.ti.com/lit/ds/symlink/lm393lv.pdf) possède deux sorties à drain ouvert reliées à BLOCK. La première tire BLOCK vers la masse quand TS est trop bas (chaud). La deuxième agit quand TS est trop haut (froid). Une sortie basse vide C5 à travers R20. Q1 se bloque et R1 ramène CE_N au niveau haut, inhibant la charge. Après retour dans la fenêtre, R17 charge C5. Le comparateur est alimenté sur IN protégé, à maintenir dans sa plage, en particulier sous transitoires. J1.4 devient STOP_N, à laisser libre ou à tirer vers la masse. Le brochage diffère du banc 08. Aucun micrologiciel n’est requis pour cette fonction.

|Option|Contrôle KiCad|Calcul et décision|
|---|---|---|
|[Directe](Direct.pdf)|[ERC](Direct-erc.rpt), 102 broches vérifiées|Seuils proportionnels à IN. Sur [384 cas](fenetre.csv), un dépassement à 3,8 V, jusqu’à 45,25 °C. 3,8 V représente une chute d’entrée hors fonctionnement nominal. Écarter cette solution.|
|[Référence fixe](Reference.pdf)|[ERC](Reference-erc.rpt), 109 broches vérifiées|[576 cas](reference.csv) avec IN à 3,2, 4,35 et 5,25 V. Seuil froid entre 1,96 et 7,80 °C, chaud entre 36,40 et 43,41 °C. La plage commune du modèle est donc approximativement 8 à 36 °C.|

La [LM4040B25](https://www.ti.com/lit/ds/symlink/lm4040.pdf) fixe 2,5 V. R21 alimente la référence et le diviseur. Courant minimal de shunt simulé de 234 µA contre 80 µA nécessaires dans la fiche. Pour 36,1 kΩ au total, les seuils nominaux valent 2,5 × 6,1 / 36,1 et 2,5 × 26,1 / 36,1, soit environ 0,422 et 1,807 V. La sonde de 10 kΩ à 25 °C produit environ 0,75 V sous 75 µA.

[Contrôle indépendant](coins.csv) sur 3 072 combinaisons par inversion de la loi de la CTN. Les cinq résistances à ±1 %, les deux offsets à ±3 mV, la référence à ±30 mV, le courant, la résistance à 25 °C et trois coefficients B sont croisés. Tous les cas incluent 25 °C et excluent les températures hors de 0 à 45 °C. Il s’agit d’une hypothèse de cellule et de seuils statiques. Remplacer la loi exponentielle par la table du pack réel. La référence à 3,2 V d’entrée est un essai du diviseur seul. Elle ne démontre pas une recharge sous cette tension.

## Injection de défauts

Les essais de commande [directs](autorisation.csv) et [avec référence](dynamique.csv) utilisent chacun huit cas, trois seuils de grille et deux capacités effectives. La source SYS est idéale à 4,4 V. L’état réel de la batterie et le chargeur ne sont pas simulés dans cette série.

|Cas|Observation sur CE_N|
|---|---|
|0 · TS = 0,75 V|Autorisation établie avant 180 ms pour les six dispersions.|
|1 à 4 · TS ouvert, court-circuité, chaud, froid|Pas de commande active observée.|
|5 · TS chute à 0,40 V à 200 ms|Interdiction établie à 225 ms pour les six dispersions.|
|6 · perte de la commande de blocage|Autorisation à 0,40 V dans les six essais.|
|7 · court-circuit de Q1|CE_N bas pendant les 600 ms du test, même après retrait de la source.|

[TH1 et TH2](AMDEC.csv) restent ouverts. Cotations initiales proposées, sans données terrain. Vérifier la coupure propre au pack avec une voie thermique indépendante. Vérifier aussi la présence du courant TS lorsque CE_N est haut, les seuils de Q1 sur lot, les fuites, le comportement à la mise sous tension et la reprise près des seuils. Une oscillation de CE_N risque de réinitialiser la minuterie du chargeur. Le filtre sur la grille ne garantit pas une hystérésis.

## Reproduction

Lancer python3 schema.py puis python3 reference.py, exécuter LTspice -b sur les quatre .cir puis python3 verifier.py et python3 coins.py. Les schémas sont isolés et sans carte routée. Les modèles du comparateur, du shunt et du MOS sont comportementaux. Vérifier les empreintes et le brochage fabricant avant routage. Nomenclatures [directe](bom-Direct.csv) et [avec référence](bom-Reference.csv). Entrées JLCPCB [U3](https://jlcpcb.com/partdetail/TexasInstruments-LM393LVDGKR/C3659248), [Q1](https://jlcpcb.com/partdetail/2N7002/C8545) et [U4 local au banc](https://jlcpcb.com/partdetail/TexasInstruments-LM4040B25IDBZR/C701880). L’ESP32-S3 de la carte principale demeure inchangé.
