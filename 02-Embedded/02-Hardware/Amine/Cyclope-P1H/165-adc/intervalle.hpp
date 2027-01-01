#pragma once
#include <cstdint>
namespace cyclope::h165 {
// Contrôle de banc en millivolts après calibration, ATTEN1.
// Aucune autorisation de la caméra dans ce module.
enum class Verdict { inconnu, hors_fenetre, compatible };
struct Mesure {
    int mv;
    int erreur_mv;
    bool qualifiee;
    bool stabilisee;
};
constexpr Verdict amont(Mesure m) {
    if (!m.qualifiee || !m.stabilisee || m.erreur_mv < 0 ||
        m.erreur_mv > 1100 || m.mv < 0 || m.mv > 1100)
        return Verdict::inconnu;
    // Encadrement exact des deux gains à ±0,1 %, sans arrondi favorable.
    constexpr std::int64_t bas = 10000LL * 999;
    constexpr std::int64_t haut = 10000LL * 1001;
    const auto min = (m.mv - m.erreur_mv) * (24900LL * 999 + haut);
    const auto max = (m.mv + m.erreur_mv) * (24900LL * 1001 + bas);
    if (min < 2716 * haut || max > 2884 * bas)
        return Verdict::hors_fenetre;
    return Verdict::compatible;
}
} // namespace cyclope::h165
