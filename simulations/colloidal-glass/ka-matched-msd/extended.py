"""Cold-state check after additional bath relaxation from the first production sample."""
import numpy as np
import pandas as pd
from analyze import ka_data,matched_fraction,measure
files={};quality=[]
for seed in [41,42,43]:
    z=np.load(f'run-2-{seed}-extended/paths.npz')
    files[seed]=(z['paths'],z['vel'],z['types'],float(z['L']))
    prod=z['production']
    quality.append([seed,len(z['prep'])*12,z['prep'][-1,1],prod[:,0].mean(),prod[:,2].mean(),np.ptp(prod[:,3])])
summary=pd.read_csv('summary.csv')
target=summary.loc[summary.source=='experiment','MSD'].iloc[0]
rows=[];cache={}
for group in ['all','A']:
    curve={k:np.mean([obs[2] for *_,obs in ka_data(files,k,group)]) for k in range(1,49)}
    hi=next(i for i,v in curve.items() if v>=target)
    assert hi>1 and curve[hi-1]<target
    k=matched_fraction(files,hi-1,hi,group,target)
    rows.extend(measure('extended',group,list(ka_data(files,k,group)),k,'matched',cache))
pd.DataFrame(rows,columns=pd.read_csv('observations.csv',nrows=0).columns).to_csv('extended-windows.csv',index=False)
pd.DataFrame(quality,columns='seed monitored_tau Fs_final mean_T mean_P energy_span'.split()).to_csv('extended-quality.csv',index=False)
