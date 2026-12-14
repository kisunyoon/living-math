"""Confirm the warmest tested state at the paper's system size."""
import numpy as np
import pandas as pd
from analyze import ka_data,measure,matched_fraction
z=np.load('run-0-51-8000/paths.npz')
fs={51:(z['paths'],z['vel'],z['types'],float(z['L']))}
df=pd.read_csv('summary.csv')
target=df[df.source=='experiment'].MSD.iloc[0]
curve={k:np.mean([o[2] for *_,o in ka_data(fs,k,'all')]) for k in range(1,49)}
high=next(k for k,m in curve.items() if m>=target)
low=high-1
assert curve[low]<target
cache={}
exact=matched_fraction(fs,low,high,'all',target)
rows=measure('8000','all',list(ka_data(fs,exact,'all')),exact,'matched',cache)
for lag in [low,high]:
    rows.extend(measure('8000','all',list(ka_data(fs,lag,'all')),lag,'nearest' if lag==min([low,high],key=lambda k:abs(curve[k]-target)) else 'bracket',cache))
cols=pd.read_csv('observations.csv',nrows=0).columns
data=pd.DataFrame(rows,columns=cols)
data.to_csv('large-windows.csv',index=False)
print(data.groupby(['kind','lag'])[['MSD','size','random_size','displacement_velocity_corr']].mean())
print('Fs, mean T, P, energy span:',z['prep'][-1,1],z['production'][:,0].mean(),z['production'][:,2].mean(),np.ptp(z['production'][:,3]))
np.savetxt('large-quality.csv',[[z['prep'][-1,1],z['production'][:,0].mean(),z['production'][:,2].mean(),np.ptp(z['production'][:,3])]],delimiter=',',header='Fs,mean_T,mean_P,energy_span',comments='')
