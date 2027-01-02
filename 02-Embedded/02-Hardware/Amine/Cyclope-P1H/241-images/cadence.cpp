#include "../36-autonomie/cadence.hpp"
#include <cassert>
#include <array>
#include <iostream>
#include <sstream>
#include <string>
using Timer=cyclope::Cadence<5>;
int main(){
    std::array<int64_t,24> bytes{};
    std::string line;
    std::getline(std::cin,line);
    for(auto& n:bytes){
        assert(std::getline(std::cin,line));
        std::istringstream src(line);
        std::string col;
        for(int i=0;i<5;i++)assert(std::getline(src,col,';'));
        n=std::stoll(col);
        assert(n>0 && n<100000);
    }
    assert(!std::getline(std::cin,line));
    std::cout<<"Acq_ms;Mbps;Traitement_ms;Images;Depassements;Attentes;IPS_delai;IPS_cadence\n";
    for(int acq:{15,40})for(int rate:{2,20,40,60,80})for(int cpu:{0,25,140}){
        int64_t now=0,old=0,last=-200000,total=0;
        int n=0,late=0,wait=0;
        Timer timer;
        // Deux heures de créneaux à cinq images par seconde, sans attente réelle.
        for(int loop=0;loop<1500;++loop)for(auto len:bytes){
            auto d=timer.verifier(now,true);
            if(d.etat==Timer::ATTENDRE){
                assert(d.attente_us>0 && d.attente_us<=200000);
                now+=d.attente_us;
                d=timer.verifier(now,true);
                ++wait;
            }
            assert(d.etat==Timer::CAPTURER && now-last>=200000 && now==total);
            last=now;
            const int64_t cost=(acq+cpu)*1000+(8*len+rate-1)/rate;
            if(cost>200000)++late;
            now+=cost;old+=cost+200000;
            total+=cost>200000?cost:200000;
            ++n;
        }
        assert(n==36000 && old>total && (late==0)==(total==7200000000LL));
        assert(timer.verifier(now,false).etat==Timer::INTERDIT);
        std::cout<<acq<<';'<<rate<<';'<<cpu<<';'<<n<<';'<<late<<';'<<wait<<';'<<n*1e6/old<<';'<<n*1e6/total<<'\n';
    }
}
