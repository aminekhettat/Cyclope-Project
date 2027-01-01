# H213 · Réinitialisation pendant l’enregistrement d’un défaut

**Proposition de banc à arbitrer avant intégration.** Si le stockage conserve uniquement le dernier arrêt normal et que la panne interrompt l’écriture du défaut dès le premier octet, un geste neuf peut encore autoriser un départ. Le [témoin tardif](Sessions.csv) le reproduit. Aucun départ spontané n’a été observé.

## Principe à tester sur cible

Le [modèle](session.hpp) enregistre une session ouverte et exige une relecture concordante avant l’autorisation. Au démarrage, seule une trace de repos valide, un isolement confirmé, une alimentation qualifiée et un nouveau geste H168 peuvent autoriser la suite. Un défaut commande la mise en sécurité avant tout accès au stockage. Une fermeture normale exige un repos confirmé et une absence de défaut. Une session restée ouverte interdit la reprise même si le détail du défaut a été perdu. Ce marqueur ne remplace pas le journal de diagnostic [H52](../52-maintenance/README.md).

Le [test](essais.cpp) simule 179 images de stockage et neuf séquences par image, soit 1 611 essais. Il vérifie un geste neuf, USB seul, appui court, bouton maintenu, USB pendant le geste, ancienne session, lecture impossible, isolement absent et alimentation refusée. Le fichier contient une ligne agrégée par image. Les 16 masques sélectionnent les octets écrits dans un mot de quatre octets. Les autres injections comprennent 96 inversions d’un bit, une mémoire vierge et deux ouvertures non confirmées.

- Aucun départ après un défaut ou un repos non confirmé dans la variante proposée, y compris si aucun octet du défaut n’est écrit.
- Après une fermeture normale, seul le masque complet permet une reprise avec geste neuf. Si l’ouverture a été interrompue sans changer un seul octet, la caméra n’a jamais été autorisée et le repos antérieur reste valide.
- Aucun des huit scénarios sans autorisation complète n’entraîne de départ. Le témoin tardif permet en revanche une reprise sur geste neuf après perte complète de l’écriture de défaut.

## Limites et coût d’usage

Le modèle accepte un mot logique de quatre octets. Il ne valide ni une représentation flash, ni une garantie d’atomicité NVS, ni la récupération d’une version plus ancienne pourtant valide. Deux écritures confirmées sont nécessaires par cycle normal. Les délais, l’usure, l’initialisation en usine et le démarrage avant firmware sont à vérifier. Un débranchement accidentel peut laisser le produit indisponible. Prévoir une récupération accessible sans écran et distincte d’une simple reconnexion USB. Aucune procédure de récupération ni modification de partition n’est appliquée.

Sous jetable.py à priorité basse, utiliser `bash suite.sh`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
