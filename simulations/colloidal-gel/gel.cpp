#include <bits/stdc++.h>
using namespace std;
constexpr int N=13213,G=50,M=G*G*G;
constexpr double L=60/1.12;
struct V{double x,y,z;
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V operator*(double a)const{return{x*a,y*a,z*a};}
 double sq()const{return x*x+y*y+z*z;}
 V wrap()const{return{x-L*floor(x/L),y-L*floor(y/L),z-L*floor(z/L)};}
 V near()const{return{x-L*nearbyint(x/L),y-L*nearbyint(y/L),z-L*nearbyint(z/L)};}
}u[N],x[N],initial[N],lift[N];
int head[M],nxt[N],pre[N],cell[N],nbr[M][27],par[N],sz[N],first[N],linker[N],seen[N];
mt19937 gen;
double R(){return gen()*(1./4294967296.);}
int cid(V a){return int(a.x*(G/L))+G*(int(a.y*(G/L))+G*int(a.z*(G/L)));}
void add(int i){int c=cell[i]=cid(x[i]);pre[i]=-1;nxt[i]=head[c];if(head[c]>=0)pre[head[c]]=i;head[c]=i;}
void removei(int i){if(pre[i]<0)head[cell[i]]=nxt[i];else nxt[pre[i]]=nxt[i];if(nxt[i]>=0)pre[nxt[i]]=pre[i];}
int root(int i){while(par[i]!=i)i=par[i]=par[par[i]];return i;}
void join(int i,int j){i=root(i);j=root(j);if(i==j)return;if(sz[i]<sz[j])swap(i,j);par[j]=i;sz[i]+=sz[j];}
double w,e,p,cut;
vector<pair<int,int>> edges;
bool overlap(V a,int k){
 for(int c:nbr[cid(a)])for(int j=head[c];j!=-1;j=nxt[j])
 if((a-x[j]).near().sq()<1-1e-12 && (k<0||par[j]!=k))return true;
 return false;
}
void contacts(){
 edges.clear();
 for(int i=0;i<N;i++)for(int c:nbr[cell[i]])for(int j=head[c];j!=-1;j=nxt[j])if(i<j){
 double d=(x[i]-x[j]).near().sq();
 if(d<.999999)abort();
 if(d<cut)edges.emplace_back(i,j);
 }
}
// Auxiliary bond update for a hard core + square well. At fixed active
// bonds each cluster may translate freely unless a hard overlap occurs.
void sweep(){
 for(int i=0;i<N;i++)par[i]=i,sz[i]=1,first[i]=-1;
 for(auto [i,j]:edges)if(R()<p)join(i,j);
 for(int i=0;i<N;i++){int k=root(i);linker[i]=first[k];first[k]=i;}
 for(int k=0;k<N;k++)if(first[k]>=0){
 double h=.28/pow(sz[k],.32);
 V v={(R()-.5)*h,(R()-.5)*h,(R()-.5)*h};
 bool ok=true;
 for(int i=first[k];i>=0;i=linker[i])if(overlap((x[i]+v).wrap(),k)){ok=false;break;}
 if(ok)for(int i=first[k];i>=0;i=linker[i]){removei(i);u[i]=u[i]+v;x[i]=u[i].wrap();add(i);}
 }
 contacts();
}
vector<int> adj[N];int q[N];
ofstream out,binfile;
void measure(int t){
 for(int i=0;i<N;i++)adj[i].clear(),seen[i]=0;
 for(auto [i,j]:edges)adj[i].push_back(j),adj[j].push_back(i);
 int big=0,axes=0,wrapped=0;
 for(int k=0;k<N;k++)if(!seen[k]){
 int m=1,mask=0;q[0]=k;seen[k]=1;lift[k]=x[k];
 for(int a=0;a<m;a++){int i=q[a];for(int j:adj[i]){
 V y=lift[i]+(x[j]-x[i]).near();
 if(!seen[j]){seen[j]=1;q[m++]=j;lift[j]=y;}
 else{V r=lift[j]-y;mask|=(abs(r.x)>L/2)+2*(abs(r.y)>L/2)+4*(abs(r.z)>L/2);}
 }}
 big=max(big,m);if(mask)wrapped=max(wrapped,m);axes|=mask;
 }
 double ms=0;V drift={};for(int i=0;i<N;i++)drift=drift+(u[i]-initial[i]);drift=drift*(1./N);
 for(int i=0;i<N;i++)ms+=(u[i]-initial[i]-drift).sq();
 out<<t<<","<<edges.size()<<","<<big<<","<<axes<<","<<wrapped<<","<<ms/N<<endl;
 if(binfile.is_open())binfile.write((char*)u,sizeof u);
}
int main(int argc,char**argv){
 if(argc<6)return 1;
 w=stod(argv[1]);e=stod(argv[2]);gen.seed(stoi(argv[3]));int steps=stoi(argv[4]),stride=stoi(argv[5]);
 string base="runs/"+string(argv[1])+"_"+argv[2]+"_"+argv[3];
 out.open(base+".csv");out<<"sweep,pairs,largest,wrap_mask,largest_wrapped,msd_from_start_d2\n";
 if(argc>6)binfile.open(base+".bin",ios::binary);
 cut=(1+w)*(1+w);assert(1+w<L/G);p=1-exp(-e);
 memset(head,-1,sizeof head);
 for(int c=0;c<M;c++){int n=0;for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++)for(int d=-1;d<=1;d++)
 nbr[c][n++]=(c%G+a+G)%G+G*((c/G%G+b+G)%G+G*((c/G/G+d+G)%G));}
 for(int i=0;i<N;i++){do{x[i]={L*R(),L*R(),L*R()};}while(overlap(x[i],-1));initial[i]=u[i]=x[i];add(i);}
 contacts();measure(0);for(int t=1;t<=steps;t++){sweep();if(t%stride==0)measure(t);}
}
