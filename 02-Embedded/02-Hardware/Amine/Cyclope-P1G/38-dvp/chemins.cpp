// Répartition expérimentale sur les deux faces et jusqu’à trois couches internes.
#include <bits/stdc++.h>
using namespace std;
constexpr int W=850,H=420,N=W*H,M=5*N,V=3,INF=1e9;
double gap=3.04;bool hard=false;
bool eight=false;bool capped=false;
double radius[]={1.30,1.8,2.4,3.0};
int ix(int x,int y,int z){return x+y*W+z*N;}
int X(int i){return i%W;} int Y(int i){return i%N/W;} int Z(int i){return i/N;}
int get(){int x,y,z;cin>>x>>y>>z;return ix(x,y,z);}
struct Cell{
 int owner=0; // 0 libre, -1 interdit, >0 réservé au réseau
 int used=0,history=0,tag=0;
 void block(int id){if(owner&&owner!=id)owner=-1;else owner=id;}
};
Cell grid[4][M];
int prevp[M],cost[M],goal[M],seen[M],generation=0,tag=0;
int viaBlock[N],onTrace[M],stampId=0;
struct Path{vector<int> nodes;bool endsVia=false;};
struct Net{
 string name;int id=0,w=0;bool plane=false;
 vector<pair<int,int>> links;
 vector<int> home,terms;
 vector<Path> paths;
 vector<pair<int,int>> footprints;
 vector<int> viaPoints;
 int missed=0,clash=0;
};
map<string,Net> nets;
int moves[]={1,-1,W,-W,W+1,W-1,1-W,-1-W};
vector<int> discs[4][4];
void reserve(int id,int z,double a,double b,double c,double d,double r,bool drill=false,bool pad=false){
 for(int y=max(0,int(min(b,d)-r-13));y<=min(H-1,int(max(b,d)+r+13));y++)
 for(int x=max(0,int(min(a,c)-r-13));x<=min(W-1,int(max(a,c)+r+13));x++){
  double dist;
  if(pad)dist=hypot(max({0.,a-x,x-c}),max({0.,b-y,y-d}));
  else{
   double t=clamp(((x-a)*(c-a)+(y-b)*(d-b))/max(.000001,(a-c)*(a-c)+(b-d)*(b-d)),0.,1.);
   dist=hypot(x-a-t*(c-a),y-b-t*(d-b))-r;
  }
  for(int j=0;j<4;j++)if(dist<radius[j]+((j==V||drill)?2.55:gap)){
   double depth=min({x-a,c-x,y-b,d-y});
   bool inside=capped&&pad&&depth>=3.6;
   int who=j==V&&((pad&&dist<4.6&&!inside)||drill)?-1:id;
   if(z==0||z==2||j==V)grid[j][ix(x,y,0)].block(who);
   if((z==1||z==2)&&j!=V)grid[j][ix(x,y,1)].block(who);
   if(z==2&&j!=V)for(int l=2;l<5;l++)grid[j][ix(x,y,l)].block(who);
   if(z>=3&&j!=V)grid[j][ix(x,y,z)].block(who);
  }
 }
}
void readBoard(){
 for(int i=0;i<4;i++){
  for(int j=0;j<4;j++)for(int x=-12;x<=12;x++)for(int y=-12;y<=12;y++)
   if(hypot(x,y)<radius[i]+radius[j]+((i==V||j==V)?2.55:gap-1e-6))discs[i][j].push_back(x+W*y);
  for(int p=0;p<(i==V?N:M);p++){
   int x=X(p),y=Y(p);double d=radius[i]+10;
   if(x<d||x>840-d||y<d||y>410-d|| (y>380-d&&(x<200+d||x>560-d)) ||(x>574-d&&y>374.4-d)) grid[i][p].owner=-1;
  }
 }
 string s,n;
 while(cin>>s>>n){
  Net& a=nets[n];a.name=n;
  if(!a.id)a.id=nets.size();
  a.plane=n=="GND"||n=="V33"||n=="VIO";
  if(a.plane||n=="VIO"||n=="PRE"||n=="AVDD")a.w=1;
  if(n=="BAT"||n=="SYS"||n=="VBUS"||n=="USB5"||n=="RC")a.w=2;
  if(s=="O"){int z,h;double l,t,r,b;cin>>z>>l>>t>>r>>b>>h;reserve(a.id,z,l,t,r,b,0,h,true);if(h&&n=="-")reserve(-1,2,l-2.1,t-2.1,r+2.1,b+2.1,0,true,true);}
  if(s=="W"){int x,y;cin>>x>>y;reserve(a.id,2,x,y,x,y,3,true);}
  if(s=="V"){int x,y;cin>>x>>y;reserve(a.id,2,x,y,x,y,4,true);}
  if(s=="T"){int z;double x,y,u,v,r;cin>>z>>x>>y>>u>>v>>r;reserve(a.id,z,x,y,u,v,r+.55);}
  if(s=="R")for(int p=0;p<N;p++)if(X(p)<379)grid[0][p+2*N].owner=-1;
  if(s=="I"){int x,y;cin>>x>>y;for(int j=0;j<3;j++)grid[j][ix(x,y,2)].owner=-1;}
  if(s=="H")a.home.push_back(get());
  if(s=="P")a.terms.push_back(get());
  if(s=="L"){int p=get(),q=get();a.links.emplace_back(p,q);}
 }
}
inline int octile(int x,int y){return 10*max(x,y)+4*min(x,y);}
struct Step{int f,g,p;bool operator<(const Step&o)const{return f!=o.f?f>o.f:g<o.g;}};
int penalty=1;
inline int fee(const Cell& c){return c.history+(c.used>0?penalty:0);}
Path route(Net& a,int start,const vector<int>& targets){
 ++generation;int w=a.w;
 int x0=W,y0=H,x1=0,y1=0,layers=0;
 for(int p:targets){
  goal[p]=generation;
  x0=min(x0,X(p));y0=min(y0,Y(p));x1=max(x1,X(p));y1=max(y1,Y(p));layers|=1<<Z(p);
 }
 auto estimate=[&](int p){
  if(a.plane)return 0;
  int dx=max({0,x0-X(p),X(p)-x1}),dy=max({0,y0-Y(p),Y(p)-y1});
  return (octile(dx,dy)*120)/100+((layers&(1<<Z(p)))?0:380);
 };
 priority_queue<Step> heap;
 seen[start]=generation;cost[start]=0;prevp[start]=-1;heap.push({0,0,start});
 int best=INF,finish=-1;bool planeVia=false;
 while(!heap.empty()){
  auto [f,g,p]=heap.top();heap.pop();
  if(g!=cost[p])continue;
  if(f>=best)break;
  if(goal[p]==generation){finish=p;planeVia=false;break;}
  int v=p%N;
  auto push=[&](int q,int h){
   if(Z(q)>=2&&(a.w>0||a.name=="DP"||a.name=="DM"||a.name.starts_with("USB_")||a.name.find("CLK")!=string::npos))return;
   Cell& c=grid[w][q];if((hard&&c.used)||(c.owner&&c.owner!=a.id))return;
   h+=fee(c);
   if((seen[q]==generation&&cost[q]<=h)||h>=best)return;
   seen[q]=generation;cost[q]=h;prevp[q]=p;
   heap.push({h+estimate(q),h,q});
  };
  auto &cv=grid[V][v];
  if((!cv.owner||cv.owner==a.id)&&!viaBlock[v]&&(!hard||!cv.used)){
   if(a.plane){
    if(a.name!="VIO"||(X(v)<373&&grid[1][v+2*N].owner!=-1)){
    int h=g+195+5*fee(cv);
    if(h<best){best=h;finish=p;planeVia=true;}
    }
   }else for(int l=0;l<(eight?5:3);l++)if(l!=Z(p))push(v+l*N,g+380+6*fee(cv));
  }
  int last=p-prevp[p];
  for(int j=0;j<8;j++){
   int diff=moves[j];
   push(p+diff,g+(j<4?10:14)+(last==diff||prevp[p]<0?0:15));
  }
 }
 Path path;path.endsVia=planeVia;
 for(int i=finish;i!=-1;i=prevp[i])path.nodes.push_back(i);
 reverse(path.nodes.begin(),path.nodes.end());return path;
}
void stamp(Net& a,int sign){for(auto [j,p]:a.footprints)grid[j][p].used+=sign;}
void makeMask(Net& a){
 a.footprints.clear();++stampId;
 auto add=[&](int w,int p){
  for(int j=0;j<4;++j){
   auto mark=[&](int q){
    auto &c=grid[j][q];if(c.tag==stampId||c.owner==-1)return;
    c.tag=stampId;a.footprints.emplace_back(j,q);
   };
   for(int d:discs[w][j]){
    if(j==V)mark(p%N+d);
    else if(w==V){mark(p+d);mark(p+N+d);mark(p+2*N+d);mark(p+3*N+d);mark(p+4*N+d);}
    else mark(p+d);
   }
  }
 };
 for(auto &path:a.paths)for(int p:path.nodes)add(a.w,p);
 for(int p:a.viaPoints)add(V,p);
}
void compute(Net& a){
 a.paths.clear();a.missed=0;a.viaPoints.clear();
 vector<int> tree=a.home;
 auto addVia=[&](int p){
  a.viaPoints.push_back(p%N);for(int d:discs[V][V])viaBlock[p%N+d]++;
 };
 auto wire=[&](int p,const vector<int>& dest){
  Path path=route(a,p,dest);
  if(path.nodes.empty()){if(a.name=="GND")cerr<<" G "<<X(p)<<","<<Y(p)<<","<<Z(p);a.missed++;return;}
  if(path.endsVia)addVia(path.nodes.back());
  int last=-1;
  for(int q:path.nodes){
   if(last!=-1&&Z(q)!=Z(last))addVia(q);
   tree.push_back(q);last=q;
  }
  a.paths.push_back(move(path));
 };
 if(a.plane){
  if(a.name=="VIO")stable_sort(a.terms.begin(),a.terms.end(),[](int p,int q){return Y(p)>Y(q);});
  for(int p:a.terms)wire(p,tree);
 }else{
  // L’arbre KiCad contient aussi des groupes déjà reliés par le cuivre importé.
  auto links=a.links;set<int> done;
  while(!links.empty()){
   int j=0;
   for(int i=0;i<(int)links.size();i++)if(done.count(links[i].first)||done.count(links[i].second)){j=i;break;}
   auto [p,q]=links[j];links.erase(links.begin()+j);
   if(done.count(p))swap(p,q);
   if(!done.count(q)){tree.clear();tree.push_back(q);done.clear();done.insert(q);}
   int before=a.missed;wire(p,tree);if(before==a.missed)done.insert(p);
  }
 }
 for(int p:a.viaPoints)for(int d:discs[V][V])viaBlock[p+d]--;
 makeMask(a);
}
int conflicts(Net& a,bool update){
 stamp(a,-1);int count=0;
 auto check=[&](int j,int p){
  Cell& c=grid[j][p];
  if(c.used>0){
   count++;if(update){
    c.history+=j==V?40:19;
    for(int d:moves)grid[j][p+d].history+=j==V?10:4;
   }
  }
 };
 for(auto &path:a.paths)for(int p:path.nodes)check(a.w,p);
 for(int p:a.viaPoints)check(V,p);
 stamp(a,1);return count;
}
void output(vector<Net*>& order,int iteration){
 ofstream out("routes.tmp");int vias=0;
 for(Net* n:order){
  auto& a=*n;vias+=a.viaPoints.size();
  set<int> cuts;for(auto&p:a.paths){cuts.insert(p.nodes.front());cuts.insert(p.nodes.back());}
  if(a.missed||a.clash)out<<"# "<<a.name<<" "<<a.missed<<" "<<a.clash<<"\n";
  for(auto& path:a.paths){
   auto& ps=path.nodes; if(ps.empty())continue;
   int p=ps[0];
   for(int i=1;i<(int)ps.size();i++){
    int q=ps[i];if(Z(q)!=Z(p)){p=q;continue;}
    if(cuts.count(q)||i+1==(int)ps.size()||ps[i+1]-q!=q-ps[i-1]){
     out<<"T "<<a.name<<" "<<Z(q)<<" "<<X(p)<<" "<<Y(p)<<" "<<X(q)<<" "<<Y(q)<<" "<<int(round(radius[a.w]*100))<<"\n";
     p=q;
    }
   }
  }
  for(int p:a.viaPoints)out<<"V "<<a.name<<" "<<X(p)<<" "<<Y(p)<<"\n";
 }
 out.close();rename("routes.tmp","routes.txt");cerr<<" vias "<<vias<<endl;
}

int main(int argc,char**argv){
 gap=2.2;radius[0]=1.10; if(argc>1&&string(argv[1])=="dense"){gap=2.0;radius[0]=1.0;}
 eight=argc>9&&atoi(argv[9])==8;capped=argc>10&&atoi(argv[10]);
 readBoard();mt19937 rng(argc>2?atoi(argv[2]):30);
 vector<Net*> order;map<int,float> ranks;
 Net first;first.name="GND";first.id=nets.at("GND").id;first.plane=true;first.w=1;
 if(argc>5){int mask=atoi(argv[5]);auto& terms=nets.at("GND").terms;
 erase_if(terms,[&](int p){int bit=(p==ix(162,206,1)?1:p==ix(222,206,1)?2:p==ix(246,346,1)?4:p==ix(192,306,1)||p==ix(200,306,1)?8:0);if(mask&bit){first.terms.push_back(p);return true;}return false;});}
 for(auto& [key,a]:nets)if((a.plane&&a.terms.size())||a.links.size()){
  order.push_back(&a);
  float length=0;
  for(auto [p,q]:a.links)length+=hypot(X(p)-X(q),Y(p)-Y(q));
  ranks[a.id]=length*uniform_real_distribution<float>(.7,1.3)(rng);
  if(a.name=="GND")ranks[a.id]=5;
  if(a.name=="V33")ranks[a.id]=6;
  if(a.name=="VIO")ranks[a.id]=7;
  if(a.name=="USB_DM")ranks[a.id]=4; if(a.name=="USB_DP")ranks[a.id]=3;
  if(a.name=="DP")ranks[a.id]=1; if(a.name=="DM")ranks[a.id]=2;
  if(a.w==2)ranks[a.id]=9; if(a.name=="PRE")ranks[a.id]=8;
  if(a.name=="PCLK"||a.name=="MCLK_ESP"||a.name=="CPCLK"||a.name=="CMCLK")ranks[a.id]=11;
  if(a.name=="PCLK")ranks[a.id]=.5;
  if(argc>4){string seq=argv[4]; string ids[]={"VIO","V33","GND","CMCLK","MCLK_ESP","CPCLK","AVDD"};for(int i=0;i<7;i++)if(a.name==ids[i])ranks[a.id]=4.1+.01*seq.find("IVGCMPA"[i]);}
  if(argc>11&&(a.name=="CPCLK"||a.name=="CMCLK"))ranks[a.id]=atof(argv[11]);
  if(argc>8&&a.name.size()==2&&string("DY").find(a.name[0])!=string::npos&&isdigit(a.name[1])){string seq=argv[6];double base=a.name[0]=='D'?atof(argv[7]):atof(argv[8]);ranks[a.id]=base+.0001*seq.find(a.name[1]);}
 }
 stable_sort(order.begin(),order.end(),[&](Net*a,Net*b){return ranks[a->id]<ranks[b->id];});
 // Négocier les conflits, puis reconstruire en interdisant les recouvrements.
 int rounds=argc>3?atoi(argv[3]):10;
 for(int i=0;i<rounds;i++){
  int missed=0,clashes=0;
  penalty=8+4*i;
  for(Net* n:order){
   if(i&&!n->missed&&!n->clash)continue;
   stamp(*n,-1);compute(*n);stamp(*n,1);
  }
  for(Net* n:order){
   n->clash=conflicts(*n,true);
   clashes+=n->clash;missed+=n->missed;
  }
  cerr<<"round "<<i<<" misses "<<missed<<" clashes "<<clashes<<endl;
  shuffle(order.begin(),order.end(),rng);
 }
 hard=true;
 stable_sort(order.begin(),order.end(),[&](Net*a,Net*b){
  return (a->clash==0)!=(b->clash==0)?a->clash==0:ranks[a->id]<ranks[b->id];
 });
 int miss=0;
 assert(!rounds);if(first.terms.size()){order.insert(find_if(order.begin(),order.end(),[](Net* x){return x->name=="MCLK_ESP"||x->name=="AVDD";}),&first);}
 for(Net* n:order)stamp(*n,-1);
 for(Net* n:order){
  if(!rounds||n->clash||n->missed){
   if(rounds&&!n->clash){stamp(*n,1);miss+=n->missed;continue;}
   compute(*n);
  }
  n->clash=0;stamp(*n,1);miss+=n->missed;
 }
 for(Net* n:order)assert(!conflicts(*n,false));
 cerr<<"misses "<<miss;output(order,rounds);
}
