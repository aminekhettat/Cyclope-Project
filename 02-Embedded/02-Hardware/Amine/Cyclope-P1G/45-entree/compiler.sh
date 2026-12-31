set -eu
d=$1
bash ../41-arret/compiler.sh "$d"
sed -i 's/a.w>0||a.name/a.w==1||a.name/;s/r+\.01/r/;s/z==5/z==5/' "$d/test.cpp"
g++ -std=c++20 -O3 "$d/test.cpp" -o "$d/route45"
