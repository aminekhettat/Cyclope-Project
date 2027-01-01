# H83 · Surveillance indépendante de la tension USB

**Décision** — écarter la commande de EN de U2 par le TPS3701. Le superviseur détecte correctement la fenêtre en régime établi, mais peut effacer la mémoire de défaut de U2. Le réseau de mesure peut aussi autoriser une surtension en panne simple. Aucune modification du produit. Le problème d’entrée [H82](../82-entree/README.md) reste ouvert.

[Exigences](exigences.md) · [Analyse de risques](AMDEC.csv) · [Prix et disponibilité](catalogue.csv) · [KiCad](kicad.csv)

## 1. Comparaison avant ajout de composants

Les références du tableau étaient indiquées en stock au relevé JLCPCB. Chaque ligne donne le motif suffisant pour écarter le remplacement direct de U2. Les fonctions restantes ne sont donc pas présumées équivalentes.

|Candidat|USD par pièce|Écart déterminant|
|---|---:|---|
|[BQ24314DSGT](https://www.ti.com/lit/ds/symlink/bq24314.pdf) C2861182|0,454 à 0,844|Seuil de 5,71 à 6 V, supérieur aux 5,50 V de service du PMIC|
|[TPS259571DSGR](https://www.ti.com/lit/ds/symlink/tps2595.pdf) C471038|0,510 à 0,962|Sans écrêtage intégré et à réessai automatique. Les TPS25953x à écrêtage fixe visent 5,7 V typiques|
|[TPS259484AYWPR](https://www.ti.com/lit/ds/symlink/tps25948.pdf) C54883983|1,765 à 2,913|EN actif bas mais OVLO externe, même limite absolue de 6,5 V et mêmes pentes maximales sur IN|
|[TPS26600RHFR](https://www.ti.com/lit/ds/symlink/tps2660.pdf) C2155767|2,038 à 3,311|Entrée jusqu’à 60 V, plage de service à partir de 4,2 V. OVP externe limitée à 4 V recommandés et 5 V absolus. Avec le rapport H79, 20 V donneraient 4,47 V et 27,5 V donneraient 6,15 V. Recalcul indispensable|
|[TPS259474LRPWR](https://www.ti.com/lit/ds/symlink/tps25947.pdf) C2864845, témoin|0,863 à 1,522|Défaut mémorisé et coupure rapide à préserver. EN exposée en amont et seuils insuffisamment robustes selon H79 et H82|

## 2. Fenêtre indépendante sur la commande EN

Le [TPS3701DDCR](https://www.ti.com/lit/ds/symlink/tps3701.pdf) est alimenté sur USB5. Le pont descend depuis USB5 par A de 12,1 kΩ, INA, B de 316 Ω, INB puis C de 1 kΩ à la masse. OUTA et OUTB à drain ouvert peuvent forcer EN à l’état bas. La montée reste assurée par les 24,9 et 10 kΩ de la P1E. L’étude conserve la nécessité d’une voie rapide OVLO distincte.

[256 calculs aux extrêmes](seuils.csv) avec dispersion indépendante des trois résistances, deux signes du courant de chaque entrée à 25 nA et seuils extrêmes corrélés par sens. La valeur de 25 nA est une enveloppe de calcul issue des points publiés, à confirmer sur toute la plage. La [synthèse](plages.csv) à ±0,35 % donne les intervalles suivants.

|Événement du superviseur|Minimum V|Maximum V|
|---|---:|---:|
|Inhibition basse|4,021|4,135|
|Retour depuis une sous-tension|4,052|4,238|
|Inhibition haute|5,291|5,442|
|Retour depuis une surtension|5,158|5,402|

À 5,00 V, la fenêtre peut donc se rouvrir. La voie OVLO de U2 reste susceptible de bloquer la reprise selon H79. Le minimum de coupure basse laisse 121 mV pour les pertes et le délai avant 3,90 V à l’AXP. À ±1 %, les deux limites de coupure haute ne sont plus garanties.

## 3. Trois bancs LTspice 26.2.1 avec modèle TI

Le [modèle TPS3701 non chiffré SBVM551](https://www.ti.com/lit/zip/SBVM551) version interne 1.20 a fonctionné sans changement électrique. LTspice signale un coefficient d’émission de 0,001 pouvant gêner la convergence. Résultats nominaux à 27 °C. La source est imposée, les étages de puissance de U2 et de l’AXP sont absents. Aucune tension de sortie ni conformité de charge ne peut en être déduite.

- [Montée de 5 à 20 V en 10 µs](fenetreH83.log). EN passe par 5,199 V avant d’être ramenée à 22 mV. Retour à 1,433 V lorsque la source revient à 5 V.
- [Front de 5 à 20 V en 200 ns puis de 5 à 27,5 V en 300 ns](rapide.csv). Les deux montées imposent 75 V/µs. La colonne trip est l’instant absolu en secondes du franchissement de 1,076 V. Le délai ci-dessous part de 400 µs. Le choc à 27,5 V teste la survie, au-delà de la plage de service de U2.
- [Démarrage à 20 V en 200 ns](froidH83.log). Avec 1 kΩ et 2,2 nF, EN reste sous 0,722 V puis atteint 1,433 V au retour à 5 V. Une seconde anomalie à 5,60 V l’abaisse à **0,204 V**, sous le seuil minimal de réinitialisation de 0,45 V. Vérifier séparément le comportement fonctionnel de l’ESP32.

|Liaison vers EN|Pic à 20 V|Pic à 27,5 V|Délai µs|Courant crête simulé mA|
|---|---:|---:|---:|---:|
|Directe, 5 pF|5,77|7,93|8,41|78,0|
|1 kΩ et 1 nF|4,39|5,86|10,48|5,71|
|1 kΩ et 2,2 nF|3,20|4,07|12,23|3,97|
|1 kΩ et 4,7 nF|2,37|2,84|14,90|2,77|

Le pic direct de 78 mA dépasse la plage de sortie de 10 mA du superviseur. Ce chiffre signale une extrapolation hors domaine. La version filtrée protège mieux EN au prix d’un délai supplémentaire.

## 4. Pourquoi la variante est refusée

**Mémoire de défaut.** Pour maintenir une inhibition sans acquitter un défaut préexistant, la tension EN doit rester entre 0,74 et 1,076 V lorsque U2 reste alimenté. Avec une sortie idéale à 0 V, la résistance série doit dépasser 6,316 kΩ à 5,5 V et rester sous 1,649 kΩ à 20 V. [Bornes incompatibles](maintien.csv), obtenues en divisant la tension aux bornes de la résistance par le courant disponible du pont. Un condensateur ne modifie pas cet état établi. L’effet sur le verrou interne de protection est distinct du démarrage utilisateur.

**Panne simple.** [49 cas résistifs](defauts.csv) sans courant d’entrée, avec ouvertures à 1 TΩ et courts-circuits à 1 mΩ. B ouverte à 5,60 V donne INA proche de 5,60 V et INB proche de zéro. Les deux sorties relâchent EN. Cette voie ne peut donc pas remplacer seule la protection rapide. À 20 V le même défaut expose INA au-delà de 6,5 V. À vérifier sur banc protégé avant tout essai produit.

**Coût et encombrement.** La variante à 2,2 nF ajoute au minimum six pièces hors découplage éventuel. Le superviseur et les trois résistances de précision 0402 représentent 0,363 à 0,727 USD avant résistance série et condensateur. Avec les [gabarits KiCad H44](../44-temperature/occupation.csv), un TSOT-23-6, quatre résistances et un condensateur 0402 occupent environ 24,42 mm² hors pistes et marquages. À 5 V, ajouter 373 µA dans le pont et 8 µA typiques pour le superviseur à la consommation USB. Le circuit est alimenté côté prise. La fuite sur batterie reste à mesurer. Le [témoin P1E](usb.csv) garde dix erreurs ERC sur U1, zéro erreur DRC, aucune liaison ouverte et parité correcte. Aucun nouveau placement validé.

**Suite de vérification.** Tester la protection retenue en court-circuit mémorisé puis appliquer une surtension, une sous-tension et un retour à 5 V sans débranchement. Vérifier simultanément EN, OVLO, courant, VBUS aval, présence USB, absence de démarrage fonctionnel et absence de réessai sur défaut persistant. Répéter carte vierge. Conserver les essais [H82](../82-entree/essais.csv).

## Rejeu

Exécuter sur copie. Le modèle TI est à placer à côté des trois fichiers .cir. Les journaux inclus permettent le contrôle hors ligne.

```sh
python3 controle.py
/usr/bin/python3 ../80-reprise/broches.py
python3 ../80-reprise/kcontrole.py
curl -fsSL https://www.ti.com/lit/zip/SBVM551 -o modele.zip
unzip -p modele.zip TPS3701_TRANS.LIB | tr -d '\r' > ti3701H83.lib
echo 'f9971a8c4dfc1995839d65abd0e9b5789e06dd3211c900b8876d75b923299d2b  ti3701H83.lib' | sha256sum -c -
```

Lancer ensuite chaque .cir avec LTspice en mode batch et relancer le contrôle. Le modèle propriétaire reste hors dépôt.
