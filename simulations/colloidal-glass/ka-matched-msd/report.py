import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

obs=pd.read_csv('observations.csv')
exp=obs[obs.source=='experiment']
small=obs[(obs.group=='all')&(obs.kind=='matched')]
large=pd.read_csv('large-windows.csv')
extended=pd.read_csv('extended-windows.csv')
series=[('Weeks',exp)]+[(f'T={key}',val) for key,val in small.groupby('source',sort=False)]+[('Extended\nT=0.4510',extended[extended.group=='all']),('8,000 particles\nT=0.5495',large[large.kind=='matched'])]
fig,ax=plt.subplots(1,2,figsize=(11,4.6),layout='constrained',width_ratios=[1.4,1])
for i,(label,g) in enumerate(series):
    color='#213c50' if i==0 else '#258579'
    ax[0].bar(i,g['size'].mean(),color=color,width=.65)
    ax[0].scatter(i,g.random_size.mean(),color='#ecac49',marker='D',s=38,zorder=3,label='Random mobile labels' if i==0 else None)
    units=g.groupby('seed')['size'].mean()
    if len(units)>1: ax[0].scatter(i+np.linspace(-.12,.12,len(units)),units,color='white',edgecolors='#213c50',s=22,zorder=4)
ax[0].set_xticks(range(len(series)),[x[0] for x in series],fontsize=8)
ax[0].set(ylabel='Particle-weighted mean cluster size',title='A   Identical MSD and analysis window')
ax[0].legend(fontsize=8)
curves=pd.read_csv('curves.csv')
for T,g in curves[curves.group=='all'].groupby('T'):
    ax[1].plot(g.step*.003,g.MSD,label=f'T={T}')
ax[1].axhline(exp.MSD.mean(),color='black',ls='--',label='Experimental target')
ax[1].set(xlabel='KA lag (Lennard–Jones time units)',ylabel='MSD / squared reference diameter',title='B   Lag selected independently of size')
ax[1].legend(fontsize=8)
for a in ax:a.grid(axis='y',alpha=.2);a.set_axisbelow(True)
fig.savefig('KA-matched-MSD.png',dpi=180)
