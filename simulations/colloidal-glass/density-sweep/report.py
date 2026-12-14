from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

fig,axes=plt.subplots(1,3,figsize=(13.1,4.2),layout='constrained')
alpha=pd.read_csv('alpha-1855.csv')
seeds=pd.read_csv('seed-results-1855.csv')
qc=pd.read_csv('structure-1855.csv')
for phi,g in alpha.groupby('phi'):
    m=g.groupby('lag').alpha.mean()
    line,=axes[0].plot(m.index*.0001,m,label=f'{phi:.3f}')
    axes[0].scatter(m.idxmax()*.0001,m.max(),color=line.get_color(),s=30)
axes[0].set(xscale='log',xlabel='Lag (d²/D₀)',ylabel='Non-Gaussian parameter α₂',title='A   Model-selected time')
axes[0].legend(fontsize=8)
for col,style,label in [('size','o-','Fast particles'),('shuffled','s--','Random selection')]:
    means=seeds.groupby('phi')[col].mean()
    axes[1].plot(means.index,means,style,label=label)
    for seed,g in seeds.groupby('seed'):
        axes[1].scatter(g.phi,g[col],s=12,alpha=.45)
fluid=pd.read_csv('seed-results-1855-fluid.csv').groupby('phi')['size'].mean()
axes[1].plot(fluid.index,fluid,':',color='#438a65')
interior=pd.read_csv('summary-1855-fluid.csv').set_index('phi').interior
axes[1].scatter(fluid.index[interior],fluid[interior],marker='D',color='#438a65',label='Before crystal cutoff')
axes[1].scatter(fluid.index[~interior],fluid[~interior],marker='D',facecolors='white',edgecolors='#438a65',label='Peak unresolved')
axes[1].set(xlabel='Volume fraction φ',ylabel='Particle-weighted cluster size',title='B   Clusters at peak α₂')
axes[1].legend(fontsize=8)
for phi,g in qc.groupby('phi'):
    m=g.groupby('step').crystal_fraction.mean()*100
    axes[2].plot(m.index*.0001,m,'o-',label=f'{phi:.3f}')
axes[2].set(xlabel='Production time (d²/D₀)',ylabel='Solid-like particles (%)',title='C   Local crystal order')
for ax in axes:ax.grid(alpha=.2)
fig.savefig('Glass-density-sweep.png',dpi=180)
