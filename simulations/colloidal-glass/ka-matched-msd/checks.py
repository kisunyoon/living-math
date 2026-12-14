"""Consistency and sensitivity checks for the matched-MSD comparison."""
import numpy as np
import pandas as pd
frames=pd.read_csv('observations.csv')
ext=pd.read_csv('extended-windows.csv');big=pd.read_csv('large-windows.csv')
allrows=pd.concat([frames,ext,big],ignore_index=True)
df=allrows[allrows.kind.isin(['matched','target'])]
assert df['size'].notna().all()
result=[]
target=df[df.source=='experiment'].MSD.mean()
for (name,group),g in df.groupby(['source','group']):
    mean=g.MSD.mean()
    assert abs(mean-target)<target*.001
    sizes=g.groupby('seed')['size'].mean()
    result.append([name,group,len(g),mean,g.lag.mean(),g['size'].mean(),sizes.min(),sizes.max(),g.random_size.mean(),g.displacement_velocity_corr.mean()])
exp=df[df.source=='experiment'].sort_values('origin')
assert abs(exp['size'].mean()-8.4847103322)<1e-5
offsets=[exp.iloc[i::4]['size'].mean() for i in range(4)]
pd.DataFrame({'offset_in_frames':[0,14,28,42],'mean_cluster_size':offsets}).to_csv('experiment-nonoverlap.csv',index=False)
pd.DataFrame(result,columns='source group windows MSD lag S seed_min seed_max random_S velocity_corr'.split()).to_csv('matched-comparison.csv',index=False)
