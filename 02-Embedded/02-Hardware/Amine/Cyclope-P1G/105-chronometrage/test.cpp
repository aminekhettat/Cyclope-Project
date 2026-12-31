#include "chrono.h"
#include <cassert>
#include <cstring>
int main(){
 char b[384]="X-Sequence: 4\r\n\r\n";
 int n=strlen(b);
 banc105::Mesure m{};
 assert(m.joindre(b,sizeof b,n)&&strlen(b)==size_t(n));
 m={10000,9000,12000,21000,29000,3,20000};
 assert(m.joindre(b,sizeof b,n));
 assert(!strcmp(b,"X-Sequence: 4\r\nX-Banc-Prev: 3,10000,9000,12000,21000,29000,20000\r\n\r\n"));
 assert(!m.joindre(b,n,n)&&!m.joindre(b,n+6,n)&&!m.joindre(b,sizeof b,-1));
 m.photo=13000;
 assert(!m.valide());
 m.photo=10500;m.fin=20000;
 assert(!m.valide());
}
