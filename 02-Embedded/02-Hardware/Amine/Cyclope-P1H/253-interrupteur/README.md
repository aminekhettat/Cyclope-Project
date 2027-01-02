# H253 · U151 et retour numérique de la nappe

**Conserver U151 sur H227.** Le SLG59M610V est une piste de comparaison si l’ordre des alimentations et le comportement en défaut sont démontrés. Son changement de boîtier et de commande ne sont pas autorisés sur le schéma de référence. La mesure du retour J2.10 reste prioritaire.

## Résistance et chute admissibles

[48 simulations RC](Contacts.csv) avec les matrices H232 sur H227 intacte, 24 MHz, capacité effective de 50 %, source à 2,716 V, séquence H236. Le tableau donne la garde IO face à 2,705 V sans émission. Les résistances de nappe à 25 °C comprennent conducteur et contact. La résistance du commutateur est une hypothèse à chaud.

| Aller / retour en mΩ | J à 175 mΩ | J à 31 mΩ | P à 31 mΩ |
|---|---:|---:|---:|
| 20 / 20 | −4,223 mV | −0,837 mV | +1,511 mV |
| 10 / 10 | −2,960 mV | +0,427 mV | +2,774 mV |
| 30 / 10 | −3,262 mV | +0,125 mV | +2,473 mV |
| 10 / 30 | −5,185 mV | −1,799 mV | +0,549 mV |
| 20 / 5 | −2,555 mV | +0,832 mV | +3,180 mV |
| 5 / 20 | −3,997 mV | −0,611 mV | +1,737 mV |

Le retour J2.10 transporte aussi le courant du cœur. Réaffecter 20 mΩ du retour à l’aller, à boucle totale de 40 mΩ, récupère 1,924 mV dans J à 31 mΩ. La seule mesure de la boucle ne distingue pas ces deux cas. Mesurer séparément la chute J2.14 vers le module et la chute de masse du module vers J2.10, en charge et en acquittement distant. Vérifier le lien éventuel à J2.23 selon [H175](../175-nappe/README.md). À 23,60 mA, la perte résistive du canal passe de 97 à 17 µW entre 175 et 31 mΩ. La consommation de commande du nouveau circuit peut dépasser ce gain.

## Comparaison des composants

| Candidat | Données utilisables | Écart à fermer |
|---|---|---|
| [TI TPS22917DBVR](https://www.ti.com/lit/ds/symlink/tps22917.pdf#page=6), U151 | Commande CT, décharge QOD, détection inverse en conduction à environ 500 mA typiques. [C2681320](https://jlcpcb.com/partdetail/TexasInstruments-TPS22917DBVR/C2681320) | 175 mΩ est une hypothèse de calcul issue du point à 1,8 V. Valider à 2,716 V et au courant réel. La détection ne couvre pas tous les faibles courants inverses. |
| [Renesas SLG59M610V](https://www.renesas.com/en/document/dst/slg59m610v-datasheet#page=3) | FC-TDFN 8 de 1,5 × 2 mm. Maximum 31 mΩ à 85 °C ambiants et 100 mA. Décharge de 100 à 300 Ω, pente réglable. Alimentation de commande de 2,5 à 5,5 V. 100 µA maximum à vide en marche, 1 µA en arrêt. [LCSC C17631281](https://www.lcsc.com/product-detail/C17631281.html) | Blocage inverse actif uniquement lorsque ON est bas. À 3,3 V, les 100 µA représentent 330 µW. Vérifier VDD avant AL1 et ON après 90 % de VIN, puis séquence inverse à l’arrêt. La remontée après refroidissement impose de maintenir ON bas en défaut. Ni le point à 23,60 mA ni la disponibilité JLCPCB ne sont établis. |
| [Renesas SLG59M1714V](https://www.renesas.com/en/document/dst/slg59m1714v-datasheet#page=3) | STQFN 16 de 1,6 × 2,5 mm. Surveillance de courant, sortie de défaut, décharge et blocage hors commande. [LCSC C17625823](https://www.lcsc.com/fr/product-detail/C17625823.html) | Les 24 mΩ maximum à 85 °C et 100 mA correspondent à VDD et VIN à 5 V. Inapplicables comme garantie sur AL1. Décharge donnée à 5 V, réglage par résistance et intégration plus complexe. |
| [ETEK ET3148A](https://www.etekmicro.com/wp-content/uploads/datasheets/ET3148A_datasheet.pdf#page=4) | WLCSP6 de 1,56 × 1,06 mm. Blocage inverse y compris en marche. Point typique de 30 mΩ à 2,5 V et 500 mA. | Absence de maximum exploitable à chaud au point de fonctionnement. Seuil différentiel typique de 45 mV. Aucune décharge équivalente à QOD démontrée. Référence JLCPCB non confirmée. |

Le [comparatif H221](../221-commutation/README.md) couvre également TPS22916, TPS22953 et TPS22954. L’existence d’une fiche LCSC ne prouve ni assemblabilité ni stock chez JLCPCB. Aucun prix de lot vérifié pour ces nouveaux candidats. Aucun achat ni changement de nomenclature. Le boîtier seul ne suffit pas à estimer l’espace routable. Une nouvelle empreinte, une liaison VDD et une éventuelle capacité de découplage changeraient l’intégration.

Le [séquencement Renesas](https://www.renesas.com/en/document/dst/slg59m610v-datasheet#page=4) signale un risque de transitoire si VDD et VIN montent ensemble. Sa piste de 10 µF en aval porterait à elle seule le temps de décharge de 2,884 V à 90 mV à environ 10,4 ms sous 300 Ω, sans aide des charges. Écarter cette solution pour le délai de 2 ms. Ne pas transposer C481 entre CT et AL1 sur la nouvelle commande sans étude.

## Critère sur le retour commun

Les [seuils sans émission](Limites.csv) sont vérifiés en rejouant les deux côtés du franchissement par pas de 0,1 mΩ. Pour un aller de 20 mΩ et un commutateur de 31 mΩ, le dernier point positif est de 12,4 mΩ en J et 33,5 mΩ en P au retour. Avec 175 mΩ, il tombe à 3,1 mΩ en P. En J, la garde reste négative de 1,999 mV même à 0,001 mΩ au retour. Ces seuils ne comprennent aucune réserve de dispersion supplémentaire. La fiche de la série FH12 reprise dans H175 ne garantit pas de tels budgets pour le contact et la nappe assemblés. Il faut vérifier la chute différentielle au niveau du module sur les deux côtés de port, sans déduire la résistance d’une seule mesure de boucle.

## Ce que l’ouverture de U151 protège

Le [banc LTspice](Inverse.cir) place C151 de 1 µF **avant** U151. Les condensateurs DOVDD totalisent 1,6 µF en aval. Le [journal](Inverse.txt) contient 120 mesures, cinq pour chacun des [24 cas](Cas.csv). Le courant côté AXP inclut le retour du condensateur amont. Le courant de canal ne concerne que l’aval. Les pics peuvent survenir à des instants distincts.

| Chute imposée, cuivre J | Canal | Ouverture effective | Pic vers la source | Pic dans le canal | Charge vers la source |
|---|---:|---|---:|---:|---:|
| 5 µs | 31 mΩ | 1 µs avant | 320,0 mA | < 0,001 mA | 1,600 µC |
| 5 µs | 31 mΩ | 1 µs après le début | 631,4 mA | 380,5 mA | 1,822 µC |
| 5 µs | 175 mΩ | 1 µs après le début | 575,0 mA | 326,9 mA | 1,769 µC |
| 5 µs | 31 mΩ | maintenu passant | 824,0 mA | 504,6 mA | 4,082 µC |
| 50 µs | 31 mΩ | maintenu passant | 77,5 mA | 45,6 mA | 3,680 µC |
| 50 µs | 175 mΩ | maintenu passant | 77,5 mA | 45,5 mA | 3,674 µC |

Une résistance plus faible réduit la chute en fonctionnement mais augmente le courant inverse avant une ouverture tardive. À 50 µs, la charge renvoyée par le canal dépasse encore 2 µC en maintien, pour un pic inférieur au seuil typique de détection du TPS22917. La coupure préalable du canal isole le module. C151 se décharge toujours vers la source imposée. L’ordre de grandeur est contrôlable directement par C × ΔV, soit 1 µF × 1,6 V.

**Portée du banc.** La tension est imposée de 2,8 V à 1,2 V par une source capable d’absorber sans limite. Les résistances AL1 viennent de H252. La charge de 218,75 Ω représente 12,8 mA à 2,8 V. La décharge de 300 Ω est activée à l’ouverture. Les condensateurs sont idéaux et la commande est un interrupteur comportemental. Le banc ne comporte ni la loi interne de l’AXP, ni les protections intégrées des interrupteurs, ni leurs temps de détection. Le maintien passant constitue une sollicitation de référence. Les courants ne sont pas des prédictions de dommage ni des garanties de fonctionnement sur la carte.

Le [contrôle indépendant](Retour.csv) propage les deux tensions capacitives par exponentielles matricielles sur chaque segment de rampe. Il compare les cinq résultats de chaque cas au journal LTspice avec un échantillonnage de 1 ns. Les écarts absolus restent sous 59 µA pour les pics, 0,00022 µC pour les charges et 0,16 µV pour la tension finale.

**Conditions avant modification.** Obtenir pour ALDO1 la limite de courant et de charge absorbables en fonctionnement, en extinction et en perte de SYS, avec les conditions de capacité externe de stabilité. Conserver C151 tant que ces exigences sont inconnues. Mesurer la chute d’AL1 réelle des deux côtés de U151 et le temps d’ouverture effectif. La plus faible résistance seule ne ferme pas le risque de retour.

## Reproduction

Dans ce répertoire, sous jetable.py à priorité basse, exécuter python3 cpu.py contacts python3 contact.py, puis python3 lecture.py bornes python3 limites.py. Pour le retour, exécuter python3 cpu.py banc python3 inverse.py puis python3 lancer.py et enfin python3 cpu.py controle python3 verifier.py. Le lanceur protège le journal terminé par contrôle d’empreinte.
