# Justification des repères de la P1E

Les codes catalogue ne garantissent pas la disponibilité. Les fonctions sont déduites du câblage et des valeurs. Les composants projetés figurent dans le chapitre architecture.

## B1 – Entrée USB-C

- C36, 220n 25V sur GND, USB5. Découpler localement l’amont avec une capacité limitée à l’insertion. Essais V1 V5 V9.

- C37, 3n3 C0G sur DVDT, GND. Régler la rampe de U2 pour limiter le courant de charge des capacités aval. Essais V1 V5 V9.

- C4, 10u sur GND, VBUS. Stabiliser VBUS après protection à l’entrée du chargeur. Essais V1 V5 V9.

- D1, TPD1E05U06DPYR sur GND, USB_DP. Dériver les décharges sur la paire USB avec faible capacité. Essais V1 V5 V9.

- D2, TPD1E05U06DPYR sur GND, USB_DM. Dériver les décharges sur la paire USB avec faible capacité. Essais V1 V5 V9.

- D3, TPD1E10B06DPYR sur CC1, GND. Protéger séparément les deux contacts de configuration réversibles. Essais V1 V5 V9.

- D4, TPD1E10B06DPYR sur CC2, GND. Protéger séparément les deux contacts de configuration réversibles. Essais V1 V5 V9.

- D5, TPD1E10B06DPYR sur GND, USB5. Écrêter les impulsions sur le 5 V avant U2, vérifier dissipation en défaut permanent. Essais V1 V5 V9.

- J1, TYPE-C-31-M-12 sur CC1, CC2, GND, USB5, USB_DM, USB_DP. Recevoir énergie et données dans les deux orientations du câble. Essais V1 V5 V9.

- R1, 5k1 sur CC1, GND. Signaler le rôle de consommateur sur chaque orientation, sans mesure du courant autorisé. Essais V1 V5 V9.

- R16, 10k 0.1% sur GND, UV. Établir le seuil de sous-tension par le pont UV. R2 — Seuil UV descendant de 3,747 à 3,903 V avec R4. R2 — Seuil UV descendant de 3,747 à 3,903 V avec R4. R2 — Seuil UV descendant de 3,747 à 3,903 V avec R4. R2 — Seuil UV descendant de 3,747 à 3,903 V avec R4. Essais V1 V5 V9.

- R17, 34k8 0.1% sur OV, USB5. Établir le seuil haut du pont OV, nominal 5,376 V à vérifier aux tolérances. R2 — Seuil OV montant de 5,288 à 5,491 V avec R18. R2 — Seuil OV montant de 5,288 à 5,491 V avec R18. R2 — Seuil OV montant de 5,288 à 5,491 V avec R18. R2 — Seuil OV montant de 5,288 à 5,491 V avec R18. Essais V1 V5 V9.

- R18, 10k 0.1% sur GND, OV. Établir le seuil haut du pont OV, nominal 5,376 V à vérifier aux tolérances. R2 — Retour OV entre 4,810 et 5,011 V avec R17. R2 — Retour OV entre 4,810 et 5,011 V avec R17. R2 — Retour OV entre 4,810 et 5,011 V avec R17. R2 — Retour OV entre 4,810 et 5,011 V avec R17. Essais V1 V5 V9.

- R2, 5k1 sur CC2, GND. Signaler le rôle de consommateur sur chaque orientation, sans mesure du courant autorisé. Essais V1 V5 V9.

- R3, 2k55 1% sur GND, ILIM. Fixer le seuil nominal de disjonction à environ 1,307 A. Essais V1 V5 V9.

- R4, 24k9 0.1% sur USB5, UV. Établir le seuil de sous-tension par le pont UV. R2 — Seuil UV montant de 4,120 à 4,277 V avec R16. R2 — Seuil UV montant de 4,120 à 4,277 V avec R16. R2 — Seuil UV montant de 4,120 à 4,277 V avec R16. R2 — Seuil UV montant de 4,120 à 4,277 V avec R16. Essais V1 V5 V9.

- U2, TPS259474LRPWR sur DVDT, GND, ILIM, OV, USB5, UV, VBUS. Isoler le port sur défaut et maîtriser la mise sous tension, sans protéger le trajet batterie. R2 — Séparer retour OVLO et défaut verrouillé nécessitant réarmement. R2 — Séparer retour OVLO et défaut verrouillé nécessitant réarmement. R2 — Séparer retour OVLO et défaut verrouillé nécessitant réarmement. R2 — Séparer retour OVLO et défaut verrouillé nécessitant réarmement. Essais V1 V5 V9.

## B2 – Charge et distribution

- C1, 1u sur BAT, GND. Découpler la broche batterie du gestionnaire. Essais V1 V5 V7.

- C2, 22u sur GND, VSYS. Partager la réserve d’énergie de VSYS pendant les transferts de source. Essais V1 V5 V7.

- C20, 100n sur GND, VSYS. Dériver les fronts rapides sur VSYS près du gestionnaire. Essais V1 V5 V7.

- C25, 1u 6V3 min sur GND, VREF. Stabiliser la référence analogique de U1. Essais V1 V5 V7.

- C26, 2u2 sur GND, VMID. Découpler VMID, confirmer capacité et câblage selon mode de charge. Essais V1 V5 V7.

- C27, 1u sur GND, VRTC. Stabiliser le domaine RTC maintenu en veille. Essais V1 V5 V7.

- C3, 22u sur GND, VSYS. Partager la réserve d’énergie de VSYS pendant les transferts de source. Essais V1 V5 V7.

- C30, 10u sur GND, VSYS. Répartir le découplage des entrées alimentées par VSYS, vérifier utilité et implantation de chaque capacité après choix des voies. Essais V1 V5 V7.

- C31, 10u sur GND, VSYS. Répartir le découplage des entrées alimentées par VSYS, vérifier utilité et implantation de chaque capacité après choix des voies. Essais V1 V5 V7.

- C32, 10u sur GND, VSYS. Répartir le découplage des entrées alimentées par VSYS, vérifier utilité et implantation de chaque capacité après choix des voies. Essais V1 V5 V7.

- C33, 10u sur GND, VSYS. Répartir le découplage des entrées alimentées par VSYS, vérifier utilité et implantation de chaque capacité après choix des voies. Essais V1 V5 V7.

- C34, 10u sur GND, VSYS. Répartir le découplage des entrées alimentées par VSYS, vérifier utilité et implantation de chaque capacité après choix des voies. Essais V1 V5 V7.

- C35, 10u sur GND, VSYS. Répartir le découplage des entrées alimentées par VSYS, vérifier utilité et implantation de chaque capacité après choix des voies. Essais V1 V5 V7.

- J3, B3B-PH-SM4-TB(LF)(SN) sur BAT, GND, TS. Raccorder sans soudure le pack, sa sonde et la masse. Essais V1 V5 V7.

- U1, AXP2101 sur BAT, GND, IRQ, PWRON, SCK, SDA, TS, V15, V28, VBUS, VIO, VLOGIC, VMID, VREF, VRTC, VSYS. Arbitrer USB et batterie, gérer charge et mesure, fournir les domaines régulés. Essais V1 V5 V7.

## B3 – Autorisation et extinction

- C28, 2u2 sur GND, VLOGIC. Stabiliser ALDO4, réévaluer si la voie est supprimée. Essais V2 V7 V8.

- D6, TPD1E10B06DPYR sur GND, PWRON. Dériver les décharges du bouton de marche. Essais V2 V7 V8.

- R5, 100k sur GND, VLOGIC. Rappeler VLOGIC à zéro, réaffectation à EN à étudier après séparation de ALDO4. Essais V2 V7 V8.

- R6, 4k7 sur IRQ, VLOGIC. Tirer IRQ au niveau haut, revoir la source de rappel et le raccordement à U4. Essais V2 V7 V8.

- SW1, KMR232NGULCLFS sur GND, PWRON. Transmettre la demande mécanique à PWRON, ajouter une prise en compte autonome par le verrou. Essais V2 V7 V8.

## B4 – Conversion et reset

- C10, 22u sur GND, V33. Réduire le creux pendant une rafale, vérifier la capacité sous polarisation et la stabilité. Essais V2 V7.

- C11, 22u sur GND, V33. Réduire le creux pendant une rafale, vérifier la capacité sous polarisation et la stabilité. Essais V2 V7.

- C12, 1u sur ESP_EN, GND. Retarder le relâchement du reset, intégrer la condition PG et une décharge rapide. Essais V2 V7.

- C5, 10u sur GND, VSYS. Fournir le courant pulsé d’entrée du convertisseur. Essais V2 V7.

- C6, 10u sur GND, VSYS. Fournir le courant pulsé d’entrée du convertisseur. Essais V2 V7.

- C7, 100n sur GND, VSYS. Réduire la boucle haute fréquence à l’entrée. Essais V2 V7.

- C8, 100n sur GND, V33. Absorber les composantes rapides en sortie. Essais V2 V7.

- C9, 22u sur GND, V33. Réduire le creux pendant une rafale, vérifier la capacité sous polarisation et la stabilité. Essais V2 V7.

- L1, 470n DFE201610P à qualifier sur LX1, LX2. Stocker et transférer l’énergie de commutation, vérifier saturation à chaud et résistance série. Essais V2 V7.

- R10, 91k 0.1% sur FB, GND. Fixer le retour de régulation à environ 3,31 V, vérifier la précision cumulée. R2 — Vérifier la marge de sortie en PWM de 3,193 à 3,424 V avec R9. R2 — Vérifier la marge de sortie en PWM de 3,193 à 3,424 V avec R9. R2 — Vérifier la marge de sortie en PWM de 3,193 à 3,424 V avec R9. R2 — Vérifier la marge de sortie en PWM de 3,193 à 3,424 V avec R9. Essais V2 V7.

- R11, 100k sur PG, V33. Tirer la sortie PG à drain ouvert, valeur à revoir avec la temporisation. Essais V2 V7.

- R14, 10k sur ESP_EN, V33. Retarder le relâchement du reset, intégrer la condition PG et une décharge rapide. Essais V2 V7.

- R9, 511k 1% sur FB, V33. Fixer le retour de régulation à environ 3,31 V, vérifier la précision cumulée. Essais V2 V7.

- U3, TPS63802DLAR sur FB, GND, LX1, LX2, PG, V33, VLOGIC, VSYS. Réguler à 3,3 V malgré le franchissement de cette tension par VSYS. Essais V2 V7.

## B5 – Alimentation et interface caméra

- C14, 2u2 sur GND, V15. Stabiliser chaque sortie caméra sous échelon de charge, répartir entre régulateur et interrupteur. Essais V3 V6 V7.

- C16, 2u2 sur GND, V28. Stabiliser chaque sortie caméra sous échelon de charge, répartir entre régulateur et interrupteur. Essais V3 V6 V7.

- C17, 100n sur GND, V28. Fermer localement le trajet haute fréquence de chaque domaine caméra. Essais V3 V6 V7.

- C18, 100n sur GND, V15. Fermer localement le trajet haute fréquence de chaque domaine caméra. Essais V3 V6 V7.

- C19, 100n sur GND, VIO. Fermer localement le trajet haute fréquence de chaque domaine caméra. Essais V3 V6 V7.

- C29, 2u2 sur GND, VIO. Stabiliser chaque sortie caméra sous échelon de charge, répartir entre régulateur et interrupteur. Essais V3 V6 V7.

- J2, DCM3M120M7 • côté nappe sur D0, D1, D2, D3, D4, D5, D6, D7, GND, HREF, MCLK, PCLK, PWDN, RESET, SIO_C, SIO_D, V15, V28, VIO, VSYNC. Recevoir les 24 contacts de la nappe, vérifier face active, verrouillage et contact 1. Essais V3 V6 V7.

- R24, 4k7 sur SIO_C, VIO. Rappeler les lignes SCCB vers le domaine caméra pour éviter une injection depuis V33. Essais V3 V6 V7.

- R25, 4k7 sur SIO_D, VIO. Rappeler les lignes SCCB vers le domaine caméra pour éviter une injection depuis V33. Essais V3 V6 V7.

- R32, 0R sur MCLK, MCLK_ESP. Permettre isolation en diagnostic et adaptation série de l’horloge ou du reset, aucune translation à zéro ohm. Essais V3 V6 V7.

- R33, 0R sur RESET, RESET_ESP. Permettre isolation en diagnostic et adaptation série de l’horloge ou du reset, aucune translation à zéro ohm. Essais V3 V6 V7.

## B6 – Calcul, radio et données

- C21, 10u sur GND, V33. Soutenir localement le module pendant les pointes radio et les fronts rapides. Essais V3 V4 V9.

- C22, 100n sur GND, V33. Soutenir localement le module pendant les pointes radio et les fronts rapides. Essais V3 V4 V9.

- R12, 2k2 sur SDA, V33. Rappeler le bus de U1 à 3,3 V, vérifier niveaux et injection hors tension. Essais V3 V4 V9.

- R13, 2k2 sur SCK, V33. Rappeler le bus de U1 à 3,3 V, vérifier niveaux et injection hors tension. Essais V3 V4 V9.

- R15, 10k sur BOOT, V33. Maintenir le démarrage normal et permettre la récupération via BOOT. Essais V3 V4 V9.

- R19, 22 sur DP, USB_DP. Amortir les fronts USB et préserver la symétrie des deux lignes. Essais V3 V4 V9.

- R20, 22 sur DM, USB_DM. Amortir les fronts USB et préserver la symétrie des deux lignes. Essais V3 V4 V9.

- R26, 10k sur GND, IO3_PD. Définir l’état au reset, vérifier les broches de configuration et la tension mémoire avant montage. Essais V3 V4 V9.

- R27, 10k sur GND, IO46_PD. Définir l’état au reset, vérifier les broches de configuration et la tension mémoire avant montage. Essais V3 V4 V9.

- R28, 10k sur GND, IO45_PD. Définir l’état au reset, vérifier les broches de configuration et la tension mémoire avant montage. Essais V3 V4 V9.

- R29, 10k sur GND, IO39_PD. Éviter des entrées flottantes, revoir en cas de réaffectation GPIO ou diagnostic. Essais V3 V4 V9.

- R30, 10k sur GND, IO41_PD. Éviter des entrées flottantes, revoir en cas de réaffectation GPIO ou diagnostic. Essais V3 V4 V9.

- R31, 10k sur GND, IO42_PD. Éviter des entrées flottantes, revoir en cas de réaffectation GPIO ou diagnostic. Essais V3 V4 V9.

- U4, ESP32-S3-WROOM-1-N16R8 sur BOOT, BTN2, BTN3, D0, D1, D2, D3, D4, D5, D6, D7, DM, DP, ESP_EN, GND, HREF, IO39_PD, IO3_PD, IO41_PD, IO42_PD, IO45_PD, IO46_PD, LED_CMD, MCLK_ESP, PCLK, PG, PWDN, RESET_ESP, SCK, SDA, SIO_C, SIO_D, UART_RX, UART_TX, V33, VSYNC. Acquérir, horodater, transmettre, gérer les modes et l’USB après démarrage. Essais V3 V4 V9.

## B7 – Commandes et signalisation

- D7, TPD1E10B06DPYR sur BTN2, GND. Évacuer les décharges des boutons secondaires. Essais V8.

- D8, TPD1E10B06DPYR sur BTN3, GND. Évacuer les décharges des boutons secondaires. Essais V8.

- D9, Ambre 0603 sur GND, LED_A. Indiquer visuellement l’état et l’acquisition sans éblouir la caméra. Essais V8.

- R21, 10k sur BTN2, V33. Garantir un repos haut pour chaque bouton secondaire. Essais V8.

- R22, 10k sur BTN3, V33. Garantir un repos haut pour chaque bouton secondaire. Essais V8.

- R23, 1k5 sur LED_A, LED_CMD. Limiter le courant du témoin et ajuster sa luminosité. Essais V8.

- SW2, KMR232NGULCLFS sur BTN2, GND. Déclencher les deux commandes secondaires avec retour mécanique. Essais V8.

- SW3, KMR232NGULCLFS sur BTN3, GND. Déclencher les deux commandes secondaires avec retour mécanique. Essais V8.

## B8 – Intégration et thermique

Éléments mécaniques et thermiques hors nomenclature implantée.

## B9 – Essai et assemblage

- TP1, UART_RX sur UART_RX. Accès de banc à UART_RX pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP10, USB5 sur USB5. Accès de banc à USB5 pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP11, VBUS sur VBUS. Accès de banc à VBUS pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP12, BAT sur BAT. Accès de banc à BAT pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP13, VSYS sur VSYS. Accès de banc à VSYS pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP14, VIO sur VIO. Accès de banc à VIO pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP15, V28 sur V28. Accès de banc à V28 pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP16, V15 sur V15. Accès de banc à V15 pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP17, GND sur GND. Accès de banc à GND pour référence de mesure. Essais V9.

- TP18, SDA sur SDA. Accès de banc à SDA pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP19, SCK sur SCK. Accès de banc à SCK pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP2, UART_TX sur UART_TX. Accès de banc à UART_TX pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP20, IRQ sur IRQ. Accès de banc à IRQ pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP21, LED_CMD sur LED_CMD. Accès de banc à LED_CMD pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP3, BOOT sur BOOT. Accès de banc à BOOT pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP4, ESP_EN sur ESP_EN. Accès de banc à ESP_EN pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP5, V33 sur V33. Accès de banc à V33 pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP6, GND sur GND. Accès de banc à GND pour référence de mesure. Essais V9.

- TP7, PWRON sur PWRON. Accès de banc à PWRON pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP8, BTN2 sur BTN2. Accès de banc à BTN2 pour observer le signal sans sonder les broches du circuit. Essais V9.

- TP9, BTN3 sur BTN3. Accès de banc à BTN3 pour observer le signal sans sonder les broches du circuit. Essais V9.
