"""Prepare, calibrate and analyze the two states. Model time units are d²/D0."""
import argparse
import csv
import gzip
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.spatial import Delaunay
import importlib.util

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('aged_analysis', HERE.parent/'aged-glass'/'analyze.py')
aged = importlib.util.module_from_spec(spec)
spec.loader.exec_module(aged)
crystal_fraction, encode, groups, mobility, msd = aged.crystal_fraction, aged.encode, aged.groups, aged.mobility, aged.msd

D = 2.36
SEEDS = (41, 42, 43)
AGES = (6000, 12000, 24000)
OFFSETS = (0, 150, 300, 450)
FINE_DT = 5e-6
PREP_DT = 1e-4
STATES = {'field': (.562, 18, 56), 'glass': (.596, 120, 25)}


def save_csv(path, rows):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(rows)


def experimental_curve(file, state):
    _, seconds, lag = STATES[state]
    raw = np.loadtxt(file)
    half = np.ptp(raw[:, :3], axis=0) / (2*D)
    xyz = np.full((int(raw[:, 3].max())+1, int(raw[:, 4].max())+1, 3), np.nan)
    xyz[raw[:, 3].astype(int), raw[:, 4].astype(int)] = raw[:, :3]/D
    origins = range(0, 421, 14) if state == 'field' else range(0, len(xyz)-lag, 6)
    lags = np.unique(np.rint(np.array([.25,.5,.75,1])*lag).astype(int))
    values = []
    for start in origins:
        delta = xyz[start+lags]-xyz[start]
        values.append([msd(v[np.isfinite(v[:, 0])]) for v in delta])
    return half, lags, np.mean(values, axis=0)


def run(inputs, workers):
    def execute(command):
        subprocess.run(list(map(str, command)), check=True)
    with ThreadPoolExecutor(workers) as pool:
        list(pool.map(execute, inputs))


def cohort(file, n, box, half, count):
    coords = np.memmap(file, '<f4', 'r', shape=(count,n,3))
    start = coords[0].astype(float)
    wrapped = start % box - box/2
    observed = np.flatnonzero(np.all(abs(wrapped)<=half,axis=1))
    cloud = wrapped[observed]
    path = cloud + (coords[:,observed]-coords[0,observed])
    keep = np.flatnonzero(np.all(abs(path[-1])<=half,axis=1))
    path = path[:,keep]
    # Match intermittent visibility of measured tracks; both endpoints remain visible.
    path[np.any(abs(path)>half,axis=2)] = np.nan
    return cloud, keep, path


def analyze_state(state, temp, seconds_per_step, experimental):
    phi, seconds, lag = STATES[state]
    half, lags, exp_msd = experimental
    records, windows, diagnostics = [], [], []
    for seed in SEEDS:
        directory = temp/f'{phi}-{seed}'
        size, *lengths = np.loadtxt(directory/'box.txt')
        n, box = int(size), np.array(lengths)
        for age in AGES:
            pos = np.fromfile(directory/f'origin-{age}.bin', '<f8').reshape(n,3)
            crystalline = float(crystal_fraction(pos,box))
            for offset in OFFSETS:
                start = age+offset
                file = directory/f'path-{start}.bin'
                cloud, keep, path = cohort(file,n,box,half,lag+1)
                amplitude = mobility(path,D)
                records.append((file, Delaunay(cloud).simplices, keep, amplitude))
                windows.append(dict(state=state,seed=seed,age_step=age,start=start,tracked=len(keep)))
                for k, target in zip(lags,exp_msd):
                    delta = path[k]-path[0]
                    delta = delta[np.isfinite(delta[:,0])]
                    centered = delta-delta.mean(axis=0)
                    diagnostics.append(dict(**windows[-1],lag_s=int(k*seconds),exp_msd_um2=target,
                        model_msd_um2=msd(delta),self_scattering_q_2pi=float(np.sinc(2*np.linalg.norm(centered,axis=1)).mean()),
                        crystalline_at_age=crystalline))
    threshold = float(np.quantile(np.concatenate([r[-1] for r in records]), .95))
    for row, (_, tetra, keep, amplitude) in zip(windows, records):
        fast = np.flatnonzero(amplitude>=threshold)
        _, _, sizes, _ = groups(tetra,keep,fast)
        row.update(fast=len(fast),largest=int(sizes.max(initial=0)),weighted=float(sizes@sizes / len(fast)) if len(fast) else 0.)
    maxima = np.array([w['largest'] for w in windows])
    median = float(np.median(maxima))
    # Display the latest preparation cohort, with the closest maximum to that cohort's median.
    latest = [i for i,w in enumerate(windows) if w['age_step']==AGES[-1]]
    target = np.median(maxima[latest])
    idx = min(latest,key=lambda i: abs(maxima[i]-target))
    file,tetra,keep,amplitude = records[idx]
    labels,edges,_,_ = groups(tetra,keep,np.flatnonzero(amplitude>=threshold))
    _,_,path = cohort(file,n,box,half,lag+1)
    scene = encode(windows[idx]['start'],path,labels,edges)
    stats = dict(windows=len(windows),median=median,maximum=int(maxima.max()),at15=int((maxima>=15).sum()),
                 weighted=float(np.mean([w['weighted'] for w in windows])))
    by_age = []
    for age in AGES:
        subset=[r for r in diagnostics if r['age_step']==age and r['lag_s']==seconds*lag]
        by_age.append(dict(age_d2_D0=age*PREP_DT,msd_um2=float(np.mean([r['model_msd_um2'] for r in subset])),
                           Fs=float(np.mean([r['self_scattering_q_2pi'] for r in subset])),
                           crystalline=float(np.mean([r['crystalline_at_age'] for r in subset]))))
    summary=dict(phi=phi,particles=n,half=half.tolist(),frameSeconds=seconds,samples=lag+1,
                 secondsPerFineStep=seconds_per_step,expMsd=float(exp_msd[-1]),byAge=by_age,
                 selected=windows[idx],stats=stats,threshold_um=threshold)
    output=json.dumps(dict(scene=scene,summary=summary),separators=(',',':')).encode()
    (HERE/f'{state}.dat').write_bytes(gzip.compress(output,mtime=0))
    return summary,windows,diagnostics


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('work',type=Path)
    parser.add_argument('liquid',type=Path)
    parser.add_argument('glass',type=Path)
    parser.add_argument('--prepared',action='store_true')
    parser.add_argument('--workers',type=int,default=6)
    args=parser.parse_args()
    work=args.work.resolve()
    work.mkdir(exist_ok=True,parents=True)
    binary=work/'run'
    subprocess.run(['c++','-O3','-march=native','-std=c++17',str(HERE/'run.cpp'),'-o',str(binary)],check=True)
    if not args.prepared:
        run([(binary,phi,s,work/f'{phi}-{s}') for phi,_,_ in STATES.values() for s in SEEDS],args.workers)
    experimental={k:experimental_curve(path,k) for k,path in [('field',args.liquid),('glass',args.glass)]}
    # Calibrate with whole periodic liquid only. No glass or cluster measurement enters the fit.
    run([(binary,'measure',work/f'0.562-{s}',a,s,.562,'calibration',301,4)
         for s in SEEDS for a in AGES],args.workers)
    calibration=np.mean([np.loadtxt(work/f'0.562-{s}'/f'cal-{a}.csv',delimiter=',')
                         for s in SEEDS for a in AGES],axis=0)
    half,lags,target=experimental['field']
    duration=lags*18
    candidates=np.linspace(.01,calibration[-1,0]/duration[-1],5000)
    fits=np.interp(candidates[:,None]*duration,calibration[:,0],calibration[:,1])
    errors=np.mean(np.log(fits/target)**2,axis=1)
    best=int(errors.argmin())
    if best in (0,len(candidates)-1):raise ValueError('Time calibration outside scan')
    step_rate=float(candidates[best])
    if step_rate*18<1:raise ValueError('Decrease integration step to resolve the experimental frames')
    save_csv(HERE/'calibration.csv',[dict(lag_s=int(t),experiment_um2=y,fit_um2=m) for t,y,m in zip(duration,target,fits[best])])
    print('Fitted fine steps per second',step_rate,flush=True)
    rows,diagnostics,summaries=[],[],{}
    for state,(phi,seconds,lag) in STATES.items():
        run([(binary,'measure',work/f'{phi}-{s}',age+offset,s,phi,'record',lag+1,seconds*step_rate)
             for s in SEEDS for age in AGES for offset in OFFSETS],args.workers)
        summ,win,diag=analyze_state(state,work,1/step_rate,experimental[state])
        summaries[state]=summ;rows.extend(win);diagnostics.extend(diag)
        print(state,summ,flush=True)
    save_csv(HERE/'windows.csv',rows);save_csv(HERE/'diagnostics.csv',diagnostics)
    (HERE/'summary.json').write_text(json.dumps(summaries,indent=2)+'\n')

if __name__=='__main__':
    main()
