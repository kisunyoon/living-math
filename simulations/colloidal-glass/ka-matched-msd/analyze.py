"""Reanalyze Weeks coordinates and KA snapshots with the same clustering pipeline."""
from pathlib import Path
from itertools import combinations
import numpy as np
import pandas as pd
from scipy.spatial import Delaunay
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

D=2.36
HALF=np.array([5.,5.,1.5])
def cohort(p,ids,v,types,group,velocity=None):
    """p is the full starting cloud; v corresponds to ids with two observed endpoints."""
    x=p[ids]
    keep=np.all((abs(x)<HALF)&(abs(x+v)<HALF),1)
    if group=='A':keep &= types[ids]==1
    ids,v=ids[keep],v[keep]
    dv=v-v.mean(0)
    speed=np.linalg.norm(dv,axis=1)
    cos0=np.nan
    if velocity is not None:
        u=velocity[ids].astype(float);u-=u.mean(0)
        cos0=np.einsum('ij,ij->',u,dv)/np.sqrt((u*u).sum()*(dv*dv).sum())
    return ids,speed,(speed**2).mean(),cos0
def exp_data():
    path=next(p for p in [Path('t19603q.txt.gz'),Path('../glass/t19603q.txt.gz')] if p.exists())
    raw=np.loadtxt(path);frames={t:raw[raw[:,3]==t] for t in range(0,424,14)}
    for t in range(0,424,14):
        a=frames[t];b=raw[raw[:,3]==t+56]
        _,i,j=np.intersect1d(a[:,4],b[:,4],return_indices=True)
        p=(a[:,:3]-[34,32,5.8])/D
        yield 0,t,p,cohort(p,i,(b[j,:3]-a[i,:3])/D,None,'all')
def triangulate(p):
    q=Delaunay(p).simplices
    return np.unique(np.sort(np.concatenate([q[:,[i,j]] for i,j in combinations(range(4),2)]),axis=1),axis=0)
def size(edges,mobile,n):
    if not len(mobile):return np.nan
    labels=np.full(n,-1);labels[mobile]=np.arange(len(mobile))
    pairs=labels[edges];i,j=pairs[np.all(pairs>=0,axis=1)].T
    graph=coo_matrix((np.ones(len(i)),(i,j)),shape=(len(mobile),)*2)
    _,components=connected_components(graph,directed=False)
    sizes=np.bincount(components)
    return sizes@sizes/len(mobile)
def measure(name,group,data,lag,kind,cache):
    cutoff=np.quantile(np.concatenate([obs[1] for _,_,_,obs in data]),.95)
    rows=[]
    for seed,t,p,(ids,r,msd,corr) in data:
        if (seed,t) not in cache:cache[seed,t]=triangulate(p)
        edges=cache[seed,t]
        edges=edges[np.all(np.isin(edges,ids),1)]
        mobile=ids[r>=cutoff]
        rnd=np.random.default_rng([seed,t,9105])
        null=[size(edges,rnd.choice(ids,len(mobile),replace=False),len(p)) for _ in range(12)]
        rows.append([name,group,kind,lag,seed,t,len(ids),len(mobile),msd,cutoff,size(edges,mobile,len(p)),np.mean(null),corr])
    return rows
def ka_data(files,lag,group):
    for seed,(x,v0,types,L) in files.items():
        for t,traj in enumerate(x):
            p=traj[0].astype(float)%L-L/2
            k=int(np.floor(lag))
            dr=traj[k].astype(float)-traj[0];dr-=L*np.rint(dr/L)
            if lag!=k:
                step=traj[k+1].astype(float)-traj[k];step-=L*np.rint(step/L)
                dr+=(lag-k)*step
            yield seed,t,p,cohort(p,np.arange(len(p)),dr,types,group,v0[t])
def matched_fraction(fs,low,high,group,target):
    # Interpolate positions over only one integration timestep; crop after interpolation.
    a,b=low,high
    for _ in range(18):
        t=(a+b)/2
        m=np.mean([obs[2] for *_,obs in ka_data(fs,t,group)])
        if m<target:a=t
        else:b=t
    return (a+b)/2

def main():
    exp=list(exp_data());target=np.mean([obs[2] for _,_,_,obs in exp])
    rows=measure('experiment','all',exp,56,'target',{})
    quality=[];curves=[]
    for index in range(3):
        fs={}
        for seed in (41,42,43):
            z=np.load(f'run-{index}-{seed}/paths.npz')
            fs[seed]=(z['paths'],z['vel'],z['types'],float(z['L']))
            temperature=float(z['T']);prep=z['prep'];prod=z['production']
            quality.append([temperature,seed,len(prep)*12,prep[-1,1],prod[:,0].mean(),prod[:,2].mean(),np.ptp(prod[:,3]),prod[-6:,1].mean()-prod[:6,1].mean()])
        cache={}
        for group in ['all','A']:
            # Inspect the whole discrete lag grid. Lag choice is blind to cluster size.
            curve={k:np.mean([obs[2] for _,_,_,obs in ka_data(fs,k,group)]) for k in range(1,49)}
            curves.extend([temperature,group,k,m] for k,m in curve.items())
            high=next(k for k,m in curve.items() if m>=target)
            low=high-1
            assert low>=1 and curve[low]<target
            nearest=min([low,high],key=lambda k:abs(curve[k]-target))
            exact=matched_fraction(fs,low,high,group,target)
            rows.extend(measure(temperature,group,list(ka_data(fs,exact,group)),exact,'matched',cache))
            for k in [low,high]:
                rows.extend(measure(temperature,group,list(ka_data(fs,k,group)),k,'nearest' if k==nearest else 'bracket',cache))
    pd.DataFrame(quality,columns='T seed monitored_NVT_tau Fs_final production_T production_P NVE_energy_range_per_particle PE_late_minus_early'.split()).to_csv('quality.csv',index=False)
    pd.DataFrame(curves,columns='T group step MSD'.split()).to_csv('curves.csv',index=False)
    df=pd.DataFrame(rows,columns='source group kind lag seed origin N fast MSD cutoff size random_size displacement_velocity_corr'.split())
    df.to_csv('observations.csv',index=False)
    out=df.groupby(['source','group','kind','lag'],sort=False)[['MSD','size','random_size','displacement_velocity_corr','N','fast']].mean()
    out.to_csv('summary.csv');print(out.round(5))
if __name__=='__main__':main()
