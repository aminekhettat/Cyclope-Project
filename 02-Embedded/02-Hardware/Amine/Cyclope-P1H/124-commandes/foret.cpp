// Construire d'abord les branches locales, puis joindre les groupes de cuivre.
#define main route_main
#include "route.cpp"
#undef main
struct Branch {Net *net;int p,q,score;};
int main(){
 readBoard();
 vector<Net*> order;
 vector<Branch> branches;
 map<int,int> root;
 map<int,vector<int>> groups;
 string priority=" "+string(getenv("VIDEO")?getenv("VIDEO"):"")+" ";
 for(auto& [n,a]:nets)if(a.links.size()){
  order.push_back(&a);
  for(auto [p,q]:a.links){
   for(int t:{p,q})if(!root.count(t)){
    root[t]=t;
    for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)groups[t].push_back(t+dx+W*dy);
   }
   int d=octile(abs(X(p)-X(q)),abs(Y(p)-Y(q)))+390*(Z(p)!=Z(q));
   auto pos=priority.find(" "+n+" ");
   if(pos!=string::npos)d-=getenv("BONUS")?atoi(getenv("BONUS")):1000;
   branches.push_back({&a,p,q,d});
  }
 }
 auto& ground=nets.at("GND");
 if(!ground.terms.empty()){
  order.push_back(&ground);
  for(int p:ground.terms)branches.push_back({&ground,p,-1,getenv("MASSE")?atoi(getenv("MASSE")):200});
 }
 vector<int> masse=ground.home;
 stable_sort(branches.begin(),branches.end(),[](auto& a,auto& b){return a.score<b.score;});
 for(auto [net,p,q,score]:branches){
  auto& a=*net;
  if(q==-1){
   stamp(a,-1);
   for(int z:a.viaPoints)for(int d:discs[V][V])viaBlock[z+d]++;
   auto path=route(a,p,masse);
   for(int z:a.viaPoints)for(int d:discs[V][V])viaBlock[z+d]--;
   if(path.nodes.empty()){a.missed++;stamp(a,1);cerr<<"absent GND "<<X(p)<<" "<<Y(p)<<" "<<Z(p)<<endl;continue;}
   if(path.endsVia)a.viaPoints.push_back(path.nodes.back()%N);
   for(int t:path.nodes)masse.push_back(t);
   a.paths.push_back(move(path));makeMask(a);stamp(a,1);continue;
  }
  int u=root.at(p),v=root.at(q);
  if(u==v)continue;
  if(groups[u].size()>groups[v].size()){swap(u,v);swap(p,q);}
  stamp(a,-1);
  for(int z:a.viaPoints)for(int d:discs[V][V])viaBlock[z+d]++;
  auto path=route(a,p,groups[v]);
  if(path.nodes.empty()&&groups[u].size()>9)path=route(a,q,groups[u]);
  for(int z:a.viaPoints)for(int d:discs[V][V])viaBlock[z+d]--;
  if(path.nodes.empty()){a.missed++;stamp(a,1);cerr<<"absent "<<a.name<<" "<<X(p)<<" "<<Y(p)<<" "<<Z(p)<<endl;continue;}
  for(auto& [t,k]:root)if(k==u)k=v;
  auto& g=groups[v];g.insert(g.end(),groups[u].begin(),groups[u].end());groups.erase(u);
  int last=-1;
  for(int t:path.nodes){
   if(last!=-1&&Z(t)!=Z(last)){
    a.viaPoints.push_back(t%N);
    for(int z=0;z<3;z++)g.push_back(t%N+z*N);
   }
   last=t;g.push_back(t);
  }
  a.paths.push_back(move(path));makeMask(a);stamp(a,1);
 }
 int miss=0;for(auto a:order)miss+=a->missed;
 cerr<<"absences "<<miss;output(order,0);
}
