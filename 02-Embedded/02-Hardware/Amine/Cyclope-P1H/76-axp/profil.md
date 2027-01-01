# AXP2101 · Décision avant schéma

Conserver U1 comme candidat. Le témoin P1E ne démontre pas que ses cinq convertisseurs peuvent rester sans inductances. Les alimentations VIN1 à VIN4 sont reliées à VSYS. La [lecture KiCad](pins.csv) retrouve les dix pastilles sans piste ni via sur leur net et les [contrôles](kicad.csv) donnent dix erreurs ERC, aucune violation DRC, aucune liaison ouverte sur les nets déclarés et aucune divergence schéma-carte. Les trois derniers zéros ne lèvent aucune erreur ERC.

## Contraintes de câblage et de configuration

Référence [X-Powers AXP2101 V1.4](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf), pages 7–8, §§6.5 et 6.13, pages 22–23 et 35–53. Empreinte SHA256 du document de travail `9e51d16d84d905c32a001a123be8e6c58213ee21e42d5bdb1458b731dba10f6d`.

|Sortie|FB / LX sur U1|Dépendances à contrôler|
|---|---|---|
|DCDC1|21 / 22|DLDO1 ou DC1SW, broche 20|
|DCDC2|26 / 25|VIN2 en 24|
|DCDC3|4 / 5|VIN3 en 6|
|DCDC4|9 / 8|CPUSLDO et DLDO2 ou DC4SW, broches 10 et 11|
|DCDC5|32 / 35|32 peut aussi être GPIO1 ou RTCLDO2. Le nom SW sur le symbole masque le nœud d’inductance|

**Avant commande** obtenir de X-Powers le profil usine exact de la référence livrée, le multiplexage de 32, le traitement de 35 et la consigne électrique pour chaque FB et LX inutilisée. Exiger une séquence usine inhibant ces cinq sorties et leurs dépendances au démarrage. Ne poser aucun drapeau de non-connexion sur la seule foi d’une lecture du bus. Si une sortie est imposée active, revoir le profil ou dimensionner son étage et ses composants avant arbitrage. Maintenir les protections.

Le code usine 7 correspond à l’absence de démarrage. Les champs rapides sur deux bits emploient 3 pour inhiber. REG80/90/91 portent les commandes issues des eFuses au reset système. REG28 à 2B codent une voie rapide distincte. Les codes nuls au POR restent dormants si 2B[7:6] vaut 00. Activer le démarrage rapide ou le réveil rapide sans revoir les codes peut alors demander les cinq DCDC et les neuf LDO. La veille profonde de l’ESP32 n’implique aucune commande de sommeil du PMIC. REG26[2] sélectionne les tensions au réveil, sans garantir l’absence de commutation.

## Banc de réception

1. Sur matériel de qualification instrumenté et source limitée, capturer avant la première écriture les transitions batterie, VBUS, VSYS, LX1–5, EN, V33 et rails caméra. Vérifier la fonction de la broche 32 avant de la sonder. Ne pas alimenter une carte aux sorties non équipées sur la seule base de ce protocole.
2. Tester insertion du pack, insertion et retour USB produit en veille, franchissement du seuil de charge, retour après défaut et réveil sur B1. Traiter le sommeil AXP séparément si utilisé. Aucun démarrage fonctionnel via USB, aucune alimentation caméra ou émission avant autorisation. Tester les modes rapides uniquement sur support équipé et autorisé. Conserver chronogrammes, référence, lot, état initial et horodatage.
3. Compléter une copie de [releve.csv](releve.csv) par instant accessible et lancer `python3 -B audit.py copie.csv`. Faire aussi [H43](../43-profil/qualification.md) pour la charge. Lire les causes 20/21, la protection 23, le délai PWROK 25, les voies rapides, 80/81 et les sorties LDO. Décodage des séquences dans l’ordre DCDC1–5, ALDO1–4, BLDO1–2, CPUSLDO, DLDO1–2. Les [exemples](diagnostics.csv) sont synthétiques. Aucun relevé statique ne peut qualifier un transitoire antérieur. Toute sortie inattendue ou protection désactivée impose de suspendre la qualification.

## Simulation de la protection

[LTspice](seuilH76.cir) injecte deux créneaux à 84 ou 86 % de la consigne, espacés de 15 µs au niveau nominal. Durées de 55, 95, 105 ou 150 % des 60, 120, 180 et 240 µs de REG81. Le temporisateur intègre 1 µA sur 1 nF puis se réinitialise. Sur [64 cas](seuils.csv), les huit franchissements attendus ont été détectés et les 56 témoins restent sans déclenchement. Erreur maximale de durée 0,129 µs. Les essais protection inhibée servent uniquement de témoins numériques.

REG23 active au POR les protections à 85 % et la surtension. REG21[6:5] permet de rechercher la cause de l’arrêt. À 400 kHz, trois octets avec acquittement demandent au moins 67,5 µs hors initialisation. La fenêtre la plus courte vaut 60 µs. Le délai PWROK après validation des rails vaut 8 à 64 ms et PWROK est inutilisé sur P1E. Aucune correction logicielle précoce ne peut être présumée. Le modèle conditionnel ignore le masquage interne au lancement, la tolérance de seuil, le comportement de FB flottante et le délai réel de coupure. Il ne prédit pas qu’un composant donné déclenchera.
