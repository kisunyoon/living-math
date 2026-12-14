"""Analyze the aged phi=0.596 recording and fresh Brownian trajectories."""
import argparse
import base64
import csv
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.spatial import Delaunay, cKDTree
from scipy.special import sph_harm_y

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parent/'weeks'))
from metrics import mobility, groups

D = 2.36
BOX = np.array([32.,32.,12.])
N = round(.596 * 6 * np.prod(BOX) / np.pi)
LAG = 25
SEEDS = (41,42,43)
STEPS = range(0,12000,500)

def write_csv(name, records, fields):
    with (OUT/name).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

def msd(displacement):
    centered=displacement-displacement.mean(axis=0)
    return float((centered**2).sum(axis=1).mean()*D**2)

def encode(start, paths, labels, edges):
    coords=np.rint(np.nan_to_num(paths,nan=-30.)*1000).astype('<i2')
    coords[1:]=np.diff(coords,axis=0)
    return dict(time=start, fraction=np.linspace(0,1,len(paths)).tolist(), labels=labels.tolist(),
                edges=edges.tolist(), track=base64.b64encode(coords.tobytes()).decode())

def analyze(name, windows, chosen):
    measurements=[]
    for seed,start,cloud,ids,paths in windows:
        selected=(seed,start) in chosen
        measurements.append((seed,start,Delaunay(cloud).simplices,ids,mobility(paths,D),
                             msd(paths[-1]-paths[0]), paths if selected else None))
    threshold=float(np.quantile(np.concatenate([w[4] for w in measurements]),.95))
    rows=[]; scenes=[]; neighbors=Counter()
    for seed,start,tetra,ids,span,mean_square,paths in measurements:
        fast=np.flatnonzero(span>=threshold)
        labels,edges,sizes,counts=groups(tetra,ids,fast)
        neighbors.update(counts)
        rows.append(dict(source=name,seed=seed,start=start,tracked=len(ids),fast=len(fast),
                         largest=int(sizes.max(initial=0)),weighted=float(sizes@sizes/len(fast)) if len(fast) else None,
                         MSD_um2=mean_square))
        if paths is not None:
            scenes.append(encode(start,paths,labels,edges))
    maxima=np.array([r['largest'] for r in rows])
    stats=dict(windows=len(rows),msd=np.mean([r['MSD_um2'] for r in rows]),threshold=threshold,
               median=float(np.median(maxima)),maximum=int(maxima.max()),at15=int(sum(maxima>=15)),
               weighted=np.mean([r['weighted'] for r in rows if r['weighted'] is not None]))
    assert len(scenes)==3
    return dict(scenes=scenes,stats=stats),rows,neighbors

def crystal_fraction(x,L):
    # Local normalized q6 dot product on periodic neighbors closer than 1.4d.
    n=len(x)
    x=x.astype(float)%L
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

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('recording',type=Path)
    parser.add_argument('runs',type=Path)
    args=parser.parse_args()
    data=np.loadtxt(args.recording)
    lower=data[:,:3].min(axis=0);upper=data[:,:3].max(axis=0)
    half=(upper-lower)/(2*D)
    data[:,:3]=(data[:,:3]-(upper+lower)/2)/D
    times=data[:,3].astype(int)
    data=data[np.argsort(times,kind='stable')]
    frames=np.split(data,np.cumsum(np.bincount(times))[:-1])
    frames=[f[np.argsort(f[:,4])] for f in frames]
    origins=list(range(0,len(frames)-LAG,6))
    def experimental():
        for start in origins:
            f=frames[start]
            ids,i,_=np.intersect1d(f[:,4],frames[start+LAG][:,4],return_indices=True)
            paths=np.full((LAG+1,len(ids),3),np.nan)
            for k in range(LAG+1):
                later=frames[start+k]
                _,ii,jj=np.intersect1d(ids,later[:,4],return_indices=True)
                paths[k,ii]=later[jj,:3]
            yield 0,start,f[:,:3],i,paths
    chosen=[(0,origins[i]) for i in (0,len(origins)//2,-1)]
    exp,exp_rows,exp_hist=analyze('experiment',experimental(),chosen)
    print('Experiment',exp['stats'],flush=True)
    runs={}
    dtype=[('step','<i4'),('p','<f4',(N,3))]
    for seed in SEEDS:
        record=np.memmap(args.runs/f'1.03236-seed{seed}.bin',mode='r',dtype=dtype)
        assert np.array_equal(record['step'],[i for i in range(12001) if i%500<=64])
        runs[seed]=dict(zip(record['step'],record['p']))
    def cohort(seed,start,lag):
        run=runs[seed];p=run[start]
        wrapped=p%BOX-BOX/2
        observed=np.flatnonzero((abs(wrapped)<=half).all(axis=1))
        cloud=wrapped[observed]
        displacement=(run[start+lag][observed]-p[observed]).astype(float)
        ids=np.flatnonzero((abs(cloud+displacement)<=half).all(axis=1))
        return observed,cloud,ids,displacement[ids]
    order=[dict(seed=s,step=t,crystal_like_fraction=crystal_fraction(runs[s][t],BOX)) for s in SEEDS for t in (0,6000,12000)]
    write_csv('structure.csv',order,order[0].keys())
    target=exp['stats']['msd'];previous=0.
    for lag in range(1,65):
        current=np.mean([msd(cohort(s,t,lag)[-1]) for s in SEEDS for t in STEPS])
        if current>=target:
            if lag>1 and abs(previous-target)<abs(current-target):
                lag-=1
            break
        previous=current
    else:
        raise ValueError('MSD match outside saved lag range')
    def simulated():
        for seed in SEEDS:
            run=runs[seed]
            for start in STEPS:
                observed,cloud,ids,_=cohort(seed,start,lag)
                idx=observed[ids]
                paths=cloud[ids]+np.array([run[start+k][idx]-run[start][idx] for k in range(lag+1)])
                yield seed,start,cloud,ids,paths
    sim,sim_rows,sim_hist=analyze('brownian',simulated(),[(41,0),(41,6000),(41,11500)])
    print('Simulation',sim['stats'],'lag',lag,flush=True)
    rows=exp_rows+sim_rows
    write_csv('windows.csv',rows,rows[0].keys())
    neighbor_rows=[dict(source=key,fast_neighbors=n,count=count,probability=count/h.total())
                   for key,h in [('experiment',exp_hist),('brownian',sim_hist)] for n,count in sorted(h.items())]
    write_csv('figure5d.csv',neighbor_rows,['source','fast_neighbors','count','probability'])
    summary=dict(phi=.596,particles=N,frameSeconds=120,experimentLag=LAG,modelLag=lag,half=half.tolist(),
                 experiment=exp['stats'],simulation=sim['stats'])
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    for filename,group in [('glass-exp',exp),('glass-bd',sim)]:
        payload=json.dumps(dict(**group,summary=summary),separators=(',',':')).encode()
        (OUT.parent/(filename+'-v2.dat')).write_bytes(gzip.compress(payload,mtime=0))
if __name__=='__main__':
    main()
