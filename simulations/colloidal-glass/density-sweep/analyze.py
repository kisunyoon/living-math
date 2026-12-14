"""Run after sweep. Unit length d, time d²/D0. Float64 analysis of float32 unwrapped paths."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.spatial import Delaunay,cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import sph_harm_y
from itertools import combinations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

n=int(sys.argv[1])
fluid_only="--fluid" in sys.argv
suffix=f"{n}-fluid" if fluid_only else str(n)
duration=96000 if n==1855 else 64000
seeds=[41,42,43,44] if n==1855 else [41,42,43]
densities=[.5,.535,.562,.58]
all_lags=sorted(set([2,5,10,20,40,80,160,320,640,1280]+[k+offset for k in (2000,4000,6000,8000,12000,16000,24000,32000) for offset in [0,640,1280] if k+offset<=duration//2]))
def positions(phi,seed):
    rec=np.memmap(f'{phi:.3f}-{seed}-{n}.bin',mode='r',dtype=[('step','i4'),('p','f4',(n,3))])
    assert rec[-1]['step']==duration
    return dict(zip(rec['step'],rec['p']))
def origins(lag,seed):
    return range(0,expiry[seed]-lag+1,2000)
def displacement(a,b):
    v=b.astype(float)-a
    return v-v.mean(0)
def crystal_fraction(x,L):
    # Local normalized q6 dot product on periodic neighbors closer than 1.4d.
    x=x%L
    i,j=cKDTree(x,boxsize=L).query_pairs(1.4,output_type='ndarray').T
    v=x[j]-x[i];v-=L*np.rint(v/L);r=np.linalg.norm(v,axis=1)
    angle=np.arccos(np.clip(v[:,2]/r,-1,1));azimuth=np.arctan2(v[:,1],v[:,0])
    q=np.zeros((n,13),complex)
    for col,m in enumerate(range(-6,7)):
        harmonic=sph_harm_y(6,m,angle,azimuth)
        np.add.at(q[:,col],i,harmonic);np.add.at(q[:,col],j,harmonic)
    q/=np.maximum(np.linalg.norm(q,axis=1)[:,None],1.e-12)
    bonded=np.einsum('ij,ij->i',q[i].conj(),q[j]).real>.7
    return np.mean(np.bincount(np.r_[i[bonded],j[bonded]],minlength=n)>=7)
curves=[];stats=[];qc=[];rseed=np.random.default_rng(957)
for phi in densities:
    L=(n*np.pi/(6*phi))**(1/3)
    models={seed:positions(phi,seed) for seed in seeds}
    expiry={seed:duration for seed in seeds}
    for seed,f in models.items():
        checks=range(0,duration+1,4000) if fluid_only else [0,duration//2,duration]
        for t in checks:
            solid=crystal_fraction(f[t].astype(float),L)
            qc.append([phi,seed,t,solid])
            if fluid_only and solid>=.05:
                expiry[seed]=max(0,t-4000)
                break
    lags=[lag for lag in all_lags if all(len(origins(lag,seed))>=4 for seed in seeds)]
    if not lags:
        print('Insufficient clean samples at',phi,flush=True)
        continue
    for seed,f in models.items():
        for lag in lags:
            moments=[]
            for t in origins(lag,seed):
                v=displacement(f[t],f[t+lag]);sq=np.sum(v*v,axis=1)
                moments.append([sq.mean(),np.mean(sq*sq),np.mean(v**4)])
            m2,m4,axis4=np.mean(moments,axis=0)
            curves.append([phi,seed,lag,m2,3*m4/(5*m2*m2)-1,3*axis4/m2**2-1])
    part=pd.DataFrame([r for r in curves if r[0]==phi],columns=['phi','seed','lag','msd','alpha','alpha_axis'])
    c=part.groupby('lag').alpha.mean()
    peak=int(c.idxmax())
    chosen=sorted(set([peak,*[int(part[part.seed==seed].set_index('lag').alpha.idxmax()) for seed in seeds],*lags[max(0,lags.index(peak)-1):lags.index(peak)+2]]))
    # Central matching window, same rule as the gallery. For the smaller box use 80% of its width.
    half=np.array([5,5,1.5]) if n==1855 else np.array([.4*L,.4*L,1.5])
    for seed,f in models.items():
        sets={}
        for lag in chosen:
            sets[lag]={}
            for t in origins(lag,seed):
                x=f[t].astype(float)%L-L/2;v=f[t+lag].astype(float)-f[t]
                mask=np.all((abs(x)<half)&(abs(x+v)<half),axis=1)
                delta=v[mask];delta-=delta.mean(0)
                sets[lag][t]=(np.flatnonzero(mask),np.linalg.norm(delta,axis=1))
        # Model-wide thresholds computed below after per-seed handling (pool seeds).
        if seed==seeds[0]:pooled={}
        pooled[seed]=sets
    cache={}
    for lag in chosen:
        threshold=np.quantile(np.concatenate([r for sets in pooled.values() for _,r in sets[lag].values()]),.95)
        for seed,f in models.items():
            for t,(ids,r) in pooled[seed][lag].items():
                fast=ids[r>=threshold]
                if not len(fast):continue
                tag=(seed,t)
                if tag not in cache:
                    simplex=Delaunay(f[t].astype(float)%L).simplices
                    # Centered wrap consistent with x = p%L - L/2.
                    edges=np.unique(np.sort(np.concatenate([simplex[:,[i,j]] for i,j in combinations(range(4),2)]),axis=1),axis=0)
                    # Keep only pairs whose endpoints are both in the start window.
                    start=np.all(abs(f[t].astype(float)%L-L/2)<half,axis=1)
                    cache[tag]=edges[start[edges].all(axis=1)]
                edges=cache[tag]
                def size(mobile):
                    lookup=np.full(n,-1);lookup[mobile]=np.arange(len(mobile))
                    pairs=lookup[edges];i,j=pairs[(pairs>=0).all(axis=1)].T
                    g=coo_matrix((np.ones(len(i)),(i,j)),shape=(len(mobile),)*2)
                    _,labels=connected_components(g,directed=False);sz=np.bincount(labels)
                    return sz@sz/len(mobile)
                value=size(fast)
                null=np.mean([size(rseed.choice(ids,len(fast),replace=False)) for _ in range(8)])
                stats.append([phi,lag,lag==peak,seed,t,len(ids),len(fast),threshold,value,null])
    cache={}
    print(n,phi,peak,c.max(),flush=True)
def write(name,cols,rows):
    d=pd.DataFrame(rows,columns=cols.split());d.to_csv(f'{name}-{suffix}.csv',index=False);return d
curves=write('alpha','phi seed lag msd alpha alpha_axis',curves)
stats=write('clusters','phi lag peak seed start eligible fast threshold size shuffled',stats)
qc=write('structure','phi seed step crystal_fraction',qc)
summary=stats[stats.peak].groupby(['phi','lag','seed'])[['size','shuffled']].mean().reset_index()
summary.to_csv(f'seed-results-{suffix}.csv',index=False)
print(summary.groupby('phi').mean().round(3))
