# 101 · Vérifier le retour du verrou après réarmement


**Résultat** — De 3,55 à 5,99 s, aucune des 80 simulations ne réactive RUN. EN reste sous 0,58 mV aux points enregistrés. Les 16 témoins de mise en marche avant défaut réussissent. Après la panne, le nouvel appui réussit dans 8 cas sur 8 après suppression du défaut avec EN ≥ 2,23 V et reste sans effet dans les 8 cas persistants. Cette fenêtre commence après les premières excursions USB. Les impulsions brèves, la tension physique de V33 et le comportement de la caméra restent à mesurer. Les risques IN55 à IN57 restent ouverts.
## Montage de caractérisation

Sur émulateur exclusivement, intercaler la [carte du lot 100](../100-rearmement/README.md) dans le fil 1 du [couple de cartes du lot 90](../90-fronts/README.md). La carte principale garde son propre SYS, notamment pour le rappel de l’inhibition et pour U3. Le verrou reçoit la tension commutée. Les deux réseaux SYS doivent donc rester distincts sur le banc.

|Carte principale P|Coupon C|Verrou V|
|---|---|---|
|J4.1 SYS|J1 entrée → J3 sortie|J1.1 SYS local|
|J4.2 GND|J2 commun|J1.2 GND|
|J4.3 à J4.6|Aucune connexion|J1.3 à J1.6 dans l’ordre MR_N, PB, EN, INH|

[Contrôle indépendant](controle.txt) sur les trois PCB relus par pcbnew. Chaque carte conserve son propre ERC et son DRC avec contrôle de parité. Vérifier hors tension l’absence de contournement du coupon avant tout essai. Les longueurs et les parasites du prolongateur restent à mesurer.

## Méthode de simulation

Les 16 profils du lot 100 retiennent la séquence normale et la fuite de 100 Ω. Le script extrait la tension locale depuis le fichier brut, avec une erreur de réduction inférieure à 1 mV aux échantillons avant arrondi. Il insère 3,5 s de fonctionnement juste avant la panne pour laisser le temps de manœuvrer le bouton. Les profils sont imposés au modèle logique du lot 96 associé au récepteur du lot 90. Le courant du verrou ne rétroagit donc pas sur le coupon. La charge équivalente associée aux gestes 1 et 3 est permanente dans les profils sous charge. Le geste 2 utilise un profil au repos au moment de la panne.

Le contrôle des noms de nœuds empêche de confondre DR du réseau D1 avec le drain de Q2. Le premier assemblage des modèles échouait au témoin de marche à cause de cette collision. Les journaux retenus correspondent au modèle corrigé.

- 0 laisse le bouton au repos. 1 maintient le bouton dès la mise sous tension.
- 2 allume avant la panne par un appui de 1 à 2,8 s. 3 maintient le bouton de 3,4 à 5,6 s à travers la coupure.
- 4 applique un nouvel appui de 6 à 7,8 s après la reprise.
- Chaque combinaison croise deux coins logiques, quatre profils de tension et deux états du défaut. Les excursions USB commencent à 3,53 s. À 4 s le modèle applique 5 V à la capacité parasite côté EN sans imposer une nouvelle variation de SYS. V33 est un indicateur idéal de dépassement de 1 V à l’entrée EN.

## Reproduction

Lancer `bash cartes.sh` avec KiCad 9 puis `python3 banc.py`. Les [profils](profils.inc) sont fournis, leur régénération optionnelle se fait avec `python3 extraire.py chemin/service100.raw` et NumPy. Simuler [retour101.cir](retour101.cir) avec LTspice 26.2.1 en mode batch puis lancer `python3 bilan.py`. Voir les [mesures](retour101.csv) et la [synthèse](bilan.txt).
