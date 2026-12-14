// Overdamped Brownian dynamics in units d=kBT=D0=1. Positions are unwrapped on output.
#include <array>
#include <cmath>
#include <fstream>
#include <random>
#include <vector>
#include <string>
using Vec=std::array<double,3>;
int main(int argc,char** argv){
 if(argc!=3 && argc!=4)return 1;
 const double contact=std::stod(argv[2]);
 const int seed=std::stoi(argv[1]), n=(argc==4?std::stoi(argv[3]):13190), nx=30, ny=30, nz=11;
 const Vec L={32,32,12};
 const double dt=0.0001,noise=std::sqrt(2*dt);
 std::mt19937 rng(seed); std::normal_distribution<double> gaussian; std::uniform_real_distribution<double> uniform(0,1);
 std::vector<Vec> position(n), force(n), wrapped(n);
 std::vector<std::vector<int>> buckets(nx*ny*nz);
 auto cell=[&](int x,int y,int z){return (x+nx)%nx+nx*((y+ny)%ny+ny*((z+nz)%nz));};
 for(auto &p:position)for(int k=0;k<3;k++)p[k]=L[k]*uniform(rng);
 std::ofstream file(std::string(argv[2])+"-seed"+std::to_string(seed)+".bin",std::ios::binary);
 for(int step=-12000;step<=12000;step++){
  if(step>=0 && (step%500<=64)){
   file.write((char*)&step,sizeof(step));
   for(auto p:position)for(double v:p){float s=v;file.write((char*)&s,sizeof(s));}
  }
  double diameter=contact*std::min(1.,0.55+0.45*(step+12000)/4000.);
  for(auto &b:buckets)b.clear();
  for(int i=0;i<n;i++){
   auto &p=wrapped[i];for(int k=0;k<3;k++)p[k]=position[i][k]-L[k]*std::floor(position[i][k]/L[k]);
   buckets[cell(int(p[0]*nx/L[0]),int(p[1]*ny/L[1]),int(p[2]*nz/L[2]))].push_back(i);force[i]={};
  }
  for(int z=0;z<nz;z++)for(int y=0;y<ny;y++)for(int x=0;x<nx;x++){
   int a=cell(x,y,z);
   for(int dz=-1;dz<=1;dz++)for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){
    int b=cell(x+dx,y+dy,z+dz);if(b<a)continue;
    for(int i:buckets[a])for(int j:buckets[b]){
     if(a==b&&j<=i)continue;
     Vec diff;double r2=0;
     for(int k=0;k<3;k++){double v=wrapped[i][k]-wrapped[j][k];diff[k]=v-L[k]*std::nearbyint(v/L[k]);r2+=diff[k]*diff[k];}
     if(r2>=diameter*diameter)continue;
     double coef=1500*(diameter/std::sqrt(r2)-1);
     for(int k=0;k<3;k++){force[i][k]+=coef*diff[k];force[j][k]-=coef*diff[k];}
    }
   }
  }
  for(int i=0;i<n;i++)for(int k=0;k<3;k++)position[i][k]+=dt*force[i][k]+noise*gaussian(rng);
 }
}
