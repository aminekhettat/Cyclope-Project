# H84 · Charge autonome et interprétation de VBUS

**Décision** — conserver la protection d’entrée et la gestion du droit USB indépendantes de l’AXP2101. Exploiter sa terminaison et sa reprise autonomes après validation du profil usine. La jauge, la présence du câble et le courant batterie répondent à trois questions distinctes. Aucun nouveau composant ni changement de schéma.

[Exigences](exigences.md) · [Calculs LTspice](marges.csv) · [Diagnostic ESP32](axp_observation.hpp) · [AMDEC](AMDEC.csv) · [Réception sur banc](reception.csv)

## 1. Comportement avant le firmware

Source de travail [X-Powers AXP2101 V1.4](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf), même SHA256 que [H76](../76-axp/profil.md). Voir les tables électriques pages 9 à 12, les sections 6.5, 6.7, 6.9 et 6.13. Les seuils typiques servent au calcul exploratoire.

|Fonction|Ce que U1 apporte|Conséquence pour Cyclope|
|---|---|---|
|Entrée|Plage 3,9 à 5,5 V. Seuil haut typique 7 V, maximum absolu 12 V. Arrêt possible sur surtension|L’intervalle entre 5,5 et 7 V reste exposé. À 20 V imposés sur la prise, U1 ne peut se protéger seul. Maintenir la coupure amont H82|
|Qualification|Détection de présence vers 3,75 V puis essai de source autour de 30 mA et indicateur 00h bit 5|Un résultat favorable ne donne aucun droit de tirage USB. Le courant de la logique et des ponts s’ajoute à celui du PMIC|
|Réglages initiaux|15h code 6 pour 4,36 V ±3 %. 16h code 4 pour 1,5 A. Charge activée selon 18h bit 1. Courant de charge 62h lié aux eFuses|Le réglage de 1,5 A représente un plafond. Le réglage de 500 mA est donné pour 350 à 500 mA. Même le code 100 mA ne réserve rien aux auxiliaires sur un budget de 100 mA|
|Démarrage|Insertion USB configurable comme source de réveil. 20h bit 2 et 21h bit 4 indiquent des causes de marche et d’arrêt|Conserver la veille technique, la caméra inhibée et le nouveau geste B1 après relâchement. Aucun ordre de marche issu du diagnostic|
|Charge|VBUS doit dépasser VBAT de 150 mV typiques, source qualifiée, charge activée, température correcte et absence de défaut|Pour 4,20 V batterie, il faut dépasser 4,35 V au PMIC. À 4,221 V, borne haute du réglage 4,20 V à 25 °C, la référence devient 4,371 V. Valider la tension admissible avec le fabricant du pack|
|Fin et reprise|63h bit 4 actif et 125 mA par défaut documentaire. Fin sous le courant de terminaison avec batterie au-dessus du seuil de reprise. Reprise autour de 100 mV sous la cible|À 4,20 V, attendre environ 4,10 V en descente sans retrait. Une réinsertion peut relancer le chargeur même au-dessus de ce seuil. Ne pas couper automatiquement la charge par logiciel à 100 % de jauge|

**Point critique.** En régulation de courant d’entrée, de tension d’entrée ou de température, la terminaison est temporairement suspendue. Le bit 7 de 67h gère le ralentissement des temporisations. La description indique 50 minutes de précharge par défaut alors que 67h bits 1 à 0 affichent le code 10 correspondant à 60 minutes. Lire le composant livré et mesurer. De même, 50h bit 4 peut retirer la sonde TS de la régulation selon les eFuses. Une lecture corrigée après démarrage ne garantit pas la sécurité antérieure.

## 2. Marge à la broche 37

[Huit chemins](chemins.csv), [64 plateaux LTspice](margeH84.log), demande imposée après la rampe et courant auxiliaire amont de 1,5 mA. Hypothèses [H66](../66-autorisation-usb/README.md) à vérifier sur carte. U2 est passant à 45 mΩ, le second étage éventuel ajoute 135 mΩ, C4 vaut 10 µF. Aucun modèle actif de l’AXP, de la limitation, du câble inductif ou du disjoncteur. Les demandes hors plage sont des stress numériques. Les plateaux correspondent à la loi résistive à moins de 0,24 µV près. Cet accord vérifie le calcul et ne mesure aucune précision matérielle.

Pour 4,75 V, 0,55 Ω de câble et 180 mΩ de chemin, le [plafond résistif](plafonds.csv) avant régulation à 4,4908 V vaut 353,94 mA, contre 434,24 mA sans les 135 mΩ. La permission USB et les limites des composants s’appliquent séparément.

|Demande U1|VBUS U1|Marge sur 4,4908 V|Lecture|
|---|---:|---:|---|
|30 mA|4,727 V|+236 mV|Qualification seule plausible|
|320 mA|4,516 V|+25 mV|Faible réserve pour les contacts et la température|
|440 mA|4,428 V|−63 mV|Réduction du courant de charge possible|
|500 mA|4,384 V|−107 mV|501,5 mA côté prise, seulement 13 mV au-dessus de 4,371 V|
|1 500 mA|3,654 V|−837 mV|Point résistif hors service, la protection et la régulation doivent intervenir avant|

### Partage avec le WROOM

[256 calculs](partage.csv) reprennent les puissances de [H78](../78-autonomie/portH78.cir). Hypothèses de chargeur linéaire, puissance système divisée par VSYS, limite 16h réglée à 500 mA après autorisation, borne basse de 350 mA, second étage éventuel à 343,32 mA minimum et limite de tension ci-dessus. Les pertes additionnelles et la dynamique de la batterie restent à mesurer.

À VSYS de 4,2 V, sur le chemin le plus résistif, réserver 125 mA à la batterie laisse 31 mA en moyenne dans le profil le plus chargé. La transmission à 1,184 W dépasse le budget de 64 mA et la pointe de 0,1 ms de 584 mA. Ces déficits peuvent réduire la charge ou solliciter la batterie. Ils ne prouvent pas une panne. **Tester la terminaison avec radio active puis en veille**, en observant les trois régulations. Ne pas imposer de coupure radio sur la seule foi de la moyenne.

## 3. Allocation logicielle et essais

Le fichier esp32_s3_ai_camera_vv.ino de la branche locale de suivi CYCLOPE_GEN3_ESP32CAMSW à 756007d ne référence ni AXP ni XPowers. Le [décodeur C++14](axp_observation.hpp) est un prototype isolé sur BG_WORK. Aucune écriture I²C. Aucune intégration Android ou ESP sur cible. Le pilote devra assurer les étapes suivantes.

1. Lire les causes 20h et 21h, les événements 48h à 4Ah et le profil avant acquittement. Archiver les octets bruts, la version du profil, le numéro de session, la validité et le temps monotone selon [H52](../52-maintenance/README.md). Les événements peuvent aussi disparaître sur transition opposée.
2. Encadrer les acquisitions par deux lectures cohérentes de 00h et 01h. Rejeter les erreurs de bus ou changements intermédiaires. N’accepter 38h et 39h qu’après activation du canal 30h bit 2 et nouvelle conversion attestée. Conserver les 14 bits bruts. La table de mesure s’arrête à 8,191 V, les codes supérieurs restent à clarifier.
3. Distinguer courant entrant batterie, phase de charge, fin signalée et simple présence USB. Une ancienne IRQ ne commande pas l’annonce. Les indicateurs de profil sont un premier filtrage. Les seuils TS, les limites du pack et les temporisations doivent être comparés au profil approuvé séparément.
4. Si lecture incomplète ou instable, annoncer une information indisponible. Garder les causes pour le diagnostic. Réserver la commande des rails, les autorisations et les protections à leurs fonctions dédiées.

[Essais hôte](essais.cpp) sur les 65 536 couples 00h et 01h, lectures incomplètes ou instables, masques IRQ, limites et erreurs de configuration. [Objet ESP32-S3](bilan.txt) compilé à 537 octets de section text avec le compilateur Xtensa 15.2.0 et optimisation de taille. Le chiffre ne comprend ni pilote ni journal. [KiCad](kicad.csv) retrouve sur le témoin dix erreurs ERC connues, zéro erreur DRC, aucune liaison déclarée ouverte et parité correcte.

## Rejeu sur copie

Avec Python 3, KiCad, g++, la chaîne xtensa-esp32s3-elf sur le PATH et LTspice 26.2.1, générer le banc par `python3 banc.py`, lancer `margeH84.cir` en mode batch puis exécuter les contrôles. Les exports présents permettent de vérifier les calculs sans relancer LTspice.

```sh
/usr/bin/python3 ../80-reprise/broches.py
python3 ../80-reprise/kcontrole.py
python3 controle.py
python3 partage.py
bash test.sh
```
