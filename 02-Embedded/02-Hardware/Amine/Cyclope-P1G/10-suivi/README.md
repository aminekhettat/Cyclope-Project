# 10 · Pilotage de la vérification

Ouvrir [le registre hors ligne](index.html) après extraction du dossier P1G. Rechercher un identifiant ou choisir F1 à F9. Les fiches associent l’effet, la prévention, le pilote proposé et la vérification attendue. Les liens vers les journaux sont relatifs au dossier.
Pour le banc 90, suivre le [plan du faisceau](../95-faisceau/README.md) et contrôler INH avant toute alimentation.


|Document|Utilisation|
|---|---|
|[AMDEC](AMDEC.csv)|26 scénarios R3, 22 compléments, 5 décharges électrostatiques, 2 défaillances de l’inhibition thermique et 59 risques d’intégration. Certaines conséquences sont communes à plusieurs causes.|
|[Cycle en V](CycleV.csv)|Neuf fonctions et trois disciplines par fonction. Les colonnes historiques sont conservées. Scenarios_fonction élargit la revue aux modes ajoutés de la fonction entière.|
|[Simulations](Simulations.csv)|Nombre de combinaisons par journal LTspice à partir de l’étape 02. Un cas exécuté peut révéler un défaut. Le compteur ne mesure pas un taux de réussite.|

## Choisir une preuve

Pour chaque essai identifier révision du PCB, schéma, pack ou émulateur, câblage, micrologiciel, appareil de mesure et étalonnage. Inscrire conditions initiales, stimulation, limite chiffrée, valeur mesurée avec son incertitude et chemins des traces. Si le résultat passe, vérifier aussi les variantes et la défaillance injectée. Conserver les échecs. La décision de clôture exige une preuve reliée au critère et une réévaluation du risque résiduel. Les registres actuels sont générés par python3 generer.py. Ne pas saisir des résultats manuellement dans ces exports.

## Points de passage avant intégration

1. Choisir la référence de cellule et sa CTN, la protection du pack et les limites de charge. Vérifier la seconde protection même en défaut simple. Caractériser la température de la coque fermée avant essai porté.
2. Connecter le verrou à son superviseur et au convertisseur sur émulateur. Vérifier EN, la décroissance des rails, les courants de retour et les branchements USB. Le circuit de charge et le verrou sont actuellement deux schémas distincts.
3. Établir le brochage et les limites électriques du module caméra exact. Confirmer tensions et séquence sur charges fictives. Refaire le contrôle des GPIO du micrologiciel avant alimentation du capteur.
4. Reprendre la [carte principale routée](../90-fronts/README.md) avec le verrou et les commandes séparés. Refaire ERC, DRC, règles du fabricant, implantation RF et contrôle de dégagement 3D. Sur prototype, tester les deux côtés de port, vibrations et fuite après vieillissement, puis l’immunité suivant le [plan ESD](../02-esd/README.md).
