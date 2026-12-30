# 07 · F1 et F6 · Accès à la prise de charge

**Retenir pour essai une fiche dont le surmoulage reste à au moins 0,7 mm du plan de bouche en position engagée.** Cette prescription provisoire s’applique aux trois gabarits étudiés. Vérifier la cote du connecteur et l’engagement effectif des contacts sur échantillons. Le capteur reste débranché.

[Carte KiCad](KiCad/P1A.kicad_pro) · [Coque Blender](Cyclope-USB.blend) · [Tolérances](tolerance.csv) · [Contrôles mécaniques](contacts.csv)

![Ouverture inférieure, bouchon enlevé](prise.png)

## Choix mécanique

La [translation de 0,8 mm](deplacement.rpt) de J1 sans reprise du routage produit 128 violations. La [coupe de 0,8 mm](../04-coque/bord-drc.rpt) en produit 28. La solution conserve J1 et l’ESP32-S3 à leur place. Le bord passe localement de 82 à 81,72 mm. La bouche supposée à 81,45 mm reste en retrait de 0,27 mm. C9 remonte de 0,30 mm et les tracés V33, VBUS et V28 sont ajustés. L’empreinte locale USB_C_HRO_P1G reprend USB_C_Receptacle_HRO_TYPE-C-31-M-12 de KiCad 9 avec sérigraphie raccourcie. Les pastilles restent identiques.

Le passage inférieur mesure 14,8 × 7,6 mm. Le séparateur, l’isolant et la réserve de cellule sont décalés de 0,9 mm vers l’arrière. La marge au fond tombe à 0,9 mm sur l’axe longitudinal. À vérifier sur pack réel avec gonflement et débattement vibratoire. Une réserve de bouchon est dessinée. Son maintien et sa compression restent à développer.

## Mesures comparées

|Configuration|Sans intersection au nominal|Limite|
|---|---:|---|
|[BAT6](../04-coque/insertion.csv)|2/12|Contour et passage|
|[Contour réduit et première ouverture](avant.csv)|6/12|La fiche de 14 mm rencontre la séparation|
|[Ouverture élargie et séparation décalée](insertion.csv)|9/12|Les trois surmoulages en retrait de 0,05 mm touchent la carte|

Les [capacités JLCPCB](https://jlcpcb.com/capabilities/Capabilities) indiquent une tolérance courante de ±0,2 mm au détourage et 0,2 mm de retrait cuivre au bord fraisé. La règle KiCad reste à 0,5 mm. Le balayage simule ±0,2 mm sur la profondeur relative et ±0,15 mm transversalement sur chacun des deux axes, avec la position nominale. Les décalages transversaux sont des hypothèses. Le fraisage du raccord à 45° doit être confirmé par le fabricant.

|Retrait en mm|0,05|0,4|0,7|1,0|
|---|---:|---:|---:|---:|
|Cas sans contact sur 81|0|51|81|81|

Le test Blender recherche les intersections de surfaces d’un volume rectangulaire balayé en translation. Il ignore le jeu angulaire, le verrouillage, les défauts de forme et les efforts. Les 213 cas dégagés sur 324 ne représentent pas une probabilité de réussite. Essayer à sec la fiche retenue dans les deux sens, puis contrôler courant, échauffement, traction, cycles et étanchéité après vibrations.

## Vérification électrique

[DRC et parité](drc.rpt) sans défaut sur le contour à dix sommets. [ERC](erc.rpt) avec dix erreurs persistantes sur U1. La qualification de l’AXP2101 reste bloquée. [Résistances calculées](chutes.csv) à 25 µm de pas, chute VBUS à 1,307 A de 74,3 mV. Les [12 cas LTspice](bord.log) comparent les deux routages à trois tensions de batterie et deux températures de cuivre. Au pire, minimum chargeur de 4,5924 V contre 4,5916 V sur BAT6. L’écart inférieur à 1 mV ne justifie aucune conclusion sur le chargeur réel. La simulation couvre les pertes série, avec les mêmes limites qu’en [03](../03-puissance/README.md).

Pour reproduire, lancer bash verifier.sh depuis ce répertoire avec KiCad 9, Blender 5, pcbnew, NumPy, SciPy et Shapely puis LTspice -b bord.cir. Le script régénère la carte et la coque. deplacement.py permet de reproduire séparément l’échec en translation.
