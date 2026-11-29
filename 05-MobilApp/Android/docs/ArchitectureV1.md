# Architecture du lot Android et vision — Cyclope GEN 3

Version du 29 novembre 2026. Document de proposition : aucun élément n'est encore implémenté ni mesuré.

## 1. Objectif

Permettre à une personne aveugle de savoir quand traverser à un passage piéton. Une caméra placée sur les lunettes filme la scène ; le téléphone détecte le passage piéton et l'état du feu piéton, puis annonce cet état à voix haute.

## 2. Contraintes

- Le modèle détecte trois classes : passage piéton, feu piéton rouge, feu piéton vert. Un feu piéton n'a pas d'état orange ; les feux destinés aux véhicules doivent être ignorés et ne jamais être pris pour un feu piéton.
- La détection et la voix fonctionnent sur le téléphone, sans connexion internet.
- La caméra envoie 5 à 10 images par seconde.
- La liaison entre la caméra et le téléphone doit être chiffrée (HTTPS). Le firmware actuel utilise HTTP en clair : le passage à HTTPS reste à faire (voir la section 8).
- L'application est utilisable avec TalkBack.
- L'usage visé est un produit : la licence du modèle doit autoriser un usage commercial.

## 3. Vue d'ensemble

La chaîne compte six blocs.

1. Caméra (ESP32-CAM sur les lunettes) : capture des images JPEG et les transmet par Wi-Fi.
2. Transport (téléphone) : reçoit les images, garde la plus récente, surveille la liaison.
3. Vision : un modèle de détection exécuté sur le téléphone avec LiteRT renvoie, pour chaque image, les objets détectés et une confiance pour chaque classe.
4. Décision : transforme les résultats des dernières images en un état unique : rouge, vert, incertain ou connexion perdue.
5. Voix : annonce l'état avec la synthèse vocale locale d'Android.
6. Guidage (extension optionnelle) : aide à se placer face au passage par vibration et bip.

Le Wi-Fi relie directement la caméra et le téléphone, sans accès à internet. Le téléphone conserve sa connexion mobile pour les fonctions qui en ont besoin, comme la navigation.

## 4. Schéma

```mermaid
flowchart LR
    subgraph Lunettes
        CAM["Caméra ESP32-CAM<br/>5 à 10 images/s"]
    end
    subgraph Telephone["Téléphone Android"]
        TR["Transport<br/>image la plus récente"] --> VIS["Vision<br/>détection LiteRT"]
        VIS --> DEC["Décision<br/>rouge, vert, incertain,<br/>connexion perdue"]
        TR -. "liaison interrompue" .-> DEC
        DEC --> VOI["Voix locale<br/>annonce et rappel"]
        VIS -. "extension" .-> GUI["Guidage<br/>vibration et bip"]
    end
    CAM -- "Wi-Fi local chiffré" --> TR
    VOI --> USER((Utilisateur))
    GUI -.-> USER
```

Description du schéma, de gauche à droite : la caméra des lunettes envoie les images par Wi-Fi chiffré au bloc Transport du téléphone. Les images passent dans Vision puis dans Décision, qui commande la Voix ; la Voix parle à l'utilisateur. Si la liaison s'interrompt, Transport le signale directement à Décision. En pointillés, l'extension de guidage part de Vision et agit sur l'utilisateur par vibration et bip, sans passer par l'annonce du feu.

## 5. Transport des images

Quand le téléphone traite les images moins vite que la caméra ne les envoie, une file d'attente accumulerait du retard : l'état annoncé correspondrait à une scène passée. Le bloc Transport ne garde donc que l'image la plus récente et abandonne les autres. Si le téléphone suit le rythme, aucune image n'est perdue.

La liaison est surveillée de deux façons :
- Le heartbeat : un court message envoyé environ chaque seconde par la caméra, même sans image. Son absence signifie que la caméra est éteinte, hors de portée ou bloquée.
- La fraîcheur des images : chaque image porte un numéro de séquence ou une heure. Une image trop ancienne n'est pas utilisée, car une caméra figée peut continuer à émettre des heartbeats.

## 6. Décision : les quatre états

La décision ne repose jamais sur une seule image. Elle utilise la moyenne des confiances calculées sur les K dernières images traitées ; les images elles-mêmes ne sont pas moyennées. Le filtre est asymétrique : se tromper en annonçant vert est dangereux, se tromper en annonçant incertain ne l'est pas. Entrer dans l'état vert est donc lent et exigeant, en sortir est immédiat.

À chaque image, les vérifications se font dans cet ordre : la liaison est-elle active, l'image est-elle récente, quelle couleur est détectée.

Incertain. C'est l'état de démarrage et l'état sûr par défaut. Il s'applique quand aucune couleur n'atteint son seuil, quand l'image est trop ancienne ou quand l'image est inexploitable. Message : « Feu non identifié, restez prudent ».

Rouge. Il s'applique quand la confiance moyenne du rouge sur les K dernières images dépasse le seuil bas. Message : « Feu rouge ».

Vert. Il s'applique seulement si les N dernières images sont toutes classées vert et si la confiance moyenne du vert dépasse le seuil haut. Il cesse dès qu'une seule image est classée rouge au-dessus du seuil bas : l'état passe alors directement à rouge. Message : « Feu vert ».

Connexion perdue. Il s'applique quand ni image ni heartbeat n'arrive pendant le délai fixé. Message : « Connexion perdue ». Au retour de la liaison, l'historique des confiances est effacé et l'état repasse par incertain ; il ne passe jamais directement à vert.

Chaque changement d'état est annoncé aussitôt, puis l'état courant est rappelé toutes les 3 secondes. Ainsi, le silence ne peut jamais être interprété comme un feu vert.

Valeurs de départ, à ajuster par mesure : K = 5 images, N = 3 images, seuil haut 80 %, seuil bas 50 %, rappel toutes les 3 secondes, heartbeat toutes les secondes, liaison perdue après 3 secondes sans message. La confiance renvoyée par le modèle n'est pas une probabilité garantie : les seuils doivent être choisis à partir de mesures sur des images prises du point de vue d'un piéton.

## 7. Extension : guidage de position

Le guidage aiderait l'utilisateur à se placer face au passage et à garder la bonne direction, par vibration pour la position et par bip pour l'orientation. Il est indépendant de l'annonce du feu : s'il échoue, l'annonce continue. Sa faisabilité reste à étudier, car la caméra bouge avec la tête et l'estimation de la position du passage en est plus difficile. Il ne sera développé qu'après validation de la détection des feux.

## 8. Liaison caméra et téléphone

### Pourquoi chiffrer

Avec HTTP en clair, les images et les messages circulent sans protection : tout appareil connecté au même réseau Wi-Fi peut les lire ou les modifier. Le chiffrement apporte trois protections :
- Authenticité : le téléphone vérifie, grâce au certificat, qu'il reçoit bien les images de sa caméra. Sans cette vérification, un appareil tiers pourrait envoyer une fausse image de feu vert, ce qui est l'erreur la plus dangereuse du système.
- Intégrité : une image modifiée en route est détectée et rejetée.
- Confidentialité : les images montrent la rue et des passants ; elles ne doivent pas pouvoir être interceptées, ce qui compte pour un produit soumis au RGPD.

Le mot de passe du Wi-Fi chiffre déjà les échanges entre les appareils, mais il ne protège pas contre un appareil qui connaît ce mot de passe et ne prouve pas l'identité de la caméra. Le chiffrement de bout en bout couvre ce cas. Son coût sur l'ESP32 (calcul, mémoire, latence) reste à mesurer.

### Options comparées

Deux options sont comparées. Toutes deux sont chiffrées.

Option A, serveur HTTPS sur la caméra. C'est l'évolution directe du firmware actuel, qui fournit déjà les images en HTTP. Le téléphone demande les images au module. Points à traiter : installer un certificat sur le module et le faire accepter par le téléphone ; connaître l'adresse IP du module ; prévoir des requêtes supplémentaires pour les boutons, le heartbeat et les commandes envoyées au module.

Option B, connexion TCP chiffrée par TLS, ouverte par la caméra vers le téléphone. Tous les messages passent par une seule connexion dans les deux sens. Chaque message suit le format type (1 octet), longueur (4 octets), contenu, et le contenu commence par un numéro de séquence de 4 octets. Types prévus : image (0x01), bouton (0x02) et heartbeat (0x03), envoyés par la caméra ; accusé de réception (0x10), envoyé par le téléphone. Avantages : le module se connecte à l'adresse du téléphone, sans avoir à être découvert, et une seule liaison suffit pour tous les échanges. Inconvénient : un protocole propre au projet, à écrire et à tester.

L'option B est recommandée pour sa simplicité d'adressage et sa liaison unique. Le choix final se fera sur mesures, sur le matériel réel : nombre d'images reçues par seconde, latence médiane et 95e percentile, charge du processeur de l'ESP32, temps de reconnexion et temps de détection d'une coupure. Le coût du chiffrement sur l'ESP32 concerne les deux options et n'est pas encore mesuré.

## 9. Choix et alternatives écartées

- Traitement sur le téléphone plutôt que sur un serveur distant : fonctionnement sans internet et latence plus faible.
- Image la plus récente plutôt qu'une file d'attente : pas de retard cumulé.
- Filtre asymétrique sur plusieurs images plutôt qu'une décision sur une seule image, ou qu'une moyenne symétrique qui retarderait la sortie de l'état vert.
- Rappel périodique plutôt qu'une annonce unique : le silence reste sans ambiguïté.
- Liaison chiffrée plutôt que HTTP en clair ; UDP écarté à cause des pertes de paquets et de l'absence de détection de coupure.
- Modèle : choix non arrêté. YOLO11 et YOLO26 sont comparés, avec d'autres modèles. Les modèles Ultralytics sont sous licence AGPL-3.0, qui impose une licence commerciale pour un produit ; des modèles sous licence Apache-2.0, comme YOLOX ou RF-DETR, sont aussi à évaluer.

## 10. Points à valider

- Mode Wi-Fi : point d'accès créé par le téléphone, auquel la caméra se connecte.
- Configuration du nom de réseau et du mot de passe sur la caméra, qui n'a pas d'écran.
- Jeu de données : les images d'entraînement disponibles sont prises du point de vue des véhicules ; un jeu vu du trottoir est nécessaire pour l'évaluation.
- Valeurs du filtre (K, N, seuils, délais), à fixer par mesure.
