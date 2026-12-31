# H66 · Interface d’essai entre alimentation et firmware

## États à distinguer

| Événement | Action exigée | Limite de la proposition |
|---|---|---|
| Câble absent | Chemin USB inhibé, aucun retour de batterie sur la prise | Temps de blocage inverse et fuites à mesurer |
| USB par défaut, avant configuration ou carte vierge | Inhibition de la charge, énumération ROM possible sous énergie disponible et conforme | Le pack peut alimenter l’ESP. Sans énergie disponible, l’amorçage PC reste ouvert |
| Source Type-C avec annonce 1,5 A ou 3 A | Autoriser la charge autonome après validité de l’attachement et des rails | Le budget H66 bride le courant à moins de 500 mA dans le modèle établi |
| PC configuré | Lire le droit réellement obtenu et le descripteur utilisé avant toute permission | Aucune commande PC implantée. Un simple accord de configuration ne prouve pas un budget de 500 mA |
| Diminution de l’annonce, perte, reset du bus ou suspension applicable | Retirer sans délai la permission concernée et repartir de zéro à chaque session USB | Mesurer le délai depuis CC ou le bus jusqu’au courant au connecteur |
| Batterie pleine ou CTN hors intervalle | Terminer ou suspendre la charge avec le profil pack validé | La présence de VBUS ne commande pas directement une indication de charge réelle |
| Défaut ou protection déclenchée | Inhiber acquisition et radio, mémoriser le diagnostic lorsque l’énergie le permet | Ne jamais transformer un retour de VBUS en ordre de marche |

L’autorisation de charge USB et l’autorisation d’usage restent indépendants. Une reprise de charge après branchement est attendue. Une reprise de session caméra exige le geste B1 valide défini par H49. Le bref démarrage technique accepté pour la veille profonde doit garder la caméra inhibée. Une carte vierge ne peut exécuter aucune politique applicative.

## Mesures de réception

1. Sur le gabarit de test, identifier chaque source, câble, orientation, profil du PMIC, état de la cellule, version de ROM, version de firmware et état d’énumération. Vérifier la détection CC et le sens des lignes de données avant alimentation de la caméra.
2. Capturer simultanément le courant total du connecteur, TP10 côté prise, sortie de U2, autorisation brute et filtrée, TP11 côté AXP, TP13 SYS et TP5 V33. Vérifier les noms du plan H53 avant édition. Prévoir un point supplémentaire sur la sortie intermédiaire de U2 si elle devient distincte de TP11. Les noms de signaux restent dans le dossier, seuls les repères sont imprimés.
3. Vérifier démarrage, arrêt, reconnexion, retour après défaut et abaissement du courant annoncé, avec ESP absent, vierge, bloqué et en veille. Refaire le test sous appels radio et avec CTN de chaque côté des limites. Comparer l’énergie dissipée au budget thermique du boîtier.
4. Enregistrer D+ et D− avec un analyseur USB et mesurer la configuration et le courant effectivement accordé. Qualifier les cas sans annonce renforcée et les adaptateurs de charge séparément. Ne pas solliciter la batterie réelle pour un essai destructif.
5. Les simulations H66 n’établissent ni conformité USB, ni qualification ESD IEC, ni preuve de résistance à une tension forcée. La validation de la voie ESD et de l’appel initial de C36 reste distincte.
