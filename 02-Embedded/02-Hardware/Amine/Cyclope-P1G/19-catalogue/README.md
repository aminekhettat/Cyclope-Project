# F3 et achats · Vérification du 30 décembre 2026

**Décision d’étude.** Passer de [C840107](https://jlcpcb.com/partdetail/C840107) à [C337496](https://jlcpcb.com/partdetail/C337496) pour U3 de l’interface du lot 12. Les deux désignent le TCA9406 de Texas Instruments. Le premier était signalé indisponible sur sa fiche publique. Après substitution, les **52 références correspondant à 168 positions** ont un code et un MPN identiques aux données structurées JLCPCB et l’indication InStock, y compris [l’ESP32-S3 imposé](https://jlcpcb.com/partdetail/C2913202).

[Inventaire révisé](achats.csv) · [53 vérifications horodatées et liens](catalogue.csv) · [Schéma révisé](Interface.pdf) · [Modèle KiCad](KiCad/Interface.kicad_pro)

Cet inventaire sert au dimensionnement. Les lots ne forment pas encore une carte intégrée. Les quantités en magasin, la disponibilité sur une commande PCBA, les minima et les lots ne sont pas garantis. Multiplier les deux extrêmes de prix publiés par les quantités donne 15,36 à 26,09 USD par ensemble électronique partiel. Les champs lowPrice et highPrice sont parfois inversés, le script prend leur minimum et leur maximum. Les paliers de volume ne sont pas harmonisés. Hors pack, caméra, liaisons, séquenceur manquant, boîtiers, circuits imprimés, assemblage, essais, pertes, taxes et transport. Ce calcul ne valide pas le coût de revient ni le prix public.

## Substitution du boîtier

Le [document TI, brochage et dessin DCT0008A](https://www.ti.com/lit/ds/symlink/tca9406.pdf) conserve l’ordre des huit broches. Le SSOP remplace le VSSOP. Le pas passe de 0,50 à 0,65 mm, les rangées sont espacées de 3,8 mm et les plages mesurent 1,1 × 0,4 mm. Le modèle local reprend ces cotes. La surface de dégagement extraite augmente de 11,08 à 19,28 mm², soit environ 0,5 point de plus dans l’estimation de la carte principale déportée du lot 18 (79,0 %). Replacer et rerouter avant tout assemblage.

Le schéma passe l’ERC et la comparaison de 136 broches. Le DRC de Plages porte sur une empreinte isolée, sans connexion ni carte à produire. [Vérification dimensionnelle](plages.csv). Pour le [bus SCCB](sccb.csv) les 90 cas LTspice ajoutent 0, 2 ou 5 pF au modèle du lot 12. Les 10 kΩ internes sont conservés sans accélération des fronts. Avec les 4,7 kΩ externes retenus, le temps 30–70 % maximal vaut 555 ns et 12 essais sur 30 dépassent le filtre exploratoire de 300 ns. Avec 2,2 kΩ, 6 dépassent encore ce filtre et le courant total du modèle atteint 3,33 mA. Mesurer à fréquence basse au démarrage puis vérifier les limites SCCB du module, la capacité et les niveaux bas en conditions réelles. Le supplément de capacité est une hypothèse de routage.

## Reproduction

Dans ce dossier, lancer python3 extraire.py avec un chemin de cache neuf en argument puis python3 verifier.py avec le même chemin. La disponibilité provient du champ Product.offers.availability et la date de la lecture locale. Utiliser python3 substitution.py, LTspice sur sccb19.cir, python3 empreinte.py et kicad-cli pcb drc --exit-code-violations -o drc.rpt KiCad/Plages.kicad_pcb. Les données commerciales peuvent changer.
