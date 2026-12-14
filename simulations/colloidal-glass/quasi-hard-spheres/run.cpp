// Overdamped Brownian dynamics. Units: mean diameter, kBT, isolated mean-size diffusivity.
#include <algorithm>
#include <array>
#include <cmath>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using Vec = std::array<double,3>;
using Positions = std::vector<Vec>;
constexpr double pi=3.141592653589793, stiffness=1500, prepDt=0.0001, fineDt=0.000005;
struct System {
    Vec box;
    std::array<int,3> cells;
    std::vector<double> diameter;
    Positions force, wrapped;
    std::vector<std::vector<int>> buckets;
    std::vector<std::pair<int,int>> pairs;
    System(int n,double phi):diameter(n),force(n),wrapped(n) {
        double volume=0;
        for(int i=0;i<n;i++){
            diameter[i]=1+.05*std::sqrt(12.)*(i-(n-1)/2.)/std::sqrt(double(n)*n-1);
            volume+=pi/6*std::pow(diameter[i],3);
        }
        double scale=std::cbrt(volume/(phi*32*32*12));
        box={32*scale,32*scale,12*scale};
        double cutoff=diameter.back()/(1-std::sqrt(pi/(2*stiffness)));
        for(int k=0;k<3;k++)cells[k]=int(box[k]/cutoff);
        buckets.resize(cells[0]*cells[1]*cells[2]);
        auto index=[&](int x,int y,int z){return (x+cells[0])%cells[0]+cells[0]*((y+cells[1])%cells[1]+cells[1]*((z+cells[2])%cells[2]));};
        for(int z=0;z<cells[2];z++)for(int y=0;y<cells[1];y++)for(int x=0;x<cells[0];x++){
            int a=index(x,y,z);
            for(int dz=-1;dz<=1;dz++)for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){
                int b=index(x+dx,y+dy,z+dz); if(a<=b)pairs.emplace_back(a,b);
            }
        }
    }
    void advance(Positions &p,double growth,double dt,std::mt19937 &rng){
        for(auto &bucket:buckets)bucket.clear();
        for(size_t i=0;i<p.size();i++){
            std::array<int,3> c;
            for(int k=0;k<3;k++){
                wrapped[i][k]=p[i][k]-box[k]*std::floor(p[i][k]/box[k]);
                c[k]=std::min(cells[k]-1,int(wrapped[i][k]*cells[k]/box[k]));
            }
            buckets[c[0]+cells[0]*(c[1]+cells[1]*c[2])].push_back(i);
            force[i]={};
        }
        double factor=.5*growth/(1-std::sqrt(pi/(2*stiffness)));
        for(auto [a,b]:pairs)for(int i:buckets[a])for(int j:buckets[b]){
            if(a==b && j<=i)continue;
            Vec diff;double r2=0;
            for(int k=0;k<3;k++){
                double v=wrapped[i][k]-wrapped[j][k];
                diff[k]=v-box[k]*std::nearbyint(v/box[k]);r2+=diff[k]*diff[k];
            }
            double contact=factor*(diameter[i]+diameter[j]);
            if(r2>=contact*contact)continue;
            double coeff=stiffness*(contact/std::sqrt(r2)-1)/(contact*contact);
            for(int k=0;k<3;k++){force[i][k]+=coeff*diff[k];force[j][k]-=coeff*diff[k];}
        }
        std::normal_distribution<double> normal;
        for(size_t i=0;i<p.size();i++){
            double mobility=1/diameter[i],noise=std::sqrt(2*dt*mobility);
            for(int k=0;k<3;k++)p[i][k]+=dt*mobility*force[i][k]+noise*normal(rng);
        }
    }
};
// Replay the preparation checkpoint with an independent, reproducible Brownian noise stream.
int measure(int argc,char**argv){
    if(argc!=9){std::cerr<<"usage: run measure dir age seed phi calibration|record frames steps-per-frame\n";return 1;}
    std::filesystem::path dir=argv[2];int age=std::stoi(argv[3]),seed=std::stoi(argv[4]);
    double phi=std::stod(argv[5]);bool calibration=std::string(argv[6])=="calibration";
    int frames=std::stoi(argv[7]);double stride=std::stod(argv[8]);
    int n;std::ifstream meta(dir/"box.txt");if(!(meta>>n))return 2;
    System sys(n,phi);Positions p(n);
    std::ifstream checkpoint(dir/("origin-"+std::to_string(age)+".bin"),std::ios::binary);
    checkpoint.read(reinterpret_cast<char*>(p.data()),n*sizeof(Vec));if(!checkpoint)return 2;
    const auto initial=p;
    std::seed_seq stream{seed,age,2026};std::mt19937 rng(stream);
    std::string name=std::to_string(age);
    std::ofstream out(dir/((calibration?"cal-":"path-")+name+(calibration?".csv":".bin")),std::ios::binary);
    out<<std::setprecision(12);
    for(int frame=0,step=0;frame<frames;frame++){
        int target=std::lround(frame*stride);
        while(step<target){sys.advance(p,1,fineDt,rng);step++;}
        if(calibration){
            Vec mean{};double sum=0;
            for(int i=0;i<n;i++)for(int k=0;k<3;k++){
                double delta=p[i][k]-initial[i][k];mean[k]+=delta/n;sum+=delta*delta/n;
            }
            for(double m:mean)sum-=m*m;
            out<<step<<","<<sum*2.36*2.36<<"\n";
        }else{
            for(const auto &v:p)for(double x:v){float value=x;out.write(reinterpret_cast<char*>(&value),sizeof(value));}
        }
    }
    return out?0:2;
}
int main(int argc,char**argv){
    if(argc>1 && std::string(argv[1])=="measure")return measure(argc,argv);
    if(argc!=4){std::cerr<<"usage: run phi seed output-directory\n";return 1;}
    double phi=std::stod(argv[1]);int seed=std::stoi(argv[2]);
    std::filesystem::path dir=argv[3];std::filesystem::create_directories(dir);
    int n=std::lround(phi*32*32*12*6/pi/(1+3*.05*.05));
    System sys(n,phi); Positions p(n);std::mt19937 rng(seed);
    std::uniform_real_distribution<double> uniform;
    for(auto &v:p)for(int k=0;k<3;k++)v[k]=uniform(rng)*sys.box[k];
    std::ofstream meta(dir/"box.txt");meta<<std::setprecision(16)<<n;
    for(double L:sys.box)meta<<" "<<L;
    meta<<"\n";
    for(int age=-4000;age<=24450;age++){
        for(int checkpoint:{6000,12000,24000}){
            int offset=age-checkpoint;
            if(offset<0 || offset>450 || offset%150)continue;
            // Save independent measurement branches without altering the preparation path.
            std::ofstream file(dir/("origin-"+std::to_string(age)+".bin"),std::ios::binary);
            for(const auto &v:p)file.write(reinterpret_cast<const char*>(v.data()),sizeof(Vec));
            if(!file)return 2;
        }
        sys.advance(p,std::min(1.,.55+.45*(age+4000)/4000.),prepDt,rng);
    }
}
