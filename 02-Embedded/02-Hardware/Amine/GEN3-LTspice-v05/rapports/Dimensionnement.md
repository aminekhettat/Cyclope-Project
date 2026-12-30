# Dimensionnement électrique du prototype

## Liaison entre boîtiers

Retenir pour essai une paire souple en cuivre AWG 24, 0,205 mm² par conducteur, longueur de 30 cm entre cartes. Viser 110 mΩ aller-retour à 20 °C, contacts compris. Conserver l’AWG 26, 0,129 mm², si la souplesse ou la masse l’exige. Comparer les échantillons par mesure quatre fils, après flexion et cycles de connexion. Pour 60 cm, recalculer la section et tester une seconde paire en parallèle. Le diamètre extérieur, les brins, la gaine et le rayon de courbure restent à choisir. Rejeter une liaison qui ne tient pas le courant de défaut ou échauffe les branches.

À 3,2 V à vide et 910 mA demandés sur le 3,3 V, les cas 35, 43, 51 et 59 de Matrice donnent 136, 176, 241 et 354 mV de chute sur 30 cm, respectivement en AWG 24, 26, 28 et 30. Les pertes de boucle sont de 168, 220, 310 et 477 mW pendant le plateau. Ces cas isolent le câble sans TPS2553. Les cas 165 à 168 simulent le partage USB, 169 le vieillissement et 170 à 171 la vitesse du régulateur.

Avec le TPS2553 et les deux régulateurs caméra, comparer les lignes à 3,2 V de Prototype et Ensemble. Le câble AWG 24 dissipe 183 mW contre 241 mW en AWG 26. Son courant atteint 1,288 A en moyenne pendant les dernières 60 µs du stress. Le TPS2553 ajoute 96 mV et VIN descend à 2,729 V. À 3,0 V, la cellule fournit 1,454 A, la liaison 1,411 A et VIN atteint 2,486 V. Le minimum de VSYS est de 2,760 V, soit 160 mV de marge sur le seuil par défaut de l’AXP2101. Mesurer la marge avec le pack froid et usé avant de fixer le seuil logiciel. Ces chiffres ne valent pas comme courant permanent garanti.

## Filtrage

- VSYS. Deux 22 µF près de la broche 34 selon X-Powers et 1 µF à BAT. Hypothèse de 22 µF effectifs cumulés sur VSYS. Les cas 129 à 164 combinent trois capacités de départ, trois d’arrivée et quatre de sortie.
- VIN. Deux 10 µF en parallèle et 100 nF près du TPS63802. Viser 10 µF effectifs. TI indique au moins 4 µF effectifs.
- Sortie. Prévoir trois emplacements de 22 µF et 100 nF. Viser 33 µF effectifs à 3,3 V, à confirmer avec la référence réelle. Le minimum TI est de 7 µF effectifs au-dessus de 2,3 V de sortie. Aux cas 41 à 44, les minima sont de 3,179, 3,212, 3,230 et 3,243 V pour 11, 22, 33 et 47 µF effectifs. Passer de 33 à 47 µF ne gagne ici que 13 mV. Vérifier la stabilité en mode automatique et à froid. Recompter tous les condensateurs locaux dans la charge totale.
- Pont de retour. La table 10-5 de TI propose 511 et 91 kΩ, soit 3,308 V environ. La consigne du banc moyen est arrondie à 3,309 V. Avec les deux résistances et VFB à ±1 %, les extrêmes théoriques en PWM sont proches de 3,22 et 3,40 V. Detail conserve le pont du témoin à 280 et 50 kΩ pour 3,300 V.
- Bobine. TI cite la famille DFE201612E, 470 nH, 26 mΩ et 5,5 A de saturation. Vérifier le suffixe, la baisse d’inductance, le courant thermique et la recommandation de marge de 20 % sur le courant de crête.

## Connexion, déconnexion et eau

Le port entre boîtiers transporte une tension variable et un bus de commande. Employer un connecteur dédié détrompé. Réserver USB-C à l’entrée 5 V. Ne jamais présenter VSYS brut comme une alimentation USB-C. Les résistances Rd ne déterminent pas à elles seules le courant disponible.

Branchement étudie une sortie déjà alimentée à 4,2 V avec convertisseur inhibé. Sur 140 mΩ et 10 µF, une montée de 10 ns donne 12,81 A, une montée de 100 µs donne 0,52 A. Rampe sans ESL donne 0,104 A pour 500 µs. À 60 mΩ et 5 µF, le maximum de 5,914 V dépasse la limite fonctionnelle de 5,5 V et approche la limite absolue de 6 V. Ces valeurs dépendent du modèle des contacts. Elles motivent la limitation active de l’appel de courant. Dans Prototype, le câble est raccordé avant activation du TPS2553 et l’appel atteint 48 mA environ avant démarrage du convertisseur. Ce banc ne reproduit pas l’insertion à chaud derrière un interrupteur déjà activé.

Coupure ouvre le contact pendant 1, 20 ou 100 µs côté départ ou arrivée. La charge à puissance constante s’atténue artificiellement entre 2 et 1,8 V. Les minima à 1,8 V reflètent cette hypothèse. L’oscillation calculée entre contacts ouverts dépend fortement des 15 pF supposés et de l’absence de modèle d’arc. Ne pas l’interpréter comme la tension sur le circuit intégré. Les TVS sur les cartes ne protègent pas nécessairement le conducteur flottant. Tester rebonds, décharge résiduelle, tension inverse et défaut d’isolement sur alimentation limitée, sans port sur le visage. Qualifier joints, sueur, corrosion, traction, cycles de flexion et état débranché. Aucun indice IP démontré.

## Caméra et communication

Sur CameraXC, un appel caméra à 1,2 ms intervient avant stabilisation du cœur. Le minimum à partir de 1,35 ms est proche de 1,21 V. Sur Sequence, le cœur franchit 1,425 V à 1,408 ms. En différant la charge jusqu’à 1,5 ms, les minima restent au-dessus de 1,498 V et 2,794 V pour les trois répartitions. Les deux LDO dissipent ensemble environ 124 à 221 mW pendant le stress, hors courant propre. Utiliser une validation des tensions et les délais du fournisseur. Les temps de simulation ne prescrivent pas les délais de démarrage du micrologiciel.

Sur le bus simple à 400 pF, le temps de montée de 30 à 70 % passe de 1,118 µs à 0,746 µs en remplaçant 3,3 par 2,2 kΩ. La fiche de l’AXP2101 caractérise l’interface à 1,8 V. Prévoir deux domaines, avec tirages de 2,2 kΩ de chaque côté et un BSS138 par ligne à évaluer. Traduction donne jusqu’à 0,948 µs côté 3,3 V à 400 pF, proche du maximum de 1 µs en mode standard. Viser 200 pF ou moins côté câble, pour environ 0,57 µs. Vérifier niveaux bas, masses décalées, tirages internes, démarrage hors tension, dispersion du seuil MOS et capacité des protections. Les tensions absolues des entrées doivent être confirmées. Ce bus est distinct de la liaison parallèle DVP.
