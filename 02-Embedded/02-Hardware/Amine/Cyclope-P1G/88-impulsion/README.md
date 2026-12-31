# 88 · Réduire la durée des impulsions sur EN

**Retenir 88B comme support de mesure. Fabrication suspendue.** Les simulations à froid avec montée de SYS entre 5 et 50 µs sont encourageantes. La reprise en 1 µs, la tenue pendant la charge sous fuite et l’absence de redémarrage après une brève coupure restent à démontrer.

[Principale 88B](KiCad/Marge/Principal.kicad_pro) · [Verrou commun](KiCad/Protege.kicad_pro) · [Schéma principal](Principal.pdf) · [Schéma du verrou](Protege.pdf) · [Intégration Blender](Cyclope-Impulsion.blend)

## Décision de conception

Le [lot 87](../87-marges/README.md) dissipait 265 mW dans R27 en cas de court-circuit de C42. La résistance du verrou passe à 330 Ω en 0603. Celle de la carte principale portant le même numéro reste inchangée. R42 remonte à 10 kΩ pour maintenir INH assez bas en marche malgré la nouvelle résistance série. Le courant de maintien vaut alors environ 0,43 mA à 4,4 V.

C4 et C41 passent à 1 nF C0G. Pour lever la tension de 1 V, il faut ainsi injecter environ 2 nC au lieu de 6,6 nC. Q2 vide les condensateurs plus vite mais une impulsion parasite devient plus visible. La solution 88A conserve C42 de 10 nF comme témoin. La version 88B emploie 3,3 nF C0G pour limiter la transmission des variations de SYS à la grille de Q2 en fonctionnement.

## Interpréter les 1 264 simulations

Sur le [TPS63802, section 6.5](https://www.ti.com/lit/ds/symlink/tps63802.pdf), comparer EN à 0,4 V au repos et 1,2 V en marche. La tension de démarrage recommandée vaut au moins 1,8 V. La colonne expose surveille EN dès que SYS dépasse 1,60 V, minimum de déverrouillage montant. La colonne uvmax examine aussi la zone dès 1,20 V si le convertisseur était déjà établi. Un dépassement indique un risque. Le modèle ne simule ni la mémoire interne du convertisseur ni le rail de sortie V33.

|Essai|88A|88B|Conclusion|
|---|---|---|---|
|Démarrage à froid, pente de 5 à 50 µs|[192 cas](reprise.csv), maximum 0,150 V|[96 cas](repriseb.csv), maximum 0,134 V|Après 1,60 V, aucune excursion au-dessus de 0,4 V sur cet ensemble. Dès 1,20 V, les maxima atteignent respectivement 4,34 et 4,27 V. Les capacités et le nombre de points balayés diffèrent.|
|Insertion et retrait USB, commande active sans rupture, fuite de 100 kΩ|[144 cas au total](prise.csv), minimum 0,113 V|[144 cas au total](priseb.csv), minimum 1,621 V|Sous 1 kΩ, B descend à 1,157 V. Deux cas sur 18 passent sous 1,2 V. Au repos sous cette fuite, le maximum de B reste à 0,203 V.|
|Ordres et défauts|[200 cas](compact.csv)|[200 cas](compactb.csv)|À sec et sans défaut, la marche dépasse 2,07 V. En B sous 1 kΩ, après arrêt moins de 0,116 V. Avec 100 Ω, l’état reste indéterminé.|
|Ruptures du câble|[64 cas](coupure.csv)|[64 cas](coupureb.csv)|Ouvrir EN seul en marche avec 1 kΩ vers USB5 laisse jusqu’à 4,78 V sur la commande. Après ordre d’arrêt, maximum inférieur à 0,116 V sur la fenêtre finale.|
|Défaut de C42 ou R42|[32 cas](panne.csv)|[32 cas](panneb.csv)|Court-circuit de C42, environ 57,3 mW dans R27 entre 8 et 12 ms sous SYS à 4,4 V. R42 ouverte, EN peut rester à 4,38 V à l’arrêt.|
|Creux puis retour de SYS|Non réalisé sur A|[96 cas](creux.csv)|Après un creux jusqu’à 0 V et retour en 1 µs, EN atteint 1,872 V après 1,60 V. Après un creux jusqu’à 0,6 V, maximum de 1,132 V. Les deux valeurs dépassent le niveau bas garanti.|

Les essais de creux imposent une descente de 4,4 V en 5 µs, un palier de 945 µs puis une remontée en 1, 5 ou 20 µs. USB5 arrive pendant le palier. Le modèle suppose une sortie logique initialement basse. Il ne couvre pas un appui maintenu, une batterie réelle ni un redémarrage du logiciel. Mesurer SYS et V33 ensemble avant de décider si la surveillance à 1,20 V s’applique.

## Implantation et achats

La première implantation du boîtier 0603 produisait 0,05 mm de recouvrement entre les enveloppes rectangulaires de Q1 et R27. Le déplacement de R27 de +0,10 mm en X et −0,12 mm dans la deuxième coordonnée du PCB et la reprise de SYS et SHUNT donnent 0,05 mm de jeu nominal. Blender confirme l’absence d’intersection. Contrôler les tolérances. Les [deux routages](controle.txt) restent à 103 et 322 vias. Sur la principale, [INH reste à 0,103 mm de S1](proximite.csv). L’implantation garde très peu de marge à cet endroit.

Les [quatre références](catalogue.csv) étaient disponibles lors du contrôle JLCPCB. La [liste consolidée](ensemble.csv) contient 208 positions et 65 codes. Les deux nouvelles références sont la [résistance 330 Ω de 100 mW C23138](https://jlcpcb.com/partdetail/C23138) et les [condensateurs 1 nF C76947](https://jlcpcb.com/partdetail/C76947). À 4,4 V et 326,7 Ω, la borne résistive vaut 59,3 mW. Vérifier le déclassement dans la coque fermée. La valeur de catalogue seule ne clôture pas IN43.

## Reproduction et suite du cycle en V

Rejouer les onze .cir sous LTspice 26. Les noms contenant b88 correspondent à B, ainsi que creux88. Exécuter `bash verifier.sh` avec les outils du [lot 86](../86-isolement/README.md). Le [bilan](bilan.txt) distingue les deux configurations. Les deux projets KiCad B passent ERC, DRC et parité. Le témoin A utilise le même verrou. Le script temoin.py contrôle sa principale sur copie temporaire et produit les rapports [ERC](Temoin-erc.rpt) et [DRC](Temoin-drc.rpt).

Sur charge fictive limitée en courant, capturer USB5, SYS, AON, RUN, INH, EN et V33 lors des trois phases du creux. Vérifier l’absence de nouvelle impulsion sur V33 sans commande et la continuité en marche sous branchement normal. Répéter aux extrêmes de température, contrôler le défaut R42 puis reprendre les tests [ESD](../02-esd/README.md), humidité et vibrations après correction. IN41 à IN44 restent ouverts.
