set -eu
python3 verifier.py ../90-fronts/KiCad/Protege.kicad_pcb ../21-humidite/KiCad/Limite/Touches.kicad_pcb ../67-plages/Sonde/KiCad/Sonde.kicad_pcb
for p in ../107-retour-esd/KiCad/Retour/Principal.kicad_pcb ../9{1-uvlo,2-limiteur,6-depart}/KiCad/Marge/Principal.kicad_pcb;do
 if python3 verifier.py "$p";then exit 1;else test $? = 1;fi
done
python3 - <<'PY'
from verifier import format_us,statut
for n in ('0402','0603','0805','1206','0201','01005','1210','2010','2512'):
 assert format_us('C_'+n+'_0603Metric')==n
 assert (statut(n)=='admis')==(n in ('0402','0603','0805','1206'))
assert format_us('XL-0201UBC')=='0201'
assert format_us('R0402_WDI')=='0402'
assert not format_us('DFE201610P_B')
PY
