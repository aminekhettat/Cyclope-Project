// Chercher un passage pour SCCB qui perturbe peu les pistes existantes.
#define main route_main
#include "route.cpp"
#undef main
int main(int argc,char**argv){
 readBoard();
 string op,n;ifstream in("mobiles");
 while(in>>op>>n){
  auto& a=nets.at(n);
  if(op=="V"){
   int x,y;in>>x>>y;a.viaPoints.push_back(ix(x,y,0));
  }else{
   int z,x,y,u,v,w;in>>z>>x>>y>>u>>v>>w;
   int l=max(abs(x-u),abs(y-v));Path path;
   for(int i=0;i<=l;i++)path.nodes.push_back(ix(x+i*(u-x)/l,y+i*(v-y)/l,z));
   a.paths.push_back(move(path));
  }
 }
 for(auto& [key,a]:nets)if(a.paths.size()||a.viaPoints.size()){makeMask(a);stamp(a,1);}
 strict=false;penalty=atoi(argv[1]);
 auto& a=nets.at("SIO_C");compute(a);
 if(a.missed)return 1;
 map<string,int> bad;
 for(auto& [key,b]:nets)if(key!=a.name){
  for(auto [j,p]:b.footprints)grid[j][p].tag=-1;
  for(auto& path:a.paths)for(int p:path.nodes)if(grid[a.w][p].tag==-1)bad[key]++;
  for(int p:a.viaPoints)if(grid[V][p].tag==-1)bad[key]++;
  for(auto [j,p]:b.footprints)grid[j][p].tag=0;
 }
 for(auto& [name,c]:bad)cout<<name<<" "<<c<<" ";
 cout<<endl;
 vector<Net*> selected={&a};output(selected,0);
}
