# H48 · Contrat de veille et de démarrage

La veille profonde devient l’état utilisateur éteint. Un réveil technique bref est autorisé pour établir la cause et rendre la main au bloc RTC. Aucune session caméra, radio, annonce utilisateur ou activation volontaire du produit n’est autorisée tant qu’un nouvel appui long n’a pas été accepté. Une recharge demeure autonome même si l’ESP est bloqué ou vierge.

|Événement|Comportement à réaliser|Vérification|
|---|---|---|
|Insertion batterie, défaut, réinitialisation ou état persistant incohérent|État utilisateur éteint. Inhibitions matérielles immédiates. Ne jamais restaurer ON depuis la mémoire seule.|Observer V33, CHIP_PU, EN caméra, MCLK, radio et courant au premier branchement.|
|Insertion et retrait USB|Maintenir la charge indépendante. Ne pas configurer VBUS comme source de réveil volontaire. Si redémarrage électrique, exécuter le minimum puis dormir.|Répéter après chaque type d’arrêt, avec et sans batterie. Conserver les protections TVS, eFuse, ESD, limitation et autorisation USB.|
|Touche maintenue au repos ou après défaut|Exiger d’abord un relâchement stable. Si la touche reste enfoncée, armer le réveil sur le niveau de relâchement pour éviter une boucle.|Rebonds, contact bloqué, creux batterie, reset pendant pression.|
|Nouveau geste volontaire|Proposition de 2 s de maintien vérifié sur RTC et réveil court de qualification, puis alimentation progressive. Un seul geste par relâchement.|Mesurer délais, courant et réponse si touche relâchée avant terme.|
|Arrêt utilisateur|Prévenir l’application, couper les signaux et rails de la caméra dans l’ordre, restaurer CHGLED autonome, désactiver la radio et les ponts ADC puis dormir.|Mesurer délai et charge résiduelle avec et sans VBUS.|
|Appui prolongé malgré firmware figé|Maintenir une coupure indépendante. Vérifier PWRON et le profil AXP du lot. Si SYS reste haut après cet ordre, il faut interrompre matériellement EN du TPS63802 ou réinitialiser de manière sûre.|Aucun nouveau départ fonctionnel sur bouton coincé ou retour USB.|
|Mode programmation|Accès volontaire à BOOT et CHIP_PU, avec voies caméra inactives par défaut.|Flasher une carte vierge et vérifier le débogage.|

Les [GPIO RTC du S3](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/sleep_modes.html) sont 0 à 21. GPIO44 ne convient pas à ce réveil. Examiner un échange du bouton principal avec la fonction de GPIO1 ou 2, en conservant les trois touches et en vérifiant UART et strapping. Ne pas relier directement PWRON polarisé par VINT à l’ESP sans validation des domaines. Les trois mesures ADC1 demandées n’ont toujours pas d’allocation démontrée. Les ponts de H14 doivent rester isolés hors tension. La surveillance amont de DVDD doit être complétée par un contrôle du cœur en aval de U153.

Conserver les quatre commandes caméra en drain ouvert, rappels vers DOVDD commuté, MCLK tamponné et inhibé au repos. Les onze retours DVP restent conditionnels suivant H16. Au démarrage, maintenir PWDN haut, RESETB bas. Stabiliser DOVDD puis AVDD puis DVDD, attendre au moins 5 ms après stabilité du cœur, respecter ensuite les temporisations de H14 pour PWDN, RESETB, XVCLK et SCCB. Revenir à l’arrêt avec horloge coupée et reset actif avant suppression du cœur, puis AVDD et DOVDD. Les essais électriques H48 utilisent une séquence de banc accélérée sans accès SCCB.
