#pragma once
#include <cstdint>
namespace cyclope {
// Banc uniquement. Exécuter avec un seul propriétaire des commandes GPIO.
// Chaque méthode a une échéance bornée et doit traiter ses propres erreurs.
// Les retours de mesure absents ou périmés doivent être faux.
struct BilanCoupure {
    std::uint32_t erreurs;
    bool fin_confirmee;
};
enum class Ordre : unsigned {
    interdire_capture, finir_trame, repos_sccb, reset_physique_bas,
    inhiber_oe, xclk_bas, pwdn_haut, gpio38_bas, couper_coeur,
    mesurer_coeur, couper_av, mesurer_av, couper_io, mesurer_io, nombre
};
constexpr std::uint32_t bit(Ordre o) {
    return std::uint32_t{1} << static_cast<unsigned>(o);
}
constexpr std::uint32_t panne_initiale = std::uint32_t{1} << 30;
// Aucun chemin ne réactive les rails ou la capture, même lors d'une seconde demande.
// Interdire le redémarrage en amont et conserver le défaut jusqu'au réarmement explicite.
template<class Carte>
BilanCoupure couper_video(Carte& c, bool panne) {
    std::uint32_t erreurs=panne ? panne_initiale : 0;
    auto faire=[&](Ordre ordre) {
        if (!c.appliquer(ordre)) erreurs|=bit(ordre);
    };
    faire(Ordre::interdire_capture);
    if (!erreurs && c.rails_valides()) faire(Ordre::finir_trame);
    else erreurs|=panne_initiale;
    if (!erreurs && c.rails_valides()) faire(Ordre::repos_sccb);
    else erreurs|=panne_initiale;
    // Le défaut force la suite même si le bus ou GPIO12 ne répond plus.
    faire(Ordre::reset_physique_bas);
    faire(Ordre::inhiber_oe);
    faire(Ordre::xclk_bas);
    faire(Ordre::pwdn_haut);
    faire(Ordre::gpio38_bas);
    faire(Ordre::couper_coeur);
    faire(Ordre::mesurer_coeur);
    faire(Ordre::couper_av);
    faire(Ordre::mesurer_av);
    faire(Ordre::couper_io);
    faire(Ordre::mesurer_io);
    return {erreurs,erreurs==0};
}
}
