# H264 · Séparer capture, commandes caméra et émission radio

**Essayer la séparation sur banc. Conserver H227 intacte.** À 20 MHz de XCLK et 10 MHz de PCLK, en scénario J avec cellule de 140 mΩ, décaler le pic radio après la capture abaisse de 68,68 mV le seuil calculé de batterie à vide pour maintenir SYS à 3,20 V sur les deux phases. Même en différant les échanges SCCB, les 24 cas J du montage initial échouent à la garde caméra. Aucun seuil de production modifié.

## Batterie et temps de fonctionnement

Le [tableau par phase](Separe.csv) reprend les [limites de H239](../239-seuils/Frontiere.csv), cuivre à 70 °C, sans USB et bus SCCB au repos. Chaque limite de capture couvre six profils. Le minimum batterie du cycle séparé est le plus élevé des deux minima. Le pic radio décalé garde les 355 mA du WROOM et 10 mA auxiliaires de [H232](../232-courant/charges.py). La charge caméra est supposée retombée à zéro pendant cette phase. Le modèle ne démontre ni ce repos sur la nappe ni l’absence d’émissions autonomes Wi-Fi.

| Cuivre et cellule | Capture seule | Émission seule | Simultané | Gain sur les deux phases |
|---|---:|---:|---:|---:|
| J, 140 mΩ | 3,3280 V | 3,4103 V | 3,4790 V | 68,68 mV |
| J, 400 mΩ | 3,3997 V | 3,5281 V | 3,6353 V | 107,17 mV |
| P, 140 mΩ | 3,3148 V | 3,3884 V | 3,4499 V | 61,48 mV |
| P, 400 mΩ | 3,3865 V | 3,5060 V | 3,6059 V | 99,88 mV |

Le gain de 151 mV en J à 140 mΩ ne concerne que la fenêtre de capture. Dans Separe.csv les lignes SYS320_pendant_TX à 0 illustrent cet écart en isolant les autres limites de H232. La décision retient uniquement les lignes à 1. Le cas à 3,32 V de cellule reste insuffisant pour les deux phases. Aucune durée d’autonomie ne se déduit de ces seules tensions.

## Tension caméra

Les [1 152 régimes périodiques](Cycles.csv) imposent AL1 à 2,716 V, batterie de 3,70 V et 140 mΩ. La [synthèse](Synthese.csv) donne la plus petite marge du module et des cinq circuits logiques par rapport à 2,705 V. Chaque colonne résume 24 combinaisons de charge de 8, 15 ou 30 pF, activité de 25 ou 50 %, capacité effective de 50 ou 100 % et émission présente ou absente. La colonne ACK maintient les deux drains actifs.

| Cuivre | Résistance par conducteur à 25 °C | U151 à chaud | SCCB au repos | ACK établi |
|---|---:|---:|---:|---:|
| J | 20 mΩ | 175 mΩ | −2,107 mV | −3,751 mV |
| J | 10 mΩ | 175 mΩ | −0,864 mV | −2,488 mV |
| J | 20 mΩ | 31 mΩ | +0,620 mV | −0,506 mV |
| J | 10 mΩ | 31 mΩ | +1,863 mV | +0,758 mV |
| P | 20 mΩ | 175 mΩ | −0,207 mV | −1,502 mV |
| P | 10 mΩ | 31 mΩ | +3,763 mV | +3,008 mV |

Le scénario à 31 mΩ reprend [H253](../253-interrupteur/README.md) comme hypothèse résistive. Aucun remplacement retenu. À PCLK 24 MHz et XCLK 20 MHz, la meilleure combinaison J à l’acquittement ne conserve que 0,599 mV. PCLK reste à mesurer. La [configuration étudiée côté logiciel](../241-images/README.md) fixe XCLK seulement. Le courant d’horloge tient compte de la fréquence et de la capacité supposée. Les courants vidéo sont moyennés. Les résultats excluent les inductances et la perte de régulation dynamique. La pointe de 100 mA de [H262](../262-pointe/README.md) reste une épreuve distincte.

## Vérification des transitions

[Calcul des cycles](cycles.py) par décomposition modale des neuf condensateurs de H236, entrée linéaire par morceaux et état final égal à l’état initial. La [vérification de pas](Precision.csv) divise par deux le pas sur les configurations de référence à 30 pF et 50 % d’activité. La moyenne du module sur le cas H236 à 24 MHz est recoupée avec sa trace LTspice. Les [128 fronts](Fronts.csv) superposent la réponse aux rampes radio de 5 et 100 ns au minimum de chaque port sur une période. On laisse la phase relative libre pour chaque minimum et chaque sens de transition. Le surcroît maximal sur les six ports est inférieur à 63 µV dans ce modèle RC à AL1 imposé. Les effets inductifs de [H249](../249-couplage-camera/README.md) et les creux amont nécessitent une qualification distincte.

Le [banc LTspice](Transition.cir) fait passer la charge du WROOM de 95 à 355 mA de 500 à 600 ns puis la ramène à 95 mA de 1 100 à 1 200 ns. XCLK démarre à 1 ns, SCCB reste libre et les capacités sont nominales. Le [journal](Transition.txt) et la [comparaison](Verification.csv) donnent moins de 0,265 µV d’écart sur les 30 minima des six ports et cinq intervalles. Cette courte fenêtre commence au point de repos, avant le régime périodique. Elle ne modélise pas la durée réelle du transfert radio.

## Essai à demander avant intégration

Horodater VSYNC, PCLK, activité SCCB et émission réelle, puis relever SYS, AL1, courant cellule et tension différentielle au capteur pendant le transfert d’une image. Vérifier si le capteur continue d’acquérir entre deux demandes et si le réseau émet pendant la lecture. Ne pas couper les rails à chaque image sur la seule base de ce calcul. Qualifier d’abord la reprise et la décharge, la cadence et la température. [AMDEC](AMDEC.csv).

Reproduction sous environnement jetable à priorité basse, sans Blender. Les [mesures CPU](ChargeCPU.csv) et le [journal complémentaire](ChargeCalcul.csv) enregistrent chaque admission.

```bash
python3 cpu.py regimes python3 cycles.py
python3 cpu.py front python3 transition.py
python3 lancer.py
python3 calcul.py radio python3 radio.py
python3 cpu.py separe python3 separe.py
python3 cpu.py confrontation python3 verifier.py
```
