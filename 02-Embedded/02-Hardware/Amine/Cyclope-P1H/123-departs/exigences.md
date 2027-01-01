# H123 · Départs PMIC et vidéo

Conserver H122 G comme témoin. Reprendre uniquement le placement et le cuivre de la copie. Interdire toute nouvelle coupure sur GND et V33. Exiger zéro ouverture sur USB5, VBUS, BAT, VSYS, LX1, LX2 et AVDD avant de comparer les variantes vidéo. Vérifier les retours, la capacité en courant et le nombre de vias. Conserver H72, les appuis, les boutons, le connecteur de nappe et le module radio. Aucun achat ni fabrication.

Le premier placement de R12 en X 49,05 et Z −4,25 touchait la fixation J1. Rejeter ce placement. Le témoin P utilise X 51,55 et Z −4,65 et passe le contrôle des isolements. Dix priorités de routage ont été étudiées sur les alimentations. Les lignes # de priorites.txt signalent les échecs du solveur. Confirmer avec KiCad après routage de toutes les familles. P laisse 72 connexions sur 46 réseaux, dont six sur ESP_EN. Le démarrage reste impossible à qualifier.

## Revue vidéo V2

Les 22 tronçons des 11 signaux DVP sont raccordés. La première tentative V1 avait coupé GND et V33. La reprise des trajets A_D6 et A_D7 sur In2 libère les retours du découplage de U96. Les quatre couches sont conservées. Restent 66 connexions absentes et 129 alertes de marquage. Mesurer les fronts, les retards, le courant et les retours avant de conclure sur la qualité des liaisons. La continuité seule ne clôt aucune fonction de la caméra.

## Revue S

Les essais N, R, S et T conservent les onze voies vidéo et les réseaux prioritaires. Retenir S pour continuer. Exiger aussi la continuité de VREF, VMID, PWRON, TS, CC1, CC2, des quatre tronçons USB et des deux tronçons d’horloge caméra. Le contrôle automatique de S conserve la liste des défauts connus pour détecter les régressions. La libération exigera zéro ouverture et la levée des alertes.

Le matériel doit encore assurer les commandes des rails, la séquence de démarrage et le SCCB. Le logiciel ESP32 doit tester les rails avant autorisation, gérer la veille, le bouton bloqué et la recharge seule. La CAO doit qualifier la nappe, le montage sans outil, les jeux aux tolérances et le maximum de 50 g. Les essais de chaque fonction restent ouverts dans le suivi système.
