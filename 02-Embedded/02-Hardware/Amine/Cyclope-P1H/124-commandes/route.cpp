// Routage expérimental à congestion négociée, grille 50 µm, F.Cu, B.Cu et In2.Cu.
#include <bits/stdc++.h>
using namespace std;
constexpr int W=1040,H=420,N=W*H,M=3*N,V=3,INF=1e9;
constexpr double radius[]={1.30,1.8,2.4,4.0};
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
  for(int j=0;j<4;j++)if(dist<radius[j]+3.001){
   int who=j==V&&((pad&&dist<5.2)||drill)?-1:id;
   if((z!=1&&z!=3)||j==V)grid[j][ix(x,y,0)].block(who);
   if((z==2||z==3)&&j!=V)grid[j][ix(x,y,2)].block(who);
   if(z!=0&&z!=3&&j!=V)grid[j][ix(x,y,1)].block(who);
  }
 }
}
void readBoard(){
 for(int i=0;i<4;i++){
  for(int j=0;j<4;j++)for(int x=-12;x<=12;x++)for(int y=-12;y<=12;y++)
   if(hypot(x,y)<radius[i]+radius[j]+3.001)discs[i][j].push_back(x+W*y);
  for(int p=0;p<(i==V?N:M);p++){
   int x=X(p),y=Y(p);double d=radius[i]+10;
   if(x<d||x>1030-d||y<d||y>409-d||(x>610-d&&y>391-d))grid[i][p].owner=-1;
  }
 }
 string s,n;
 while(cin>>s>>n){
  Net& a=nets[n];a.name=n;
  if(!a.id)a.id=nets.size();
  a.plane=n=="GND"||n=="V33";
  if(a.plane||n=="VIO"||n=="PRE"||n=="AVDD")a.w=1;
  if(n=="BAT"||n=="VSYS"||n=="LX1"||n=="LX2"||n=="VBUS"||n=="USB5"||n=="RC")a.w=2;
  if(s=="O"){int z,h;double l,t,r,b;cin>>z>>l>>t>>r>>b>>h;reserve(a.id,z,l,t,r,b,0,h,true);}
  if(s=="V"){int x,y;cin>>x>>y;reserve(a.id,2,x,y,x,y,4,true);}
  if(s=="T"){int z;double x,y,u,v,r;cin>>z>>x>>y>>u>>v>>r;reserve(a.id,z,x,y,u,v,r);}
  if(s=="H")a.home.push_back(get());
  if(s=="P")a.terms.push_back(get());
  if(s=="L"){int p=get(),q=get();a.links.emplace_back(p,q);}
 }
}
inline int octile(int x,int y){return 10*max(x,y)+4*min(x,y);}
struct Step{int f,g,p;bool operator<(const Step&o)const{return f!=o.f?f>o.f:g<o.g;}};
bool strict=true;int penalty=1;bool trunk=false;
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
  return (octile(dx,dy)*115)/100+((layers&(1<<Z(p)))?0:380);
 };
 priority_queue<Step> heap;
 for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++){
  int p=start+dx+W*dy;
  Cell& c=grid[w][p];
  if((strict&&c.used)||(c.owner&&c.owner!=a.id)) continue;
  seen[p]=generation;cost[p]=octile(dx,dy);prevp[p]=-1;heap.push({cost[p],cost[p],p});
 }
 int best=INF,finish=-1,visits=0;bool planeVia=false;
 while(!heap.empty()){
  auto [f,g,p]=heap.top();heap.pop();
  if(g!=cost[p])continue;
  if(f>=best||(++visits>210000&&!strict))break;
  if(goal[p]==generation){finish=p;planeVia=false;break;}
  int v=p%N;
  auto push=[&](int q,int h){
   Cell& c=grid[w][q];if((strict&&c.used)||(c.owner&&c.owner!=a.id))return;
   h+=fee(c);
   if((seen[q]==generation&&cost[q]<=h)||h>=best)return;
   seen[q]=generation;cost[q]=h;prevp[q]=p;
   heap.push({h+estimate(q),h,q});
  };
  auto &cv=grid[V][v];
  if(!trunk&&(!strict||!cv.used)&&(!cv.owner||cv.owner==a.id)&&!viaBlock[v]){
   if(a.plane){
    int h=g+360+5*fee(cv);
    if(h<best){best=h;finish=p;planeVia=true;}
   }else for(int layer=0;layer<3;layer++)if(layer!=Z(p))push(v+layer*N,g+580+6*fee(cv));
  }
  int last=p-prevp[p];
  for(int j=0;j<8;j++){
   int diff=moves[j];
   push(p+diff,g+(Z(p)==2?3:0)+(j<4?10:14)+(last==diff||prevp[p]<0?0:15));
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
    else if(w==V){mark(p+d);mark(p+N+d);mark(p+2*N+d);}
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
  if(path.nodes.empty()){
   if(strict)cerr<<"absent "<<a.name<<" "<<X(p)<<" "<<Y(p)<<" "<<Z(p)<<endl;
   a.missed++;return;
  }
  if(path.endsVia)addVia(path.nodes.back());
  int last=-1;
  for(int q:path.nodes){
   if(last!=-1&&Z(q)!=Z(last))addVia(q);
   tree.push_back(q);last=q;
  }
  a.paths.push_back(move(path));
 };
 if(a.plane){
  for(int p:a.terms)wire(p,tree);
  if(a.name=="V33"&&!a.viaPoints.empty()){
   trunk=true;a.plane=false;a.w=1;
   vector<int> left=a.viaPoints;
   sort(left.begin(),left.end(),[](int p,int q){return X(p)>X(q);});
   tree={left.front()+2*N};left.erase(left.begin());
   while(!left.empty()){
    int score=INF,j=0;
    for(int i=0;i<int(left.size());i++)for(int t:tree){
     int l=octile(abs(X(t)-X(left[i])),abs(Y(t)-Y(left[i])));
     if(l<score){score=l;j=i;}
    }
    wire(left[j]+2*N,tree);left.erase(left.begin()+j);
   }
   a.plane=true;trunk=false;
  }
 }else{
  // L’arbre KiCad contient aussi des groupes déjà reliés par le cuivre importé.
  auto links=a.links;set<int> done;
  while(!links.empty()){
   int j=0;
   for(int i=0;i<(int)links.size();i++)if(done.count(links[i].first)||done.count(links[i].second)){j=i;break;}
   auto [p,q]=links[j];links.erase(links.begin()+j);
   if(done.count(p))swap(p,q);
   if(!done.count(q)){tree.clear();for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)tree.push_back(q+dx+W*dy);done.clear();done.insert(q);}
   wire(p,tree);done.insert(p);tree.push_back(p);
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
    c.history+=j==V?100:38;
    for(int d:moves)grid[j][p+d].history+=j==V?20:8;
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
  if(a.missed||a.clash)out<<"# "<<a.name<<" "<<a.missed<<" "<<a.clash<<"\n";
  for(auto& path:a.paths){
   auto& ps=path.nodes; if(ps.empty())continue;
   int p=ps[0];
   for(int i=1;i<(int)ps.size();i++){
    int q=ps[i];if(Z(q)!=Z(p)){p=q;continue;}
    if(i+1==(int)ps.size()||ps[i+1]-q!=q-ps[i-1]){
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
 readBoard();mt19937 rng(30);
 vector<Net*> order;
 for(auto& [key,a]:nets)if((a.plane&&a.terms.size())||a.links.size())order.push_back(&a);
 if(getenv("POWER"))erase_if(order,[](Net* n){return n->w==0;});
 int iters=argc>1?atoi(argv[1]):50;
 for(int i=0;i<iters;i++){
  strict=i==iters-1;penalty=35+i*35;
  if(strict)for(auto n:order)stamp(*n,-1);
  string plan=getenv("ORDER")?getenv("ORDER"):"GND VSYS BAT VBUS USB5 V33 AVDD";
  auto rank=[&](Net* a){
   auto& n=a->name;
   if(n=="LX1"||n=="LX2")return 0;
   if(a->w)return 1+int(plan.find(n));
   if(n=="USB_DP"||n=="USB_DM"||n=="DP"||n=="DM")return 80;
   if(getenv("VIDEO")){
    auto priority=string(" ")+getenv("VIDEO")+" ";
    auto pos=priority.find(" "+n+" ");
    if(pos!=string::npos)return 90+int(pos);
   }
   if(n.find("CLK")!=string::npos)return 281;
   if(n.starts_with("A_")||n=="HREF"||n=="VSYNC"||(n.size()==2&&n[0]=='D'))return 282;
   return 283;
  }; stable_sort(order.begin(),order.end(),[&](Net* a,Net* b){auto length=[](Net* n){
    long long total=0;
    for(auto [p,q]:n->links)total+=octile(abs(X(p)-X(q)),abs(Y(p)-Y(q)))+380*(Z(p)!=Z(q));
    return total/max(size_t(1),n->links.size());
   };
   return make_tuple(rank(a),length(a),a->name)<make_tuple(rank(b),length(b),b->name);});
  if(getenv("PARTIEL"))erase_if(order,[&](Net* n){return rank(n)>=283;});
  for(Net* n:order){
   auto &a=*n;
   if(rank(n)<281){
    if(!i){
     bool state=strict;strict=true;compute(a);strict=state;
     for(auto [width,point]:a.footprints)grid[width][point].owner=-1;
     a.footprints.clear();
    }
    continue;
   }
   if(!strict&&i&&!a.clash&&!a.missed)continue;
   if(!strict)stamp(a,-1);compute(a);stamp(a,1);
  }
  int miss=0,conf=0,bad=0;
  for(Net* n:order){
   miss+=n->missed;n->clash=rank(n)<281?0:conflicts(*n,true);conf+=n->clash;if(n->clash||n->missed)bad++;
  }
  cerr<<i<<" misses "<<miss<<" conflicts "<<conf<<" nets "<<bad;
  output(order,i);if(!conf)break;
 }
 return 0;
}
