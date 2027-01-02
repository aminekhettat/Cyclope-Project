#include "../172-repos/repos.hpp"
#include <cassert>
#include <cmath>
#include <iostream>
using namespace cyclope::h172;
int main(){
    std::cout<<"Acquisition_us;Vrai_mV;Lecture_mV;Etat\n";
    Confirmation c(1,0,2);
    for(Temps t=30;t<=2680;t+=50){
        const auto v=2884*std::exp(-double(t)/780);
        const int mv=(t==2630)?int(std::ceil(v-5)):int(std::floor(v+5));
        assert(std::abs(mv-v)<=5);
        auto result=c.observer({1,t,t,{0,0,mv},5,true,false});
        assert(result==(t==2680?Issue::retour:Issue::attente));
        if(t>=2580)std::cout<<t<<';'<<v<<';'<<mv<<';'<<(t==2680?"retour":"attente")<<'\n';
    }
}
