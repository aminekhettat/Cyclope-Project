# H09 · Fin de charge autonome et sonde du pack

**Décision de conception.** Poursuivre la variante B avec surveillance thermique autonome. Garder la sonde 103AT et le pont TI comme témoin. Une CTN de pente différente avec une résistance unique resserre la fenêtre, au prix d’une baisse de la tension de charge à chaud. Aucun pack ni profil thermique validé. La plage 0 à 45 °C est ici un critère exploratoire en attendant les limites écrites du fournisseur. Elle ne constitue pas une consigne de charge.

## Comparer la terminaison à tensions et courants imposés

|Mode|Configuration étudiée|Seuil en mA|Reprise typique|
|---|---|---:|---:|
|R100|BQ24074, EN1 et EN2 bas, ITERM ouvert|6,46 à 11,94 avec valeur centrale de 8,90|4,10 V|
|R500|Même témoin, EN1 haut après autorisation|21,52 à 32,83 avec valeur centrale de 26,97|4,10 V|
|A|AXP2101, registre 63h réinitialisé|125 nominal|4,10 V|
|B|BQ25628RYKR sans logiciel|20 programmé, sensibilités 30 et 40|4,10 V|

La [nomenclature témoin](../../Cyclope-P1G/90-fronts/nomenclature-Marge.csv) indique U101, R104 de 3,3 kΩ et R102 rappelant USB500 à zéro. Le courant programmé vaut 890 / 3300 A au centre. Les ratios internes du [BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf) sont respectivement 3,3 et 10 % du courant programmé. Les extrêmes combinent RISET ±1 %, KISET de 797 à 975 AΩ et ratios de 2,7 à 4 % ou 9 à 11 %. R500 est une hypothèse conditionnelle. La carte éteinte ne peut présumer cette autorisation.

Sur [AXP2101](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf), §6.7.3, la remise sous tension par adaptateur autorise la charge même au-dessus du seuil de reprise. Vérifier 62h avant tout choix, notamment si le courant usine est inférieur ou égal à 125 mA. Une fin précoce est alors plausible au-dessus de 4,1 V. Sur [BQ25628](https://www.ti.com/lit/ds/symlink/bq25628.pdf), §8.3.5.3, le décalage du comparateur aux faibles courants motive les deux sensibilités additionnelles. Ce ne sont pas des tolérances garanties. Top-off désactivé au démarrage. CE doit être bas, TS valide, alimentation reconnue, temporisateur sans défaut et charge autorisée. Après terminaison le convertisseur peut toujours alimenter SYS. Le verrou H08 reste nécessaire.

[cycleH09.cir](cycleH09.cir) rejoue quatre modes, trois jeux de paramètres et quatre calendriers de limitation. Les 528 observations des 48 scénarios concordent avec la table de vérité. Les jeux A répètent le même réglage. La limitation persistante empêche la terminaison dans les 12 cas correspondants malgré la demande finale de 4 mA. Si la boucle se libère, le modèle termine, se réarme sous le seuil et peut terminer à nouveau. Une chute à 4,08 V ne suffit pas au coin R réglé à 4,06 V. À 4,02 V les quatre modes ont quitté l’état terminé.

**Portée.** Le banc injecte les signaux de limitation au lieu de prédire leur apparition. Le courant est une demande fictive de comparateur, plafonnée à 80 mA pour R100. L’état terminé est remis à zéro à la perte d’USB par hypothèse. La mémoire numérique de 1 ms n’émule ni les filtres réels, ni la chimie, ni la reconnexion interne, ni le watchdog, ni le temps de charge. La reprise signifie ici une sortie de l’état terminé. Mesurer le courant réel et vérifier EN, 3V3 et rails caméra à chaque cycle. La suspension USB et les limites matérielles restent ouvertes en H03 et H05.

## Variante B avant logiciel

Le registre 1Bh de TI donne TH5 à 45 °C et TH6 à 60 °C avec le réseau préconisé. **À 45 °C le réglage usine réduit VREG de 200 mV et conserve le courant programmé.** Seul le seuil chaud suivant suspend la charge. TS_BIAS est commuté entre les acquisitions. Une protection permanente doit disposer d’une chaîne de mesure valide même lorsque cette polarisation disparaît.

|Montage simulé|Résistance haute / parallèle|Coupure froide °C|Réduction à seuil typique °C|Coupure chaude °C|Cas dans 0 à 45 °C|
|---|---|---:|---:|---:|---:|
|0 · 103AT|5,23 kΩ / 30,1 kΩ|−2,32 à 2,19|44,01 à 45,79|58,28 à 62,03|0/32|
|1 · 103AT|10 kΩ / ouverte|−1,33 à 1,24|30,05 à 31,37|41,77 à 44,56|14/32|
|2 · 10 kΩ B3950|10 kΩ / ouverte|2,79 à 4,95|29,27 à 30,29|39,08 à 41,50|32/32|
|3 · 10 kΩ B3950|10 kΩ / 100 kΩ|−3,65 à −0,82|27,30 à 28,35|37,71 à 40,20|0/32|

[sondeH09.cir](sondeH09.cir) balaye −10 à 70 °C par pas de 0,1 °C. La tension normalisée vaut 1 / (1 + Rhaut / Rparallèle + Rhaut / RCTN). Comparateurs froid 72,8 à 73,8 %, chaud 33,9 à 34,9 %, réduction à 44,8 % typique. Les polarités opposées des deux seuils explorent les fenêtres étroite et large. Le réseau utilise ±1 % par résistance, R25 et pente. Les cas dupliqués lorsque le shunt est absent servent à garder la même grille. La courbe [Semitec 103AT-2, page 2](https://files.kempstoncontrols.com/files/331c541740c5cd000547df1144cd93ca/103AT-2.pdf) est interpolée avec variation de pente logarithmique indicative. B3950 utilise une loi bêta idéale, sans référence de pack confirmée. Le contrôle Python retrouve ses seuils à 0,01 °C près. Le modèle ignore la fuite, l’hystérésis, le retard, l’autoéchauffement et la dispersion de contact.

[Croisement H06](croisement.csv) sur les 256 régimes B à 320 mA. Pour le montage 2 à 35 °C, les 128 températures de cellule atteignent la zone de réduction possible. Dans 34 cas la suspension est possible selon les tolérances. Cette comparaison statique ne recalcule pas l’équilibre après changement de courant. Refaire le bilan de deux heures après une charge à 4,0 V et mesurer la capacité utilisable. Ne pas déduire une capacité du seul écart de tension. La résistance 10 kΩ peut partager C25744 de H08 et économiser un placement face au pont TI. Ne pas substituer une CTN de même valeur nominale sans revoir toute la courbe et l’autotest.

## Vérification et suite

Rejouer les deux .cir sous LTspice 26.2.1 en mode batch puis lancer `python3 -B controle.py`. Les [résultats](bilan.txt) et journaux sont conservés. Depuis ce dossier, `bash ../05-comparaison/temoins.sh` rejoue ERC, DRC et parité sur copies KiCad 9.0.8. Principal et Protege passent les trois contrôles. P1A conserve son écart ERC historique. Ces tests couvrent seulement les témoins. Aucun schéma de charge B ni routage ne découle de cet essai.

Sur émulateur de cellule puis pack qualifié, enregistrer VBUS, courant source, courant batterie, TS_BIAS, TS, CE, SYS, EN et 3V3. Balayer les limites de température dans les deux sens, rebrancher à pleine charge, imposer puis retirer une limitation et injecter ouverture, court-circuit et sonde décollée. Tester carte vierge et logiciel bloqué sans aucune charge pendant le port. Valider séparément la coupure de sécurité, le défaut verrouillé et la reprise normale. Aucune mesure physique disponible.
