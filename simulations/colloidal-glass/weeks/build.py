"""Reclassify the archived gallery trajectories with Weeks et al., Science (2000), note 29."""
import argparse
import base64
import csv
import gzip
import json
from collections import Counter
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import Delaunay
from scipy.spatial.distance import pdist

out = Path(__file__).resolve().parent
root = out.parent
parser = argparse.ArgumentParser()
for key in ('experiment','small','large','ka'):
    parser.add_argument('--'+key, type=Path, required=True)
args = parser.parse_args()
def asset(name):
    return json.loads(gzip.decompress((root/(name+'-v2.dat')).read_bytes()))
paired = asset('paired')
large = asset('full-bd')
molecular = asset('ka')
diameter = 2.36
crop = np.array([5.,5.,1.5])
raw = np.loadtxt(args.experiment)
lower, upper = raw[:,:3].min(axis=0),raw[:,:3].max(axis=0)
raw = raw[np.argsort(raw[:,3],kind='stable')]
frames = np.split(raw,np.cumsum(np.bincount(raw[:,3].astype(int)))[:-1])
frames = [f[np.argsort(f[:,4])] for f in frames]
xyz = np.full((len(frames),int(raw[:,4].max())+1,3),np.nan)
for t,f in enumerate(frames):
    xyz[t,f[:,4].astype(int)] = f[:,:3]

def experiment():
    for t in range(0,424,14):
        f = frames[t]
        cloud = (f[:,:3]-[34,32,5.8])/diameter
        eligible = np.flatnonzero(np.isfinite(xyz[t+56,f[:,4].astype(int),0]))
        paths = xyz[t:t+57,f[eligible,4].astype(int)]
        paths = (paths-[34,32,5.8])/diameter
        yield 0,t,cloud,eligible,paths

def brownian(full):
    n,box,folder,lag = ((13190,np.array([32,32,12]),args.large,large['summary']['lag'])
                        if full else (1855,np.array([12,12,12]),args.small,paired['lag']))
    half = (upper-lower)/(2*diameter)
    center = ((upper+lower)/2-[34,32,5.8])/diameter
    for seed in (41,42,43):
        file = np.memmap(folder/f'1.03236-seed{seed}.bin',mode='r',dtype=[('t','<i4'),('p','<f4',(n,3))])
        run = dict(zip(file['t'],file['p']))
        for t in range(0,12000,500):
            start = run[t]
            cloud = start%box-box/2
            ids = np.flatnonzero(np.all(abs(cloud)<=half,axis=1)) if full else np.arange(n)
            cloud = cloud[ids]
            paths = cloud+np.array([(run[t+k][ids]-start[ids]) for k in range(lag+1)])
            eligible = np.flatnonzero(np.all(abs(paths[-1])<=half,axis=1)) if full else np.arange(n)
            if full:
                cloud = cloud+center
                paths = paths+center
            yield seed,t,cloud,eligible,paths[:,eligible]

def lj(state,lag):
    for seed in (41,42,43):
        with np.load(args.ka/f'run-{state}-{seed}/paths.npz') as z:
            box=float(z['L']); runs=z['paths']
        for origin,trajectory in enumerate(runs):
            k=int(lag)
            traj=trajectory[:k+2].astype(float)
            cloud=traj[0]%box-box/2
            disp=traj-traj[0]
            disp-=box*np.rint(disp/box)
            end=disp[k]+(lag-k)*(disp[k+1]-disp[k])
            paths=cloud+np.concatenate((disp[:k+1],end[None]))
            yield seed,origin*1000,cloud,np.arange(len(cloud)),paths

def mobility(paths,scale):
    values=[]
    for track in paths.transpose(1,0,2):
        valid=track[np.isfinite(track[:,0])]
        values.append(np.sqrt(pdist(valid,'sqeuclidean').max())*scale)
    return np.array(values)

def groups(tetra,eligible,fast):
    lookup=np.full(tetra.max()+1,-1)
    lookup[eligible[fast]]=np.arange(len(fast))
    tri=lookup[tetra]
    pairs=np.concatenate([tri[:,[i,j]] for i,j in combinations(range(4),2)])
    edges=np.unique(np.sort(pairs[(pairs>=0).all(axis=1)],axis=1),axis=0)
    graph=coo_matrix((np.ones(len(edges)),edges.T),shape=(len(fast),len(fast)))
    _,component=connected_components(graph,directed=False)
    sizes=np.bincount(component)
    labels=np.zeros(len(eligible),int)
    labels[fast]=1+np.argsort(np.argsort(-sizes,kind='stable'))[component]
    degree=np.bincount(edges.ravel(),minlength=len(fast))
    histogram=Counter(degree[sizes[component]>=15].tolist())
    return labels,fast[edges],sizes,histogram

rows=[]; histograms=[]; overlays={}; summaries={}
def analyze(key,windows,old,scale,cropped):
    sampled={s['time']:s for s in old['scenes']}
    records=[];pool=[];degree_counts=Counter()
    for seed,t,cloud,eligible,paths in windows:
        amplitude=mobility(paths,scale)
        pool.append(amplitude)
        keep=np.all((abs(paths[0])<crop)&(abs(paths[-1])<crop),axis=1) if cropped else np.ones(len(eligible),bool)
        selected=seed in (0,41) and t in sampled
        if selected:
            # Check ID order, view and endpoints against the archived movie.
            s=sampled[t];n=len(s['labels'])
            coord=np.frombuffer(base64.b64decode(s['track']),'<i2').reshape(-1,n,3).astype(int).cumsum(axis=0)
            assert paths[:,keep].shape==coord.shape
            assert np.max(abs(coord[[0,-1]]*.001-paths[[0,-1]][:,keep]))<.00051
        tetra=Delaunay(cloud).simplices
        records.append((seed,t,tetra,eligible[keep],amplitude[keep],selected))
    threshold=float(np.quantile(np.concatenate(pool),.95))
    scenes=[];measurements=[]
    for seed,t,tetra,eligible,amplitude,selected in records:
        fast=np.flatnonzero(amplitude>=threshold)
        labels,edges,sizes,hist=groups(tetra,eligible,fast)
        degree_counts.update(hist)
        row=dict(source=key,seed=seed,start=t,tracked=len(eligible),fast=len(fast),
                 largest=int(sizes.max(initial=0)),weighted=float(sizes@sizes/len(fast)) if len(fast) else None)
        rows.append(row);measurements.append(row)
        if selected:
            scenes.append(dict(time=t,labels=labels.tolist(),edges=edges.tolist()))
    assert len(scenes)==3
    values=np.array([r['largest'] for r in measurements]);counts=[r['weighted'] for r in measurements if r['weighted'] is not None]
    summaries[key]=dict(threshold=threshold,windows=len(values),median=float(np.median(values)),
                        maximum=int(max(values)),at15=int(sum(values>=15)),weighted=float(np.mean(counts)))
    for degree,count in sorted(degree_counts.items()):
        histograms.append(dict(source=key,fast_neighbors=degree,count=count,
                               probability=count/degree_counts.total()))
    overlays[key]=scenes
    print(key,summaries[key],flush=True)

analyze('field',experiment(),asset('field'),diameter,False)
analyze('experiment',experiment(),paired['groups']['experiment'],diameter,True)
analyze('bd',brownian(False),paired['groups']['bd'],diameter,True)
analyze('full_bd',brownian(True),large,diameter,False)
for state,temp in enumerate(['0.5495','0.4795','0.451']):
    analyze(temp,lj(state,molecular[temp]['lag']),molecular[temp],1.,True)

for filename,records in [('windows.csv',rows),('figure5d.csv',histograms)]:
    with (out/filename).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=records[0]);writer.writeheader();writer.writerows(records)
(out/'summary.json').write_text(json.dumps(summaries,indent=2)+'\n')
payload=json.dumps(dict(stats=summaries,scenes=overlays),separators=(',',':')).encode()
(root/'weeks-v2.dat').write_bytes(gzip.compress(payload,mtime=0))
