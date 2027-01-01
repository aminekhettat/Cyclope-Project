// Nombre de cellules atteignables par une broche dans la limite de 10000.
#define main route_main
#include "route.cpp"
#undef main
int main(){
 readBoard();
 for(auto& [n,a]:nets){
  set<int> terms;
  for(auto [p,q]:a.links){terms.insert(p);terms.insert(q);}
  for(int s:terms){
   ++generation;vector<int> todo={s};seen[s]=generation;
   int vias=0;
   for(size_t i=0;i<todo.size()&&todo.size()<10000;i++){
    int p=todo[i];auto add=[&](int q){
     int r=grid[a.w][q].owner;
     if((!r||r==a.id)&&seen[q]!=generation){todo.push_back(q);seen[q]=generation;}
    };
    for(int d:moves)add(p+d);
    if(!grid[V][p%N].owner||grid[V][p%N].owner==a.id){
     vias++;for(int layer=0;layer<3;layer++)add(p%N+layer*N);
    }
   }
   if(todo.size()<10000)cout<<n<<" "<<X(s)<<" "<<Y(s)<<" "<<Z(s)<<" "<<todo.size()<<" "<<vias<<"\n";
  }
 }
}
