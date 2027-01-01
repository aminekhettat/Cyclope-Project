# H177 · Contrôle des résistances caméra avec incertitude

**Le contrôle porte uniquement sur les chutes statiques de la grille Capture de H174.** Une validation du produit demande encore les tensions maximales, la réponse transitoire, la séquence réelle et les autres modes de charge. Les quatre témoins sont synthétiques. Aucune mesure du produit n’a été réalisée.

## Correction de H175

Le partage de courant entre les masses du module change à la fois le potentiel de J2.10 et celui de U153.2, référence du régulateur du cœur. Le [modèle ajusté](modele.py) retranche le déplacement de la référence qui manquait dans le calcul H175. La sortie reste régulée dans les cas simulés. [Recalcul des 10 800 points](Correction.csv) par superposition et reconstruction directe de la tension depuis U153.2. La correction est comprise entre −9,842 et 0 µV. DVDD descend à 1,424838 V dans le cas le plus défavorable du balayage, sous le seuil projet de 1,425 V. Les valeurs IO et AV et les douze mesures LTspice de H175 restent inchangées.

## Contrôle à réception

1. Confirmer le sens des 24 contacts selon [H175](../175-nappe/README.md) et le gabarit H117. Utiliser uniquement des relevés obtenus sur banc autorisé. Les résultats du programme ne donnent aucune autorisation de mise sous tension.
2. Copier [Mesures.csv](Mesures.csv). Pour chaque broche, renseigner la résistance totale à chaud entre la pastille et le module, en mΩ, et sa borne absolue d’erreur dans la même unité. Inclure le contact une seule fois. Documenter séparément température, instrument, compensation, dispersion et identifiant du coupon. Une mesure de boucle ne suffit pas pour isoler les cinq branches.
3. Depuis ce dossier sous jetable.py à priorité basse, utiliser `python3 cpu.py reception python3 reception.py Copie.csv Rapport.csv`. Le programme refuse un fichier de sortie existant. Les colonnes de marge doivent rester positives avec une réserve à déterminer sur les transitoires. Une ligne à zéro dans Garde_CC_seule signifie qu’au moins une garde n’est pas assurée.

| Broche J2 | Fonction | Charge du cas de référence sans pont interne |
|---|---|---:|
| 10 | Retour numérique | 92,8 mA au repos du bus et 94,63 mA en ACK |
| 14 | IO | 12,8 mA |
| 15 | Cœur | 80 mA |
| 21 | Analogique | 35 mA |
| 23 | Retour analogique | 35 mA |

Les seuils bas incorporent les 5 mV de garde de H168, soit 2 705, 1 430 et 2 605 mV respectivement pour IO, DV et AV. L’erreur sur les résistances est appliquée séparément. La tension diminue avec la résistance d’aller. En charge constante, pour les deux retours et le lien, chaque tension est un quotient de deux fonctions affines en chaque variable prise isolément. Les termes carrés du retour se compensent après substitution du courant de liaison. Le dénominateur est positif. Les extrema se trouvent donc aux bornes, y compris les limites de lien ouvert et idéal. Les trois minima peuvent provenir de configurations différentes. Les colonnes de retour indiquent la combinaison retenue, inf signifiant un circuit ouvert.

## Vérification

| Résistance par branche à chaud | Borne d’erreur | Cas statiques passant les trois gardes | Pire marge IO |
|---|---:|---:|---:|
| [15 mΩ](GardeA.csv) | 0 | 144/144 | +0,080 mV |
| [15 mΩ](GardeB.csv) | ±1 mΩ | 143/144 | −0,028 mV |
| [25 mΩ](GardeC.csv) | ±2 mΩ | 48/144 | −1,209 mV |
| [50 mΩ](GardeD.csv) | ±5 mΩ | 0/144 | −4,217 mV |

Le témoin B échoue à 24/24 MHz, 30 pF sur MCLK, activité 0,5, sans émission et pendant ACK. Le gain de 80 µV du témoin A reste inférieur à certaines variations de [H174](../174-horloge/README.md). Ne pas adopter 15 mΩ comme limite industrielle.

Rejouer `python3 cpu.py recoupe python3 recoupe.py` puis `python3 cpu.py essais python3 essais.py`. Les [tests](essais.py) vérifient huit entrées invalides et 60 480 points, sommets complets et tirages intermédiaires, sur trois rails. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
