# Vérification du pilote OV3660 livré avec les bibliothèques S3

Le [contrôle local](pilote.txt) retrouve une seule occurrence des 796 octets de la table sensor_default_regs de l’objet OV3660 dans l’ELF 16 Mio compilé lors de H71. L’objet et le symbole d’initialisation sont présents. L’image n’a pas été exécutée sur la carte. Ces valeurs ne prouvent pas l’état lu après une éventuelle reconfiguration. La [table publiée par Espressif](https://github.com/espressif/esp32-camera/blob/master/sensors/private_include/ov3660_settings.h) permet de retrouver la fonction des réglages. La trace d’audit utilise les empreintes des fichiers locaux.

|Registre|Valeur dans la table|Conséquence pour H90|
|---|---|---|
|0x3017|0xFF|VSYNC, HREF, PCLK et D9 à D6 en sortie|
|0x3018|0xFF|D5 à D0 en sortie, bits bas à préserver|
|0x302C|0xC3|Force maximale 4×, six bits bas à conserver|

Le profil D9 à D0 est le seul des trois à correspondre aux directions de cette table. Cela ne prouve pas le raccordement des huit signaux de J2. Ne pas autoriser le profil complet avant confirmation du rôle des deux autres broches. Le banc teste explicitement ces trois cas et vérifie que les registres de direction et de force restent inchangés.

**Conséquence pour l’intégrité du signal.** Caractériser d’abord la configuration d’origine, puis comparer 1×, 2×, 3× et 4× à configuration de format et de PLL identique. Pour chaque changement sur banc, sauvegarder la valeur relue après initialisation, ne modifier que les deux bits de poids fort, relire et restaurer la valeur enregistrée après l’essai. La force maximale ne se traduit pas par une impédance connue. Vérifier la réinitialisation du pilote après chaque changement de mode. Mesurer les onze voies et les deux extrémités de la nappe. Retenir la plus faible force satisfaisant les essais H85 et H89.

Pour reproduire, mettre les outils xtensa-esp32s3-elf sur le PATH et lancer `python3 pilote.py BIBLIOTHEQUE_CAMERA.a FIRMWARE.elf`. Le script lit les deux fichiers et travaille dans un répertoire temporaire. Recouper avec les lectures SCCB sur carte au démarrage puis après configuration du mode.
