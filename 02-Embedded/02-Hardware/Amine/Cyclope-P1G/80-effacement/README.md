# F5 et F7 · Donner aux deux protections un accès direct à l’effacement

**Version de banc retenue pour éprouver IN33.** Au lot 79, une sortie VALID bloquée à 1 empêchait aussi bien la protection thermique que le chien de garde de couper. La version 80 sort VALID du chemin d’arrêt. Les deux protections partagent encore la ligne SAFE et les bascules U2. Un pont vers l’alimentation peut donc encore les neutraliser.

[Schéma](Verrou.pdf) · [Verrou KiCad](KiCad/Protege.kicad_pro) · [Blender](Cyclope-Direct.blend) · [Nomenclature](ensemble.csv) · [Rapport numérique](bilan.txt)

## Lire le fonctionnement

- U2.1 reçoit directement SAFE. Une tension basse efface ARM sur U2.5. ARM bas efface à son tour RUN par U2.13. La remontée de SAFE après refroidissement ne constitue pas un front d’horloge sur RUN.
- U4 abaisse SAFE sur demande thermique par MR_N ou défaut de SYS. U8 peut aussi l’abaisser quand les fronts de vie disparaissent. Les deux sorties sont à drain ouvert, avec une seule résistance de rappel R13 vers NTIME. La sortie NTIME basse demande aussi l’arrêt en cas d’appui prolongé.
- R13 limite le courant venant de NTIME haut. À 2,9 V et 3,3 kΩ nominaux, il est inférieur à 0,88 mA en continu hors fuite. Le rappel R8 de 100 kΩ ramène SAFE à la masse en cas de rupture de R13 sur carte sèche. R4 et D2 restent commandés par VALID pour décharger la temporisation de relâchement sans charger directement SAFE.

|Changement|Justification|
|---|---|
|U2 devient [SN74HCS74PWR](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) en TSSOP-14, [C2866652](https://jlcpcb.com/partdetail/C2866652)|Entrées à hystérésis, utiles avec une remontée lente. Vérifier la commande de NRUN en charge et les seuils réels à 2,8 V. La qualification automobile de la référence précédente ne se transfère pas.|
|R13 passe de 10 kΩ à 3,3 kΩ, [C25890](https://jlcpcb.com/partdetail/C25890)|Référence de R104 déjà présente. Réduit la sensibilité aux fuites et reste sous les courants de caractérisation à sec.|
|Suppression de U3 et C10|Le rappel et les deux drains réalisent directement la priorité des arrêts. Le tampon U9.4 ne commande plus l’effacement.|

Les deux références modifiées étaient disponibles au [relevé JLCPCB](catalogue.csv). Le total des cartes passe de 201 à 199 positions achetées et de 62 à 61 codes. Garder la principale 77 avec R404 à 330 Ω, les touches 21 Limite et les deux sondes 67 de 10 kΩ. Ne pas utiliser les touches 77.

## Ce que montrent les 318 simulations LTspice

### Séquence sur dix secondes

[Modèle](arret80.cir) · [Journal](arret80.log) · [144 résultats](arret.csv). Les seize scénarios combinent trois coins de temporisation du bouton et trois délais de surveillance. Le tableau distingue le démarrage effectif du seul constat de tension basse en fin d’essai.

|Scénarios|Observation|
|---|---|
|0 et 13, chargeur seul ou touche déjà enfoncée au démarrage|Aucune durée de marche mesurée sur 18 essais.|
|1 et 10, marche normale puis essai distinct d’arrêt manuel|9 maintiens et 9 arrêts attendus.|
|2, 3 et 4, aucun premier front, gel ou défaut thermique|27 arrêts après démarrage. La demande thermique disparaît à 5,2 s et le chargeur revient à 7 s.|
|5 à 8, VALID forcée haute ou ouverte avec rappel parasite après 3,8 s|36 démarrages puis 36 arrêts par perte de fronts ou demande thermique.|
|9 et 11, VALID basse ou pont fort sur SAFE dès le démarrage|Aucun démarrage. Ces essais ne prouvent pas la capacité à interrompre la marche.|
|12, fronts parasites entretenus malgré le gel|9 maintiens indésirables. IN30 reste ouvert.|
|14 et 15, VALID haute dès la mise sous tension|Le premier geste ne lance rien. Un second geste peut lancer la carte dans le scénario 14 avant expiration du chien de garde. L’ergonomie en défaut reste à qualifier.|

Les colonnes du premier groupe de bilan.txt donnent le scénario, les arrêts entre 9 et 10 s, les marches trop précoces, les marches à 3,25 s, les arrêts puis maintiens stables de 6,8 à 8 s et les durées minimale et maximale de marche. Les impulsions et les bascules sont modélisées. Le courant de l’ESP32-S3 et la charge de la cellule ne sont pas simulés ici.

### Marges de SAFE

[Modèle](priorite80.cir) · [Journal](priorite80.log) · [144 mesures](priorite.csv). On compare les niveaux à 0,15 et 0,75 fois AON. Ces rapports de travail reprennent les extrêmes relatifs de la fiche de U2 à 2 V. Ils ne constituent pas une garantie constructeur à 2,8 V. Durée basse exigée supérieure à 11 ns. Les modèles résistifs de U4 et U8 reprennent respectivement 0,4 V à 1 mA du [TPS3808](https://www.ti.com/lit/ds/symlink/tps3808.pdf) et 0,3 V à 1,2 mA du [STWD100](https://www.st.com/resource/en/datasheet/stwd100.pdf). Ne pas extrapoler ces résistances en court-circuit pour dimensionner une protection.

À 47 kΩ de fuite ou plus, les 72 essais passent, avec au moins 89 mV de marge basse et 298 mV de marge haute dans cet échantillon. À 10 kΩ vers la masse, les douze cas échouent au retour haut. À 10 kΩ vers AON, sept cas sur douze passent. Les seuils de simulation ne remplacent pas la mesure des fronts et du courant de crête.

### Pont apparu pendant la marche

[Modèle](pont80.cir) · [Journal](pont80.log) · [30 mesures](pont.csv). Le pont est appliqué à 3,8 s. Les 18 cas à 10 kΩ ou plus coupent dans ce modèle nominal. À 1 kΩ et 100 Ω, les 12 essais restent actifs. L’essai nominal à 10 kΩ ne lève pas les réserves du calcul aux limites.

## Routage et validation physique

Les [trois tracés initiaux](variantes.csv) laissaient 0,165 mm entre SAFE et AON. La reprise locale du départ U2.1 a porté le minimum calculé à 0,250 mm, désormais entre U2.1 et U2.2. Le [calcul de voisinage](voisinage.csv) compare pistes, vias et rectangles des pastilles sur les faces externes, hors zones. Une plus grande distance ne prouve aucune tenue à l’humidité. Les [contrôles](controle.txt) et la [parité KiCad](drc.rpt) portent sur le tracé retenu. La carte reste à quatre couches, 41 × 20 × 0,8 mm. Blender reprend les sept conducteurs du lot 79 et retire les deux corps devenus inutiles.

Pour le banc limité en courant, enregistrer NTIME, SAFE, VALID, ARM, RUN et EN. Forcer les défauts sur un montage d’injection isolé. Vérifier le retour à l’arrêt après refroidissement, branchement du chargeur et appui maintenu. Refaire après humidité et vibrations, en surveillant aussi les seuils des deux sondes. La nouvelle ligne commune demande une seconde voie de coupure et une vérification d’arrêt sans redémarrage automatique. Aucune clôture de risque sur ces seuls calculs.

Rejouer les trois .cir avec LTspice 26 puis lancer bash verifier.sh avec KiCad 9, pcbnew, Python, Shapely et Blender 5. Les scripts schema.py et cuivre.py reconstruisent séparément la copie KiCad locale depuis le lot 79 et les segments du présent dossier.
