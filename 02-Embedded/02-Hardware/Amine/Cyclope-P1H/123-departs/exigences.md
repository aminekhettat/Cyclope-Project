# H123 · Départs PMIC et vidéo

Conserver H122 G comme témoin. Reprendre uniquement le placement et le cuivre de la copie. Interdire toute nouvelle coupure sur GND et V33. Exiger zéro ouverture sur USB5, VBUS, BAT, VSYS, LX1, LX2 et AVDD avant de comparer les variantes vidéo. Vérifier les retours, la capacité en courant et le nombre de vias. Conserver H72, les appuis, les boutons, le connecteur de nappe et le module radio. Aucun achat ni fabrication.

Le premier placement de R12 en X 49,05 et Z −4,25 touchait la fixation J1. Rejeter ce placement. Le témoin P utilise X 51,55 et Z −4,65 et passe le contrôle des isolements. Dix priorités de routage ont été étudiées sur les alimentations. Les lignes # de priorites.txt signalent les échecs du solveur. Confirmer avec KiCad après routage de toutes les familles. P laisse 72 connexions sur 46 réseaux, dont six sur ESP_EN. Le démarrage reste impossible à qualifier.
