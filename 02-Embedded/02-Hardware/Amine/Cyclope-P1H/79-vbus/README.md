# H79 · Détection VBUS et protection de la prise

**Décision de revue.** Conserver la détection H68 comme témoin. Essayer d’abord R17 = 10,2 kΩ et R18 = 2,94 kΩ pour OVLO sur banc instrumenté. La présence H79 à deux résistances reste une option si le retrait réel est trop lent et si le budget de suspension le permet. Aucune variante n’autorise le routage produit.

[Exigences](exigences.md) · [Schéma de détection](Presence.pdf) · [KiCad](KiCad/Presence.kicad_pro) · [Variantes](variantes.csv) · [Références par emplacement](delta.csv) · [AMDEC](AMDEC.csv)

## 1. Seuils et retour après défaut

Les [48 cas LTspice](protections.csv) reprennent les seuils extrêmes et les fuites de ±100 nA du [TPS259474L, §6.5](https://www.ti.com/lit/ds/symlink/tps25947.pdf). Calcul indépendant sur les deux transitions de chaque entrée. Pour une résistance haute A et une résistance basse B, la tension de bascule vaut seuil × (1 + A/B) + courant de fuite × A. La dispersion de ±0,35 % additionne ±0,1 % initial et 25 ppm/K sur 100 K dans les sens opposés. Les cas à ±0,40 et ±0,50 % servent à éprouver la réserve. Exiger les tolérances des composants réellement montés sur la durée de vie.

|R17 / R18|Coupure minimale à maximale, V|Retour minimal à maximal, V|
|---|---|---|
|34,8 kΩ / 10 kΩ, témoin|5,2677 à 5,5124|4,7909 à 5,0305|
|17,4 kΩ / 4,99 kΩ, mutualisation envisagée|5,2776 à 5,5193|4,8001 à 5,0365|
|10,2 kΩ / 2,94 kΩ, essai prioritaire|5,2576 à 5,4969|4,7820 à 5,0161|
|11,5 kΩ / 3,32 kΩ|5,2510 à 5,4902|4,7760 à 5,0100|

La limite de 5,50 V est dépassée sur P1E quand on élargit la dispersion de H66. Le couple proposé préserve 7,64 mV au-dessus de 5,25 V et 3,11 mV sous 5,50 V. À ±0,40 %, il monte à 5,5012 V. Même dans les cas statiques favorables, la dynamique de coupure de [H66](../66-autorisation-usb/README.md) et la reprise à 5 V restent ouvertes. Un simple pont ne garantit pas la reprise sur toutes les unités. Mesurer aussi la contrainte à l’entrée du PMIC, après la chute dans U2.

R4 et R16 restent à 24,9 et 10 kΩ. La coupure basse calculée est de 3,7341 à 3,9169 V. Elle ne garantit pas à elle seule 3,90 V à l’entrée du PMIC pendant une chute de source. Même sans pertes ni fuite, garantir une coupure avant 3,90 V impose un gain ≥ 3,90/1,076 = 3,625. Si l’on exige aussi une remise en conduction dès 4,35 V, il faudrait un gain ≤ 4,35/1,223 = 3,557. Ce second objectif est conditionnel. La détection USB et la permission de charge doivent rester séparées.

## 2. Détection indépendante du port

Le [guide ESP-USB](https://docs.espressif.com/projects/esp-usb/en/latest/esp32s3/usb_device.html) définit les deux limites 4,35 et 4,75 V ainsi que la retombée logique dans les 3 ms au retrait. Le [TPS3808G01](https://www.ti.com/lit/ds/symlink/tps3808.pdf) surveille la prise depuis V33. Comparer les seuils avec ±2 %, hystérésis maximale de 3 % et fuite de ±25 nA. Le [balayage de 40 cas](statique.csv) donne 4,37076 à 4,74632 V à ±0,35 %. Les deux 0402 remplacent trois résistances. La marge de 3,68 mV à la montée laisse environ 303 nA de fuite supplémentaire au point de détection. À ±0,40 %, la limite est dépassée. Sur le pont seul à 20 V imposés, R681 dissipe au plus 27,66 mW dans cette enveloppe. Vérifier le déclassement et les contraintes de toutes les entrées, notamment en absence de V33.

Au débranchement, [24 transitoires](retrait.csv) avec protection initiale et [16 cas croisés](mixte.csv) avec la protection proposée utilisent un interrupteur retardé, un retour imposé et 12 µF en aval. Avec H79 et protection initiale, 19 cas sur 24 satisfont la condition analogique. Avec la protection proposée, H68 en satisfait 3 sur 8 et H79 6 sur 8. Les grilles diffèrent. Aucune fréquence de panne ne découle de ces décomptes. La fuite et le délai d’isolement réels de U2 restent inconnus dans cette situation.

|Détection / OVLO|Pièces codées / références|Trois ponts à 5,5 V|Délai admissible à 100 µA|À 200 µA|
|---|---|---|---|---|
|H68 / initial|120 / 50|382 µA|0,195 ms|Échec même immédiat|
|H68 / proposé|120 / 51|679 µA|1,668 ms|1,323 ms|
|H79 / initial|119 / 50|697 µA|1,718 ms|1,399 ms|
|H79 / proposé|119 / 51|994 µA|2,145 ms|2,017 ms|

Les [bornes conservatrices](variantes.csv) supposent 470 nF en amont et une prise maintenue à 5,5 V jusqu’à séparation. Majorer séparément résistance équivalente, fuite et seuil de décharge. Les [limites corrélées](limites.csv) sont moins pessimistes. Les valeurs de courant incluent les trois diviseurs et une provision de 225 nA pour les entrées au voisinage des seuils. Elles excluent la consommation propre des circuits intégrés, la voie CC et la charge. Le scénario combiné laisse 1,507 mA sur les 2,5 mA d’étude. Vérifier le total à la prise dans tous les états, y compris carte vierge.

Sur une [rampe imposée](rampes.csv) de 5,5 à 0 V en 12 ms, la condition SENSE à 95 % du seuil minimal est atteinte en 2,941 ms environ. Une rampe de 15 ms demande 3,676 ms. Les 20 µs réservées au superviseur correspondent à un échelon de mesure TI. Le délai réel en rampe lente ne peut être garanti sur cette base. Instrumenter TP10, TP11, TP31, V33, courant inverse et rupture mécanique comme en H68. Vérifier l’absence de reprise fonctionnelle après surtension et la reprise de charge indépendante du logiciel.

## 3. Fabricabilité et preuves

Le [catalogue JLCPCB](catalogue.csv) confirme les références proposées au relevé. Les coûts des seuls emplacements R681, R682, R683, R17 et R18 passent de 0,0649–0,1269 USD à 0,0602–0,1054 USD pour la variante combinée. Une pose 0402 et 1,89 mm² de rectangle hors texte sont économisés. Le nombre de références augmente car R16 conserve sa valeur. Les comptes partent de la projection H68 avec 31 TP et deux options hors décompte. Ils excluent les options non figées de limitation de courant de H66.

- [Banc de détection](KiCad/Presence.kicad_sch) sur copie dédiée. ERC vierge, 19 broches vérifiées. Le [chevauchement initial](avant.rpt) de U681 et C681 disparaît après déplacement du repère U681. [DRC](drc.rpt) et [DRC à 0,20 mm](drc-020.rpt) sans violation géométrique, parité correcte. Les 10 liaisons restent à router sur ce gabarit isolé, sans carte auxiliaire prévue.
- [Copie temporaire P1E](parite.csv) avec R17 et R18 seuls modifiés. ERC inchangé à 10 broches ouvertes, zéro erreur DRC, liaison manquante ou divergence de parité. Les [conditions AXP2101](../76-axp/profil.md) restent obligatoires.
- Rejouer depuis ce dossier avec les journaux fournis via `python3 -B comparatif.py`. Pour régénérer, lancer les quatre fichiers .cir en mode batch LTspice 26.2.1, puis le contrôle. Sur copie, exécuter `python3 -B schema.py`, `/usr/bin/python3 -B placement.py` et `python3 -B copie.py`. Le catalogue est une photographie datée. Pour un nouveau relevé, passer un dossier de cache vide à catalogue.py et vérifier les prix avant comparaison.
