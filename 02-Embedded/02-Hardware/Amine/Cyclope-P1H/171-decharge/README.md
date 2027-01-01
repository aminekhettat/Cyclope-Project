# H171 · Extinction de la caméra avant réarmement

## Circuit étudié

Dans les [connexions](../154-chgled/connexions.csv), U301 reçoit ESP_EN sur ses trois entrées 2, 5 et 10. Quand ESP_EN tombe avec la logique encore alimentée, les autorisations EN_IO, EN_A et EN_CORE peuvent donc tomber ensemble indépendamment de la procédure logicielle. Cette situation diffère de l’[arrêt commandé H105](../105-autorisation-video/coupure.hpp), qui demande successivement le cœur, l’analogique et les IO, avec mesure après chaque étape. Un reset logiciel interne ne signifie pas systématiquement qu’ESP_EN tombe.

Le [générateur](generer.py) recoupe les numéros de pastilles et la [BOM H165](../165-adc/BOM.csv). Les 11 condensateurs sont regroupés par rail. La capacité effective sous tension, les pistes entre condensateurs et leur dispersion restent à qualifier.

| Rail | Repères | Carte seule |
|---|---|---:|
| DVDD | C18 et C156 | 1,1 µF |
| AVDD | C17 et C154 | 1,1 µF |
| DOVDD | C19, C91, C93, C95, C109, C152, C161 | 1,6 µF |

QOD est reliée à OUT pour U151 et U152. Les deux interrupteurs comportementaux utilisent 150 Ω en décharge. Quand VIN disparaît, la décharge peut ralentir selon [TI TPS22917, sections 7 et 9.3.3.1](https://www.ti.com/lit/ds/symlink/tps22917.pdf#page=16). Le cœur utilise le modèle transitoire TI du TLV75515P. Le calcul RC indépendant emploie les 120 Ω de la [fiche TLV755P, décharge active](https://www.ti.com/lit/ds/symlink/tlv755p.pdf#page=12).

## Protocole LTspice

Point de fonctionnement actif, retour aux charges de repos fictives de H169 entre 1 et 1,005 ms, premier ordre à 2 ms. Sources maintenues à 2,8 V et 3,094 V, résistances du cuivre corrigées à 70 °C, simulateur à 27 °C. Boucle de nappe à 94,144 mΩ. L’adaptation des commandes d’arrêt a des fronts imposés de 1 µs. Les mesures sont différentielles côté module. La terminaison réelle du SCCB, les transitoires GPIO, l’effondrement conjoint des entrées, les injections du capteur et les températures extrêmes ne sont pas simulés.

Le seuil de 100 mV est le critère interne H168 pour un rail inactif. Pour une erreur absolue supposée de 5 mV, on accepte une lecture de 95 mV au plus. Une tension vraie de 90 mV ou moins garantit le respect de cette borne haute même si la lecture surestime de 5 mV. Aucune de ces valeurs ne constitue une spécification OmniVision.

## Résultats

[Mesures et recoupement RC](Decharge.csv). Les durées sont relatives au début de la commande de chaque voie, en microsecondes jusqu’au premier passage sous 95 mV.

| Banc | Écart des commandes | DVDD | AVDD | DOVDD |
|---|---:|---:|---:|---:|
| [Carte seule](Normal.txt) | 2 ms | 364 | 558 | 706 |
| [Reset, carte seule](Reset.txt) | 0 | 364 | 558 | 706 |
| [Reset, +1 µF sur DVDD](Asym.txt) | 0 | 695 | 559 | 706 |
| [Charge accrue](Nappe.txt) | 2 ms | 695 | 2 127 | 2 027 |
| [Même essai, pas fin](Precis.txt) | 2 ms | 695 | 2 127 | 2 027 |

Le cas asymétrique inverse l’ordre de franchissement entre DVDD et AVDD de la carte seule. Il suffit donc d’une capacité externe hypothétique pour rendre cet ordre incertain. Aucun dommage ne peut en être déduit sans limites du capteur et valeurs réelles du module. Le temps de franchissement ne décrit pas à lui seul la chronologie complète des rampes.

Les deux dernières lignes ajoutent 1 µF par rail côté module et portent les deux résistances de décharge des TPS à 300 Ω. Ce sont des sensibilités, sans hypothèse de maximum constructeur. Après 2 ms, il reste 116,26 mV sur AVDD et 99,43 mV sur DOVDD. Le passage de 2 à 0,5 µs de pas maximal modifie les trois durées de moins de 0,04 µs. Les deux valeurs sont donc à distinguer du bruit numérique. Le modèle garde le courant de repos fictif des traducteurs, qui accélère la chute de DOVDD.

Le [criblage RC](Limites.csv) retire toute aide des charges et balaie 120 combinaisons. Avec une résistance de 300 Ω, une capacité totale de 2,6 µF et 2,884 V initiaux, compter 2,704 ms pour atteindre 90 mV sans injection. Si un courant constant de 300 µA entre dans le rail, la limite asymptotique atteint 90 mV et aucune attente finie ne garantit ce seuil. Les champs vides repèrent ces cas ou une limite supérieure. La résistance constante est une approximation particulièrement fragile en perte de source.

## Décision de vérification

Conserver la coupure commandée dans l’ordre prévu et les mesures aval. Un délai de 2 ms seul ne donne pas une preuve de repos. En cas d’échec, poursuivre les demandes de mise en sécurité dans un temps borné, mémoriser le défaut et interdire le réarmement. Un reset par ESP_EN reste à étudier indépendamment, car le programme ne contrôle plus alors les trois fronts. Mesurer ESP_EN, les trois commandes, les sources et les trois tensions différentielles au module. Vérifier également l’isolation vidéo pendant toute la décharge. [AMDEC ouverte](AMDEC.csv).

Exécuter `bash suite.sh` dans ce répertoire sous jetable.py à priorité basse. Le contrôle du journal accepte uniquement le repli Newton suivi du succès explicite de Gmin, conserve les traces intégrales et exige 27 mesures par banc. Les traces existantes sont réutilisées si le circuit est identique. Pour recalculer, travailler dans une copie sans les cinq txt. [Admissions CPU](ChargeCPU.csv) et [affinité](Affinite.csv). Schéma, routage et firmware de production inchangés.
