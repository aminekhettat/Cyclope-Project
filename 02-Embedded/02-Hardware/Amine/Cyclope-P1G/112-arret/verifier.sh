set -eu
d=$(mktemp -d)
python3 extraire.py >"$d/in"
g++ -std=c++17 -O3 faces.cpp -o "$d/faces"
"$d/faces" 15 MR_N INH RUN_EN LED_CMD PB CE_N GATE USB500 BQ_ILIM CHG_N PG_N TS COLD VCOMP RET BTN2 BTN3 ESP_EN RESET_ESP IO_RESET_N IO3_PD INT_N BAT_SCL BAT_SDA CMD0 CMD2 OE_N SCCB_EN PWDN CPWDN CSCL SIO_D EANA UART_RX UART_TX <"$d/in" >"$d/candidats"
grep -E ' (MR_N|INH|RUN_EN|LED_CMD|PB|COLD|BTN3|IO3_PD|BAT_SCL|BAT_SDA|CMD0|PWDN|CSCL|EANA) ' "$d/candidats" >"$d/selection"
cmp "$d/selection" ajouts.txt
bash test.sh
python3 liaisons.py
python3 proximite.py
python3 cuivre.py
python3 banc.py
python3 bilan.py >bilan.txt
