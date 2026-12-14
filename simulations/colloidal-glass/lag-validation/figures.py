import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib.lines import Line2D
df=pd.read_csv('comparison.csv')
obs=pd.read_csv('observations.csv.gz')
exp=df[df.model=='1.00000_clean']
fig,ax=plt.subplots(2,2,figsize=(11,8),layout='constrained')
styles={'1.00000_clean':('Baseline','#3774af','-'),'1.00000_noise':('Baseline + noise','#3774af','--'),'1.03236_clean':('Diameter corrected','#d16b23','-'),'1.03236_noise':('Diameter corrected + noise','#d16b23','--')}
for name,(lab,col,ls) in styles.items():
    d=df[df.model==name]
    for axis,y in [(ax[0,0],'clock_msd'),(ax[0,1],'clock_size'),(ax[1,0],'matched_size')]:
        axis.plot(d.seconds,d[y],color=col,ls=ls,label=lab)
for axis,y in [(ax[0,0],'exp_msd'),(ax[0,1],'exp_size'),(ax[1,0],'exp_size')]:
    axis.plot(exp.seconds,exp[y],'ko-',markersize=4,label='Experiment')
    axis.set_xscale('log')
    axis.set_xlabel('Experimental lag (s)')
ax[0,0].set_yscale('log')
ax[0,0].set_title('A   3D MSD at calibrated time')
ax[0,0].set_ylabel('MSD (µm²)')
ax[0,1].set_title('B   Mobile clusters at calibrated time')
ax[1,0].set_title('C   Mobile clusters at matched MSD')
for axis in [ax[0,1],ax[1,0]]:
    axis.set_ylabel('Particle-weighted cluster size')
axes=obs[obs.model=='exp'].groupby('lag')[['x','y','z']].mean()
for k in axes.columns:
    ax[1,1].plot(axes.index*18,axes[k],'o-',label=k,markersize=4)
ax[1,1].set(xscale='log',yscale='log',title='D   Experimental MSD by axis',xlabel='Experimental lag (s)',ylabel='Single-axis MSD (µm²)')
ax[1,1].legend()
ax[0,0].legend(fontsize=8)
for axis in ax.flat:
    axis.grid(alpha=.2)
fig.suptitle('Colloidal glass transition · supercooled liquid at φ ≈ 0.517',fontsize=15)
fig.savefig('Glass-validation.png',dpi=180)
