# H241 · Cinq images utiles par seconde

**Le délai logiciel et le bilan thermique sont deux problèmes distincts.** Le banc hôte peut tenir cinq départs par seconde en retranchant le travail effectué du temps d’attente. En revanche, à 35 °C ambiants et avec les courants de travail, aucune des 24 images ne tient le budget de 37,35 °C à 20 Mbit/s utiles. Aucune modification du WROOM, des applications ou de H227.

## Périmètre logiciel vérifié localement

Dans la révision ESP32 `756007d`, fichier `02-Embedded/01-Software/ESP32Cam_Cyclope_III/esp32_s3_ai_camera_vv/esp32_s3_ai_camera_vv.ino`, les lignes 83 à 89 demandent XCLK 20 MHz, JPEG XGA et un seul tampon. Les serveurs HTTP et HTTPS déclarent tous deux /stream (lignes 157, 563 et 572). HTTP envoie directement le tampon caméra ligne 235. HTTPS recadre en 640 × 640 puis réencode à qualité 60 avant l’envoi lignes 480 et 508. Les lignes 244 et 526 ajoutent 200 ms après la transmission. Le calcul à 24 MHz de H236 reste une épreuve électrique distincte.

L’écran MainActivity.kt de VisionLab, révision AndroidVision `65ef4e9`, ligne 82, annonce la caméra du téléphone. La recherche locale de /stream, /capture ou Mjpeg dans les sources Kotlin, Java et Dart a renvoyé le code 1 pour absence de correspondance. Aucun client embarqué en usage réel n’est identifié par ces indices. Vérifier la route choisie sur appareil. Les [24 objets Vision H78](../78-autonomie/images.csv) sont des estimations JPEG sur hôte de 47 758 à 79 130 octets après recadrage. Ils comprennent des planches annotées. Ils ne représentent ni la distribution terrain ni le tampon HTTP.

## Cadence et énergie

Le [test C++](cadence.cpp) rejoue 36 000 trames par série sur l’horloge simulée de [H36](../36-autonomie/cadence.hpp). L’intervalle minimum entre départs est 200 ms. Après dépassement, aucune rafale de rattrapage. Les [30 séries](Cadence.csv) font varier acquisition, traitement et débit utile. Avec 40 ms d’acquisition, 25 ms de traitement et 20 Mbit/s, le délai fixe donne 3,44 images/s, contre 5 avec H36. À 140 ms de traitement, 28 500 échéances sont dépassées et H36 tombe à 4,86 images/s. Le traitement CPU de ces séries est une durée imposée. L’essai exclut les délais de réveil, pertes réseau et contention avec le diagnostic.

Les [7 680 calculs](Images.csv) reprennent la plaque compacte H240, 3,70 V à vide et 140 mΩ, cuivre à 70 °C, sans USB. Chaque cas est une image type répétée pendant deux heures. Le [bilan](Bilan.csv) sépare l’inscription dans 200 ms et le critère thermique à puissance moyenne. Une case thermique vide indique une durée supérieure à la période. Les profils J et P sont des hypothèses dimensionnelles. Les [phases](Phases.csv) 0 à 3 représentent attente, acquisition, crête de 100 µs incluse dans l’envoi et émission. Les phases 1 et 2 conservent le défaut IO H232. La caméra en maintien reprend les hypothèses PWDN de H157. Le mode actif la laisse alimentée et chargée entre trames. La transition PWDN reste à caractériser.

| Hypothèse J, maintien, WROOM à 5 mA en attente | Temps d’émission disponible | Images sous la cible à 20 / 80 Mbit/s |
|---|---:|---:|
| Air à 35 °C, cible 37,35 °C, acquisition 15 ms | 6,108 ms | 0 / 9 sur 24 |
| Même cas avec 40 ms d’acquisition | Aucun | 0 / 0 sur 24 |
| Air à 35 °C, cible 35,56 °C, acquisition 15 ms | Aucun | 0 / 0 sur 24 |

Le [budget de durée](Limites.csv) est optimiste, sans coût de traitement additionnel. Avec 15 ms d’acquisition il resterait 15 270 octets à 20 Mbit/s. Transmettre 79 130 octets en 6,108 ms demanderait 103,64 Mbit/s utiles au courant supposé de 355 mA. Rien ne garantit ce débit. À 2 Mbit/s utiles, même 47 758 octets demandent 191,032 ms de transmission seule. Les 15 ms supplémentaires font dépasser la période. À 25 °C avec acquisition de 40 ms et 20 Mbit/s, les 24 scénarios J en maintien satisfont le calcul thermique à 37,35 °C. La consommation maximale estimée sur deux heures est 251 mAh à tension fixée. Les seuils de batterie H239 et les défauts électriques empêchent toute validation d’autonomie.

## Critère pour les mesures

Avec 15 ms d’acquisition et 5 ms supplémentaires de traitement à 95 mA, la [recherche par pas de 1 mA](Courant.csv) donne, pour le plus gros JPEG et la cible 37,35 °C à 35 °C en J, au plus **59 mA** sur le rail WROOM pendant la transmission à 20 Mbit/s, ou **222 mA** à 80 Mbit/s. La crête de 100 µs est conservée à 355 mA. À 25 ms supplémentaires de traitement, même l’hypothèse basse de 5 mA en émission échoue. Ces bornes servent à écarter des scénarios, sans recommander de consigne radio. Conserver la résolution attendue par YOLO. Mesurer la durée du décodage, du recadrage, de l’encodage et le courant simultané de chaque étape avant de retoucher le PCB.

Reproduction sous jetable.py à priorité basse par `python3 cpu.py courant python3 budget.py` puis `bash suite.sh`. Le [calcul](budget.py) recoupe les courants d’acquisition et de crête H232 et utilise le réseau H240 dont les cinq tables ont été reproduites à l’identique. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
