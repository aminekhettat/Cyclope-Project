// Grille de 50 µm, deux faces et In2 pour INH, RUN_EN et STOP. Interdire toute nouvelle traversée.
#include <bits/stdc++.h>
using namespace std;
constexpr int W=850,H=420,N=W*H,M=N*3;
bool settled[M];int obstacle[M],distances[M],parentNode[M],label[M];
map<string,int> ids;
using Island=vector<int>;
map<string,vector<Island>> groups;
void reserveCu(int id,int mask,double x,double y,double u,double v,double r,bool pad){
 for(int i=max(0,(int)(min(x,u)-r-2));i<=min(W-1,int(max(x,u)+r+2));++i)
 for(int j=max(0,(int)(min(y,v)-r-2));j<=min(H-1,int(max(y,v)+r+2));++j){
  double t=clamp(((i-x)*(u-x)+(j-y)*(v-y))/max(1e-8,(x-u)*(x-u)+(y-v)*(y-v)),0.,1.);
  double d=pad?hypot(max({0.,x-i,i-u}),max({0.,y-j,j-v})):hypot(i-x-t*(u-x),j-y-t*(v-y));
  if(d<r+1.04)for(int z=0;z<3;z++)if(mask&(1<<z)){
   int& a=obstacle[i+j*W+z*N]; a=(a==0||a==id)?id:-1;
  }
 }
}
int main(){
 for(int p=0;p<M;p++){
  int x=p%W,y=p%N/W;
  if(x<11||x>829||y<11||y>399||(y>369&&(x<211||x>549))||(x>562&&y>363))obstacle[p]=-1;
 }
 string s,n;
 while(cin>>s>>n){
  if(!ids.count(n))ids[n]=ids.size()+1;
  if(s=="X"){int x,y;cin>>x>>y;obstacle[x+y*W+2*N]=-1;}else if(s=="P"){
   int j,x,y,z;cin>>j>>x>>y>>z;
   auto& g=groups[n];if(j>=int(g.size()))g.resize(j+1);
   g[j].push_back(x+W*y+N*z);
  }else{
   int mask;double x,y,u,v,r;cin>>mask>>x>>y>>u>>v>>r;
   reserveCu(ids[n],mask,x,y,u,v,s=="O"?(r?4:2):r,s=="O");
  }
 }
 int moves[]={1,-1,W,-W,W+1,W-1,1-W,-1-W};
 for(string name:{"INH","RUN_EN","STOP","LED_CMD","MR_N","PB","CE_N","GATE","BLOCK","USB500","BQ_ILIM","ISET","CHG_N","PG_N","TS","COLD","VCOMP","RET","BTN2","BTN3","ESP_EN","RESET_ESP","IO_RESET_N","IO3_PD","INT_N","BAT_SCL","BAT_SDA","CMD0","CMD2","OE_N","SCCB_EN","PWDN","CPWDN","CSCL","SIO_D","EANA","UART_RX","UART_TX"}){
  auto& g=groups[name];int id=ids[name];
  while(g.size()>1){
   fill(settled,settled+M,false);fill(distances,distances+M,INT_MAX);
   priority_queue<pair<int,int>> heap;
   for(int i=0;i<int(g.size());i++)for(int p:g[i])if((p<2*N||name=="INH"||name=="RUN_EN"||name=="STOP")&&(!obstacle[p]||obstacle[p]==id)){
    distances[p]=0;label[p]=i;parentNode[p]=-1;heap.push({0,p});
   }
   int best=INT_MAX,a=-1,b=-1;
   while(!heap.empty()){
    auto [neg,p]=heap.top();heap.pop();int d=-neg;
    if(d!=distances[p])continue;
    if(d>=best)break;settled[p]=true;
    for(int j=0;j<8;j++){
     int q=p+moves[j];
     if(obstacle[q]&&obstacle[q]!=id)continue;
     int cost=d+(j<4?10:14)+(parentNode[p]<0||p-parentNode[p]==moves[j]?0:22);
     if(settled[q]&&label[q]!=label[p]&&cost+distances[q]<best){a=p;b=q;best=cost+distances[q];}
     if(cost<distances[q]){distances[q]=cost;parentNode[q]=p;label[q]=label[p];heap.push({-cost,q});}
    }
   }
   if(a<0||best>3350||(best>2600&&name!="INH"&&name!="RUN_EN"))break;
   Island path;
   for(int p=a;p!=-1;p=parentNode[p])path.push_back(p);
   reverse(path.begin(),path.end());
   for(int p=b;p!=-1;p=parentNode[p])path.push_back(p);
   int i=label[path.front()],j=label[path.back()];assert(i!=j);
   int p=path.front();
   for(int k=1;k<int(path.size());k++){
    int q=path[k];
    if(k+1<int(path.size())&&path[k+1]-q==q-path[k-1])continue;
    cout<<"T "<<name<<" "<<p/N<<" "<<p%W<<" "<<p%N/W<<" "<<q%W<<" "<<q%N/W<<" 100\n";
    reserveCu(id,1<<(p/N),p%W,p%N/W,q%W,q%N/W,3,false);p=q;
   }
   g[i].insert(g[i].end(),path.begin(),path.end());
   g[i].insert(g[i].end(),g[j].begin(),g[j].end());g.erase(g.begin()+j);
  }
 }
}
