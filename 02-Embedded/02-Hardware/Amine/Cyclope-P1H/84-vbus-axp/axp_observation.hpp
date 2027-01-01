#pragma once
#include <stdint.h>

// Pure decoder for the ESP32-S3. Caller owns the timestamp and the raw record.
// No I2C, acknowledgements, state restoration, power or charging commands.
namespace cyclope {
struct Snapshot {
    uint8_t r00, r01, r15, r16, r18, r20, r21, r30, r38, r39;
    uint8_t r48, r49, r4a, r50, r62, r63, r64, r67;
    bool complete, stable, adc_fresh;
};
enum class Indication : uint8_t {
    Unknown, NoValidSource, NoPack, NotCharging, Charging, Terminated, CheckFault
};
struct Observation {
    Indication indication;
    uint16_t vbus_raw, vindpm_mv, iinlim_ma;
    bool current_limit, thermal_limit, voltage_limit, termination_enabled;
    bool vbus_poweron, vbus_poweroff, adc_usable, profile_alert;
    uint8_t irq_usb, irq_charge;
};
inline Observation observe(const Snapshot& s) {
    Observation o{};
    if (!s.complete) return o;
    o.vbus_poweron = (s.r20 & 4u) != 0;
    o.vbus_poweroff = (s.r21 & 16u) != 0;
    o.irq_usb = s.r49 & 0xc0u;
    o.irq_charge = s.r4a & 0x18u;
    o.vbus_raw = uint16_t(((s.r38 & 0x3fu) << 8) | s.r39);
    o.vindpm_mv = uint16_t(3880u + 80u * (s.r15 & 15u));
    constexpr uint16_t limits[] = {100,500,900,1000,1500,2000,0,0};
    o.iinlim_ma = limits[s.r16 & 7u]; // 0 signals an invalid code.
    o.termination_enabled = (s.r63 & 16u) != 0;
    const unsigned cc = s.r62 & 31u, term = s.r63 & 15u;
    // Screening for the proposed 4.2 V pack. Clear flags do not certify its profile.
    o.profile_alert = !o.iinlim_ma || (s.r50 & 16u) || !(s.r50 & 12u) ||
        !(s.r30 & 2u) || (cc <= 8u && term >= cc) ||
        (s.r64 & 7u) != 3 || cc < 4 || cc > 16 || !o.termination_enabled ||
        term == 0 || term > 8 || (s.r67 & 0x44u) != 0x44u;
    if (!s.stable) return o;
    o.adc_usable = (s.r30 & 4u) && s.adc_fresh && !(s.r38 & 0xc0u) &&
                   o.vbus_raw <= 8191u;
    o.current_limit = s.r00 & 1u;
    o.thermal_limit = s.r00 & 2u;
    o.voltage_limit = s.r01 & 8u;
    const unsigned direction = (s.r01 >> 5) & 3u, phase = s.r01 & 7u;
    const bool pack = s.r00 & 8u, source = s.r00 & 32u;
    // A pending alarm requires review. It does not prove a continuing fault.
    if ((s.r48 & 0x2fu) || (s.r4a & 0xc7u) || o.profile_alert) {
        o.indication = Indication::CheckFault;
    } else if (direction == 3 || phase > 5) {
        return o;
    } else if (!source || !pack) {
        if (direction != 1 && phase == 5)
            o.indication = !source ? Indication::NoValidSource : Indication::NoPack;
    } else if (phase == 5 && direction != 1) {
        o.indication = Indication::NotCharging;
    } else if ((s.r18 & 2u) && phase <= 3 && direction == 1) {
        o.indication = Indication::Charging;
    } else if ((s.r18 & 2u) && phase == 4 && direction == 0 &&
               !o.current_limit && !o.thermal_limit && !o.voltage_limit) {
        o.indication = Indication::Terminated;
    }
    return o;
}
}
