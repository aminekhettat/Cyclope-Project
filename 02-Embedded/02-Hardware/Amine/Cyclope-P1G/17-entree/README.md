# F1 · Ce que voit l’entrée avant que U2 ne puisse couper

**Retenir le [réseau RC de 4,7 µF](Reservoir.pdf) pour essais comparatifs sur source limitée.** Aucun remplacement autorisé en fabrication. Un contact accidentel avec 20 V reste un cas dimensionnant à arbitrer. Ce scénario de défaut ne constitue pas un mode USB demandé.

Sur le lot 16, J1 alimente D5 et C36 avant U2. Si une source impose une tension durable supérieure au seuil d’avalanche de D5, ouvrir U2 laisse la diode alimentée. Une limitation à 0,5 A maintenue dans une avalanche supposée à 7 V représenterait déjà 3,5 W. La rampe dV/dt de U2 traite uniquement la capacité en aval.

## Comparaison de quatre schémas KiCad

|Version|Protection et filtrage|Pic à 5,25 V|Pic de courant|Pente descendante maximale en valeur absolue|Cas hors pente sur 24|
|---|---|---:|---:|---:|---:|
|0 [Origine](Origine.pdf)|D5 et 220 nF|7,94 V|6,71 A|19,47 V/µs|3|
|1 [Filtre](Filtre.pdf)|TVS2200 et 1 µF|10,07 V|12,43 A|15,90 V/µs|1|
|2 [Amorti](Amorti.pdf)|Version 1 avec branche série 1 Ω et 1 µF en parallèle|9,13 V|13,25 A|6,20 V/µs|0|
|3 [Réservoir](Reservoir.pdf)|Idem avec 4,7 µF dans la branche RC|7,21 V|13,33 A|4,49 V/µs|0|

Les maxima proviennent de cas différents. La résistance est en série avec C40 seulement. À 9 V la version 3 satisfait encore les deux pentes sur la grille. À 20 V, 8 cas sur 24 excèdent 23 V et 2 franchissent une limite de pente. Le réseau demande plus de courant à l’insertion. Le pic théorique de 50,8 A sous 20 V vient d’un générateur de tension sans limitation dynamique. Ne pas le reproduire sur un port grand public. L’énergie calculée dans R40 atteint 0,982 mJ sur 30 µs. Vérifier la courbe impulsionnelle et la répétition avant essai. La puissance nominale continue ne suffit pas.

## Domaine de validité

La [fiche TPS25947 §6.1](https://www.ti.com/lit/ds/symlink/tps25947.pdf) fixe 28 V en maximum absolu et 100/10 V/µs en montée/descente. La plage recommandée s’arrête à 23 V. La [TVS2200](https://www.ti.com/lit/ds/symlink/tvs2200.pdf) tient 22 V au repos. Selon la polarisation initiale, son écrêtage spécifié à 40 A sur onde 8/20 µs peut dépasser 28 V. Aucune marge garantie pour U2. La [TPD1E10B06](https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf) du témoin a un seuil minimal de 6 V. Les lois linéaires par morceaux 7 V + 0,35 Ω × I et 27,6 V + 0,02 Ω × I sont des hypothèses de sensibilité. Elles ne décrivent ni échauffement, ni destruction, ni impulsion IEC 61000-4-2.

Câble 0,1 à 2 µH et 0,1 ou 0,5 Ω, fronts 50 ns ou 5 µs, capacités effectives 35 ou 100 %. Pas de courant aval. Les bancs ne couvrent ni retrait, ni polarité inverse, ni surtensions sur CC, ni courant de charge simultané. Pour le prochain essai, mesurer USB5 et VBUS ensemble sur source bornée, quantifier le courant intégré, la dissipation de R40, les chutes du câble, le rebond de contact et l’interaction avec la coupure de U2. Rejouer ensuite sur modèle fournisseur et prototype instrumenté. E2, E7, N8 et immunité ESD restent ouverts.

## Reproduction et achats

Exécuter python3 schema.py, les deux .cir sous LTspice puis python3 analyser.py. Quatre ERC sans violation, comparaison des 63 connexions exportées au total. Empreinte de U5 indicative à contrôler avec le plan DRV, pad exposé à la masse. [Bilan](bilan.csv) et [détail](detail.csv) des 288 cas. Le repère J1 est un connecteur de mesure local. Le montage n’est pas routé.

Références catalogue JLCPCB à revérifier au moment du devis, sans garantie de stock. [TVS2200DRVR C523793](https://jlcpcb.com/partdetail/TexasInstruments-TVS2200DRVR/C523793), [1 µF 50 V C1848](https://jlcpcb.com/partdetail/2200-CL31B105KBHNNNE/C1848), [1 Ω C17928](https://jlcpcb.com/partdetail/18616-1206W4F100KT5E/C17928), [4,7 µF 50 V C51205](https://jlcpcb.com/partdetail/52218-CL31B475KBHNNNE/C51205).
