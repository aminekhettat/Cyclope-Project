# 89 · Autoriser le blocage depuis le port de charge protégé

**Variante rejetée.** Garder la [paire 88B](../88-impulsion/README.md) comme référence de mesure. Le double rappel bloque la commande si VBUS arrive suffisamment tôt. Il crée aussi une liaison permanente entre deux alimentations et perd la protection lors de montées simultanées.

[Carte modifiée](KiCad/Marge/Principal.kicad_pro) · [Schéma principal](Principal.pdf) · [Verrou 88 inchangé](Protege.pdf) · [Montage Blender](Cyclope-Polarisation.blend)

## Hypothèse et mécanisme

USB5 désigne le contact brut. VBUS est la sortie du fusible électronique U2, avant le [chargeur BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf). SYS est la sortie du chemin de puissance du chargeur. R44 de 47 kΩ remplace C42 et relie VBUS à la grille INH. R42 de 47 kΩ relie SYS à cette même grille. Quand Q1 est bloqué et les deux sources rigides, INH tend vers leur moyenne. Si VBUS est déjà à 4,4 V et SYS à zéro, les 2,2 V obtenus peuvent faire conduire Q2 et décharger EN avant le retour de SYS.

Quand les sources arrivent ensemble, la capacité de grille retarde le blocage. En outre, les résistances offrent un passage direct entre les rails. Avec 5,25 V d’écart et deux résistances à −1 %, le courant initial vaut 5,25 V / 93,06 kΩ, soit 56,4 µA. Sur un rail déchargé de 42,1 µF sans autre charge, la constante de temps approche 3,92 s. Un faible courant peut donc produire une tension significative en plusieurs secondes.

## Sept bancs LTspice et 818 cas

Les fronts des sources sont imposés pour séparer leurs effets. Les transistors et les capacités parasites sont modélisés de façon simplifiée. Pour le [TPS63802, section 6.5](https://www.ti.com/lit/ds/symlink/tps63802.pdf), surveiller EN dès 1,60 V sur la montée de SYS et examiner également les valeurs dès 1,20 V si la sortie était déjà établie. Objectifs de commande de 0,40 V maximum au repos et 1,20 V minimum en marche. Ces tests ne déterminent pas directement si V33 démarre.

|Banc|Résultat utile à la décision|
|---|---|
|[Reprise à froid](reprise.csv), 162 cas|Si SYS commence à monter en même temps que USB5, EN atteint 4,384 V après 1,60 V de SYS. Avec SYS retardé de 200 µs, VBUS commençant au plus tard à 50 µs et montant en 100 µs, le maximum reste sous 0,117 V. Si VBUS attend 500 µs, la protection échoue à nouveau.|
|[Creux de SYS](creux.csv), 144 cas|Sur un palier bas de 945 µs avec alimentation de VBUS pendant le creux, EN reste sous 0,117 V après franchissement de 1,60 V. À 1,35 V de tension résiduelle, EN peut atteindre 4,383 V pendant le palier avant que VBUS agisse.|
|[Branchement USB](prise.csv), 144 cas|En marche sous fuite de 1 kΩ, le minimum de 1,157 V est inférieur à la limite haute garantie. À l’arrêt, le pic sous cette fuite vaut 0,201 V.|
|[Ordres et défauts](compact.csv), 200 cas|En mode normal à sec, EN atteint au moins 2,07 V sur ordre. Après arrêt sous 1 kΩ, le maximum reste sous 0,115 V. Sous 100 Ω, il approche 0,959 V.|
|[Faisceau](coupure.csv), 64 cas|La rupture de INH sous fuite de 1 kΩ donne au plus 0,217 V sur EN à 12,9 ms lorsque les deux rappels sont alimentés. L’ouverture du seul conducteur EN sous fuite peut encore maintenir une commande haute.|
|[Défaillances](panne.csv), 32 cas|0 sain, 1 R44 ouverte, 2 R44 court-circuitée, 3 R42 ouverte. Un court-circuit de R44 bloque la marche et impose environ 81,6 mW à R27. Ces essais se font avec VBUS présent.|
|[Retour entre rails](retour.csv), 72 cas|SYS seul à 4,4 V, VBUS atteint 0,2724 V avec la décharge R123 et R124. VBUS seul à 5,25 V, SYS atteint 0,509 V avec 10 kΩ de charge et 2,719 V avec 100 kΩ. À vide simulé, il dépasse 5,24 V à 30 s. Le chargeur et ses autres charges sont omis dans ce calcul de sensibilité. Ce dernier chiffre ne prédit pas la tension de la carte assemblée.|

## Routage et intégration

La [distance sur la face avant](proximite.csv) entre INH et l’ancrage USB S1 passe de 0,103 à 0,240 mm. La reprise déplace une via de masse de 0,10 mm, ajoute trois vias dont deux en pastille et allonge le cuivre de la principale de 11,294 mm. Les [contrôles](controle.txt) retrouvent 325 vias sur la principale et 103 sur le verrou. Les deux ERC et DRC avec parité sont vierges. Blender ne relève pas d’intersection sur le volume nominal de R44. La traversée des couches internes à proximité des signaux impose une nouvelle analyse de couplage si ce trajet est réutilisé. La [référence JLCPCB C25792](catalogue.csv) était disponible lors du contrôle.

Pour reproduire, rejouer les sept fichiers .cir dans LTspice 26 puis lancer `bash verifier.sh` avec les outils du lot 86. Le [bilan](bilan.txt) donne les maxima par groupe. Le script variante.py reconstruit la carte à partir de 88B. Pour une mesure comparative sur émulateur, imposer séparément VBUS et SYS avec limitation de courant, enregistrer les deux sens de retour, EN et V33, et répéter avec les charges de la carte. IN41, IN44 et IN45 restent ouverts. Ne pas monter ce circuit sur le produit.
