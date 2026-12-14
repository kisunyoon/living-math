"""Matched-window displacement and cluster analysis. Run in the data directory."""
import csv
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

D = 2.36
HALF = np.array([5, 5, 1.5])
CUTOFFS = [1.3, 1.4, 1.5]
rng = np.random.default_rng(2026)

def cohort(a, b, center, periodic=False):
    """Both endpoints inside the window. Periodic input consists of unwrapped tracks."""
    def local(x):
        return (x % 12 if periodic else x) - center
    include = np.all((abs(local(a)) < HALF) & (abs(local(b)) < HALF), axis=1)
    delta = (b-a)[include]
    delta -= delta.mean(axis=0)
    return local(a)[include], np.sum(delta**2, axis=1)

def weighted_size(points, cutoff):
    i, j = cKDTree(points).query_pairs(cutoff, output_type='ndarray').T
    graph = coo_matrix((np.ones(len(i)), (i,j)), shape=(len(points),len(points)))
    _, labels = connected_components(graph, directed=False)
    sizes = np.bincount(labels)
    return np.mean(sizes[labels])

def measure(sample, origin, lag, data, rows):
    x, sq = data
    count = int(np.ceil(len(x)*.05))
    fast = np.argsort(-sq, kind='stable')[:count]
    draws = [rng.choice(len(x), count, replace=False) for _ in range(20)]
    for r in CUTOFFS:
        null = np.mean([weighted_size(x[idx], r) for idx in draws])
        rows.append([sample, origin, lag, len(x), count, sq.mean()*D**2,
                     r, weighted_size(x[fast], r), null])

def write(name, header, rows):
    with open(name, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

def main():
    raw = np.loadtxt('t19813q.txt.gz')
    frames = [raw[raw[:,3]==t] for t in range(431)]
    def experiment(t, lag):
        a, b = frames[t], frames[t+lag]
        _, i, j = np.intersect1d(a[:,4], b[:,4], return_indices=True)
        return cohort(a[i,:3]/D, b[j,:3]/D, np.array([34,32,6.2])/D)

    rows = []
    exp_times = range(0,421,10)
    def exp_msd(lag):
        return np.mean([experiment(t,lag)[1].mean() for t in exp_times])
    target, short = exp_msd(10), exp_msd(1)
    for t in exp_times:
        measure('experiment',t,10,experiment(t,10),rows)
    records = []
    for seed in [41,42,43]:
        data = np.memmap(f'seed{seed}.bin', dtype=[('step','i4'),('x','f4',(1706,3))], mode='r')
        lookup = dict(zip(data['step'],data['x']))
        for t in range(0,30000,500):
            records.append((seed,t,lookup))
    def sim(rec, lag):
        _,t,m = rec
        return cohort(m[t],m[t+lag],6.,True)
    curve = {lag: np.mean([sim(rec,lag)[1].mean() for rec in records])
             for lag in [*range(1,23),80,90,100]}
    write('msd.csv',['lag_BD_steps','msd_um2'],[(k,v*D**2) for k,v in curve.items()])
    best = min(curve,key=lambda k: abs(curve[k]-target))
    short_steps = np.interp(short,list(curve.values()),list(curve))
    predicted = np.interp(short_steps*10,list(curve),list(curve.values()))
    for rec in records:
        measure(f'BD-{rec[0]}',rec[1],best,sim(rec,best),rows)
    write('windows.csv',['sample','start_frame_or_step','lag','N','n_mobile','msd_um2','cutoff_d','weighted_size','random_size'],rows)
    print('18s MSD, 180s MSD, calibration steps/18s, predicted 180s MSD, selected lag, matched MSD')
    print(short*D**2,target*D**2,short_steps,predicted*D**2,best,curve[best]*D**2)
    for r in CUTOFFS:
        for name in ['experiment','BD-41','BD-42','BD-43']:
            print(r,name,np.mean([row[3:] for row in rows if row[0]==name and row[6]==r],axis=0))
if __name__=='__main__':
    main()
