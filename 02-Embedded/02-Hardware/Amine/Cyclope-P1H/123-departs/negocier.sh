set -eu
v="$TMPDIR/h123"
export ORDER='USB5 VBUS VSYS GND BAT V33 AVDD'
export VIDEO='VSYNC HREF PCLK MCLK MCLK_ESP'
mkdir -p "$v/neg"
g++ -std=c++20 -O3 route.cpp -o "$v/neg/router"
(cd "$v/neg";./router 7 < ../video 2>journal;tail -9 journal)
