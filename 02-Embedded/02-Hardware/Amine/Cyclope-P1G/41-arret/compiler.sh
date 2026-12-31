set -eu
d=$1
sed '245r ../39-commandes/priorite.inc' ../38-dvp/chemins.cpp >"$d/test.cpp"
sed -i 's/r+\.55/r+.01/g;s/a.name.find("CLK")!=string::npos/(a.name.find("CLK")!=string::npos\&\&(a.name!="PCLK"||Z(q)!=4))/;s/if(Z(q)>=2/if(Z(q)==2)return;if(Z(q)>=2/' "$d/test.cpp"
sed -i "s/if(z>=3\&\&j!=V)/if(z==5\&\&j!=V)grid[j][ix(x,y,2)].block(who);if(z>=3\&\&z<5\&\&j!=V)/" "$d/test.cpp"
g++ -std=c++20 -O3 "$d/test.cpp" -o "$d/route41"
