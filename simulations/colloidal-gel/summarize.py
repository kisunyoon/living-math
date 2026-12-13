from analyze import *
import csv,json,base64,math
from pathlib import Path
def sf(x):
 # CIC assignment, first 10 shells in units of 2 pi/L
 n=48
 a=x%L*(n/L); i=a.astype(int); f=a-i
 grid=np.zeros((n,n,n))
 for p in np.ndindex(2,2,2):
  np.add.at(grid,tuple(((i+p)%n).T),np.prod(np.where(p,f,1-f),axis=1))
 S=abs(np.fft.fftn(grid))**2/N
 h=np.arange(-10,11)
 r=np.sqrt(sum(v*v for v in np.ix_(h,h,h))).ravel().round().astype(int)
 vals=S[np.ix_(h,h,h)].ravel()/np.prod(np.sinc(np.stack(np.meshgrid(h,h,h,indexing='ij'))/n)**4,axis=0).ravel()
 return (np.bincount(r,weights=vals)/np.maximum(1,np.bincount(r)))[1:11]
def process(path):
 base=path.stem
 w,e,seed=map(float,base.split('_'))
 a=np.loadtxt(path,delimiter=',',skiprows=1)
 if len(a)!=121:return
 meta=Path('data/'+base+'.json')
 if meta.exists():return
 traj=np.memmap(path.with_suffix('.bin'),dtype=np.float64,mode='r',shape=(121,N,3))
 stride=int(a[1,0])
 print('Processing',base,flush=True)
 data=[]; movie=[]
 for j in range(121):
  x=traj[j]
  if j%3==0:
   largest,cc,count=nearby(x,1+w)
   assert count==a[j,1] and largest==a[j,2],(count,largest,j,a[j])
   mass=np.bincount(cc)[cc]
   # 36 bits of position, 4 bits of logarithmic cluster mass
   v=np.floor(x%L*(4096/L)).astype('uint64')
   col=np.minimum(15,np.ceil(1.4*np.log2(mass))).astype('uint64')
   z=v[:,0]+(v[:,1]<<12)+(v[:,2]<<24)+(col<<36)
   movie.append(z.astype('<u8').view('uint8').reshape(-1,8)[:,:5].tobytes())
  span=spans(x,1.16)
  data.append([int(a[j,0]),int(a[j,2]),int(a[j,3]),span])
 end=traj[120]
 # centre-of-mass corrected MSD averaged across late time origins
 lags=[1,2,4,8,16,30]
 def msd(k):
  v=traj[60+k:121:3]-traj[60:121-k:3]
  v-=v.mean(1,keepdims=True)
  return float((v*v).sum(2).mean())
 ms=[msd(k) for k in lags]
 shells=np.array([sf(traj[j]) for j in [0,30,60,90,120]])
 b2=1-((1+w)**3-1)*math.expm1(e)
 details=dict(name=base,w=w,e=e,seed=int(seed),b2=b2,curve=data,msd=ms,lags=[k*stride for k in lags],sq=shells.tolist(),end116=int(nearby(end,1.16)[0]),z=round(2*a[-1,1]/N,3))
 Path('data/'+base+'.b64').write_bytes(base64.b64encode(b''.join(movie)))
 meta.write_text(json.dumps(details))
 print(base,data[-1],ms,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 for p in sorted(Path('runs').glob('0*.csv')): process(p)
