set -eu
d=$1
sed '245r priorite.inc' ../38-dvp/chemins.cpp >"$d/test.cpp"
sed -i 's/r+\.55/r+.01/g;s/a.name.find("CLK")!=string::npos/(a.name.find("CLK")!=string::npos\&\&(a.name!="PCLK"||Z(q)!=4))/' "$d/test.cpp"
g++ -std=c++20 -O3 "$d/test.cpp" -o "$d/route39"
