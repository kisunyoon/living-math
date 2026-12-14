"""Build the full-field comparison from three BD runs and the public confocal recording."""
import base64
import csv
import gzip
import json
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import Delaunay

DIAMETER = 2.36  # micrometers
BOX = np.array([32., 32., 12.])
N = 13190
ORIGINS = range(0, 12000, 500)
SEEDS = (41, 42, 43)
ROOT = Path(__file__).resolve().parent
dtype = np.dtype([('step', '<i4'), ('position', '<f4', (N, 3))])
raw = np.loadtxt('t19603q.txt.gz', usecols=(0, 1, 2))
low, high = raw.min(axis=0), raw.max(axis=0)
half = (high - low) / (2 * DIAMETER)
# The existing experimental movie uses this microscopy coordinate origin.
center = ((high + low) / 2 - [34, 32, 5.8]) / DIAMETER
del raw

with (ROOT.parent / 'windows.csv').open() as f:
    experimental = [r for r in csv.DictReader(f) if r['source'] == 'field']
target = np.mean([float(r['MSD_um2']) for r in experimental])
runs = {}
for seed in SEEDS:
    trajectory = np.memmap(f'1.03236-seed{seed}.bin', dtype=dtype, mode='r')
    expected = [k for k in range(12001) if k % 500 <= 64]
    assert np.array_equal(trajectory['step'], expected)
    runs[seed] = {int(frame['step']): frame['position'] for frame in trajectory}

def visible(seed, start, lag):
    run = runs[seed]
    initial = run[start]
    x = initial % BOX - BOX / 2
    present = np.flatnonzero(np.all(abs(x) <= half, axis=1))
    delta = run[start + lag][present] - initial[present]
    eligible = np.flatnonzero(np.all(abs(x[present] + delta) <= half, axis=1))
    disp = delta[eligible].astype(float)
    distance = DIAMETER * np.linalg.norm(disp - disp.mean(axis=0), axis=1)
    return x[present], present, eligible, distance

origins = [(seed, start) for seed in SEEDS for start in ORIGINS]
def average_msd(lag):
    return np.mean([np.mean(visible(s,t,lag)[-1]**2) for s,t in origins])

# Pick the nearest measured timestep from the bracket in the initial rising MSD.
prior = 0.
for lag in range(1, 65):
    current = average_msd(lag)
    if current >= target:
        if target - prior < current - target:
            lag -= 1
        break
    prior = current
else:
    raise RuntimeError('Target MSD exceeds saved short-time trajectories')

distances = [visible(s,t,lag)[-1] for s,t in origins]
threshold = float(np.quantile(np.concatenate(distances), .95))
rows, scenes = [], []
for seed,start in origins:
    x, present, eligible, distance = visible(seed,start,lag)
    fast = np.flatnonzero(distance >= threshold)
    # Include all initially visible particles in the open triangulation.
    lookup = np.full(len(x), -1)
    lookup[eligible[fast]] = np.arange(len(fast))
    tri = lookup[Delaunay(x).simplices]
    pairs = np.concatenate([tri[:, [i,j]] for i,j in combinations(range(4),2)])
    edges = np.unique(np.sort(pairs[(pairs >= 0).all(axis=1)],axis=1),axis=0)
    graph = coo_matrix((np.ones(len(edges)),edges.T),shape=(len(fast),len(fast)))
    _, labels = connected_components(graph,directed=False)
    sizes = np.bincount(labels)
    rows.append(dict(source='full_bd',seed=seed,start=start,tracked=len(eligible),
                     fast=len(fast),largest=int(sizes.max(initial=0)),
                     weighted_size=float(sizes @ sizes / max(1,len(fast))),
                     MSD_um2=float(np.mean(distance**2))))
    if seed==41 and start in (0,6000,11500):
        run=runs[seed]; ids=present[eligible]
        track=np.array([x[eligible]+center+(run[start+k][ids]-run[start][ids]) for k in range(lag+1)])
        coords=np.rint(track*1000).astype('<i2')
        coords[1:]=np.diff(coords,axis=0)
        groups=np.zeros(len(ids),int)
        groups[fast]=1+np.argsort(np.argsort(-sizes,kind='stable'))[labels]
        assert np.count_nonzero(groups==1)==rows[-1]['largest']
        scenes.append(dict(time=start,labels=groups.tolist(),edges=fast[edges].tolist(),
                           fraction=np.linspace(0,1,lag+1).tolist(),
                           track=base64.b64encode(coords.tobytes()).decode()))

def stats(records):
    largest=np.array([int(r['largest']) for r in records])
    return dict(windows=len(records),msd=float(np.mean([float(r['MSD_um2']) for r in records])),
                median=float(np.median(largest)),maximum=int(largest.max()),
                minimum=int(largest.min()),at86=int(sum(largest>=86)),
                weighted=float(np.mean([float(r['weighted_size']) for r in records])))

with (ROOT/'windows.csv').open('w', newline='') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0].keys())
    writer.writeheader();writer.writerows(experimental+rows)
summary=dict(particles=N,box=BOX.tolist(),field=(2*half).tolist(),lag=lag,
             threshold=threshold,experiment=stats(experimental),simulation=stats(rows),
             seeds={s:stats([r for r in rows if r['seed']==s]) for s in SEEDS})
(ROOT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
asset=dict(summary=summary,scenes=scenes)
(ROOT.parent/'full-bd-v2.dat').write_bytes(gzip.compress(json.dumps(asset,separators=(',',':')).encode(),mtime=0))
print(json.dumps(summary,indent=2))
