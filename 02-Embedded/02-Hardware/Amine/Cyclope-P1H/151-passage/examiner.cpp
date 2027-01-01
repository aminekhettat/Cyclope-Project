// Détecter les réseaux voisins sur chaque liaison ouverte, sans modifier la carte.
#define main route_main
#include "recherche.hpp"
#undef main
int main(int argc,char**argv){
 readBoard();
 string op,n;ifstream in("pistes.txt");
 while(in>>op>>n){
  auto& a=nets.at(n);
  if(op=="V"){
   double xx,yy;in>>xx>>yy;int x=lround(xx),y=lround(yy);a.viaPoints.push_back(ix(x,y,0));
  }else{
   int z,w;double a1,b1,a2,b2;in>>z>>a1>>b1>>a2>>b2>>w;int x=lround(a1),y=lround(b1),u=lround(a2),v=lround(b2);
   int l=max(1,max(abs(x-u),abs(y-v)));Path path;
   if(z==3){ // In1 reste interdite au routeur. Réserver aussi les perçages.
    for(int i=0;i<=l;i++)for(int d:discs[a.w][V])grid[V][ix(x+i*(u-x)/l,y+i*(v-y)/l,0)+d].owner=-1;
    continue;
   }
   for(int i=0;i<=l;i++)path.nodes.push_back(ix(x+i*(u-x)/l,y+i*(v-y)/l,z));
   a.paths.push_back(move(path));
  }
 }
 for(auto& [key,a]:nets)if(a.paths.size()||a.viaPoints.size()){makeMask(a);stamp(a,1);}
 strict=false;penalty=atoi(argv[1]);
 ifstream links(argv[2]);int x,y,z,u,v,h;
 cout<<"Réseau;Origine;Destination;Vias;Obstacles estimés en pas de grille\n";
 while(links>>n>>x>>y>>z>>u>>v>>h){
  auto& a=nets.at(n);stamp(a,-1);
  vector<int> dest;
  for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)dest.push_back(ix(u+dx,v+dy,h));
  auto path=route(a,ix(x,y,z),dest);stamp(a,1);
  cout<<n<<";"<<x<<" "<<y<<" "<<z<<";"<<u<<" "<<v<<" "<<h<<";";
  if(path.nodes.empty()){cout<<";aucun trajet trouvé\n";continue;}
  vector<int> via;int last=-1;
  for(int p:path.nodes){if(last!=-1&&Z(p)!=Z(last))via.push_back(p%N);last=p;}
  cout<<via.size()<<";";
  for(auto& [key,b]:nets)if(key!=n){
   for(auto [j,p]:b.footprints)grid[j][p].tag=-1;
   int count=0;
   for(int p:path.nodes)if(grid[a.w][p].tag==-1)count++;
   for(int p:via)if(grid[V][p].tag==-1)count++;
   for(auto [j,p]:b.footprints)grid[j][p].tag=0;
   if(count)cout<<key<<"="<<count<<" ";
  }
  cout<<endl;
  if(argc>3&&string(argv[3])==n){
   a.paths={path};a.viaPoints=via;vector<Net*> selected={&a};output(selected,0);
  }
 }
}
