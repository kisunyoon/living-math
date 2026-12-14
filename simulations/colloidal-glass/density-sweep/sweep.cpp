// Overdamped free-draining BD. A Verlet list only accelerates the gallery's pair force.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
#include <utility>
#include <string>
using Vec=std::array<double,3>;
int main(int argc,char**argv){
 if(argc!=5)return 1;
 const double phi=std::stod(argv[1]), d=1.03236,dt=.0001,skin=.32;
 const int seed=std::stoi(argv[2]),n=std::stoi(argv[3]), production=std::stoi(argv[4]);
 const double L=std::cbrt(n*std::acos(-1.)/(6*phi));
 const int cells=int(L/(d+skin));
 auto cell=[&](int x,int y,int z){return (x+cells)%cells+cells*((y+cells)%cells+cells*((z+cells)%cells));};
 std::vector<Vec> p(n),ref(n),force(n),wrapped(n);
 std::vector<std::pair<int,int>> pairs;
 std::vector<std::vector<int>> buckets(cells*cells*cells);
 std::mt19937 rng(seed);std::normal_distribution<double> gaussian;
 std::uniform_real_distribution<double> uniform(0,L);
 for(auto &v:p)for(double &x:v)x=uniform(rng);
 std::string name=std::string(argv[1])+"-"+argv[2]+"-"+argv[3]+".bin";
 FILE* file=fopen(name.c_str(),"wb");if(!file)return 2;
 const int warm=24000;
 const std::vector<int> offsets={0,2,5,10,20,40,80,160,320,640,1280};
 for(int t=-warm;t<=production;t++){
   if(t>=0 && std::binary_search(offsets.begin(),offsets.end(),t%2000)){
     fwrite(&t,sizeof(t),1,file);
     for(auto &v:p){std::array<float,3> a={float(v[0]),float(v[1]),float(v[2])};fwrite(a.data(),sizeof(float),3,file);}
   }
   bool rebuild=t==-warm;
   for(int i=0;i<n;i++){double ds=0;for(int k=0;k<3;k++){
     double x=p[i][k];wrapped[i][k]=x-L*std::floor(x/L);
     ds+=(x-ref[i][k])*(x-ref[i][k]);}rebuild|=ds>=skin*skin/4;}
   if(rebuild){
     ref=p;pairs.clear();for(auto &b:buckets)b.clear();
     for(int i=0;i<n;i++){const auto &w=wrapped[i];buckets[cell(int(w[0]*cells/L),int(w[1]*cells/L),int(w[2]*cells/L))].push_back(i);}
     for(int z=0;z<cells;z++)for(int y=0;y<cells;y++)for(int x=0;x<cells;x++){
       int a=cell(x,y,z);
       for(int dz=-1;dz<=1;dz++)for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){
         int b=cell(x+dx,y+dy,z+dz);if(b<a)continue;
         for(int i:buckets[a])for(int j:buckets[b]){if(a==b&&j<=i)continue;
           double r2=0;for(int k=0;k<3;k++){double v=wrapped[i][k]-wrapped[j][k];v-=L*std::nearbyint(v/L);r2+=v*v;}
           if(r2<(d+skin)*(d+skin))pairs.emplace_back(i,j);
         }
       }
     }
   }
   const double diameter=d*std::min(1.,.55+.45*(t+warm)/4000.);
   std::fill(force.begin(),force.end(),Vec{});
   for(auto [i,j]:pairs){Vec diff;double r2=0;
     for(int k=0;k<3;k++){double v=wrapped[i][k]-wrapped[j][k];diff[k]=v-L*std::nearbyint(v/L);r2+=diff[k]*diff[k];}
     if(r2>=diameter*diameter)continue;
     double coef=1500*(diameter/std::sqrt(r2)-1);
     for(int k=0;k<3;k++){force[i][k]+=coef*diff[k];force[j][k]-=coef*diff[k];}
   }
   for(int i=0;i<n;i++)for(int k=0;k<3;k++)p[i][k]+=dt*force[i][k]+std::sqrt(2*dt)*gaussian(rng);
 }
 return fclose(file)!=0;
}
