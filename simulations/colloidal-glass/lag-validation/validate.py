"""Place the public t19813q.txt.gz in this directory or its parent, then run."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from pilot import D, HALF, weighted_size

LAGS=[1,2,5,10,20,50,100]
BDLAGS=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,20,22,25,30,35,40,50,60,70,80,90,100,125,160,250,320,400,500,1000]
SEEDS=[41,42,43]
rows=[]
def measure(a,b,center,periodic):
    p=a%12 if periodic else a
    q=b%12 if periodic else b
    keep=np.all((abs(p-center)<HALF)&(abs(q-center)<HALF),axis=1)
    p=p[keep]
    dx=(b-a)[keep]
    dx-=dx.mean(axis=0)
    sq=dx**2
    count=int(np.ceil(.05*len(p)))
    idx=np.argsort(-sq.sum(1),kind='stable')[:count]
    axes=sq.mean(axis=0)*D**2
    return [len(p),*axes,axes.sum(),weighted_size(p[idx],1.4)]

def record(model,seed,lag,t,res):
    rows.append([model,seed,lag,t,*res])

def experiment():
    src=next(p for p in (Path('t19813q.txt.gz'),Path('../t19813q.txt.gz')) if p.exists())
    raw=np.loadtxt(src)
    frames=[raw[raw[:,3]==i] for i in range(431)]
    for lag in LAGS:
        for t in range(0,431-lag,10):
            a,b=frames[t],frames[t+lag]
            _,i,j=np.intersect1d(a[:,4],b[:,4],return_indices=True)
            record('exp',0,lag,t,measure(a[i,:3]/D,b[j,:3]/D,np.array([34,32,6.2])/D,False))

def simulation(contact,seed):
    data=np.memmap(f'{contact}-seed{seed}.bin',mode='r',dtype=[('step','i4'),('p','f4',(1706,3))])
    lookup=dict(zip(data['step'],data['p']))
    assert len(lookup)==3241 and 30000 in lookup, len(lookup)
    for obs in ['clean','noise']:
        def observed(t):
            p=lookup[t]
            if obs=='noise':
                rng=np.random.default_rng([seed,t,2026])
                p=p+rng.normal(size=p.shape)*np.array([.02,.02,.05])/D
            return p
        model=contact+'_'+obs
        for t in range(0,30000,500):
            a=observed(t)
            for lag in BDLAGS:
                if t+lag<=30000:
                    record(model,seed,lag,t,measure(a,observed(t+lag),6,True))

def summarize():
    frame=pd.DataFrame(rows,columns='model seed lag origin n x y z msd size'.split())
    frame.to_csv('observations.csv.gz',index=False)
    avg=frame.groupby(['model','lag'])[['x','y','z','msd','size']].mean()
    avg.to_csv('curves.csv')
    exp=avg.loc['exp']
    result=[]
    for model in sorted(set(frame.model)-{'exp'}):
        sim=avg.loc[model]
        assert np.all(np.diff(sim.msd)>0)
        scale=np.interp(exp.loc[1,'msd'],sim.msd,sim.index,left=np.nan,right=np.nan)
        for lag,r in exp.iterrows():
            best=(sim.msd-r.msd).abs().idxmin()
            assert sim.msd.min()<=r.msd<=sim.msd.max()
            interp=lambda col: np.interp(lag*scale,sim.index,sim[col],left=np.nan,right=np.nan)
            result.append([model,lag*18,scale,r.msd,r['size'],best,sim.loc[best,'msd'],sim.loc[best,'size'],interp('msd'),interp('size')])
    pd.DataFrame(result,columns='model seconds steps_per_18s exp_msd exp_size matched_step matched_msd matched_size clock_msd clock_size'.split()).to_csv('comparison.csv',index=False)

if __name__=='__main__':
    experiment()
    for contact in ['1.00000','1.03236']:
        for seed in SEEDS:
            simulation(contact,seed)
    summarize()
