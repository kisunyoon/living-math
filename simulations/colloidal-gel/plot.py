import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import json
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':'#f1f2ec','axes.labelcolor':'#c5d9e0','xtick.color':'#c5d9e0','ytick.color':'#c5d9e0','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#49616c','axes.facecolor':'#091923','figure.facecolor':'#091923'})
f,(a,b)=plt.subplots(1,2,figsize=(12.8,5.25))
f.subplots_adjust(left=.08,right=.965,top=.74,bottom=.18,wspace=.28)
f.text(.045,.90,'A connected network can still move',size=22,family='DejaVu Serif')
f.text(.046,.825,'13,213 hard spheres   /   4.5% volume fraction   /   60 μm cube   /   5.9% attraction range',color='#a1c5d0')
colors=['#9eb7d5','#ffcc7e','#55dcd3']
for i,e in enumerate([6,7,8]):
 t=json.load(open('data/0.059_'+str(e)+'_42.json'))
 x=np.array([r[0] for r in t['curve']]);y=np.array([r[1]/132.13 for r in t['curve']])
 a.plot(x/1000,y,color=colors[i],label=str(e)+' kBT',lw=2)
 b.loglog(t['lags'],t['msd'],color=colors[i],lw=2,marker='o',ms=5)
for ax in (a,b):ax.grid(alpha=.12);ax.tick_params(length=0,pad=7)
a.set(xlim=(0,48),ylim=(0,100),xticks=range(0,49,8),xlabel='MC sweeps (thousands)',ylabel='Largest cluster (% of all particles)')
b.set(xlabel='Lag (MC sweeps)',ylabel='Late mean-squared displacement / d²')
a.legend(frameon=False,loc='upper left')
b.set_xticks([400,1600,6400,12000],['400','1,600','6,400','12,000'])
f.text(.965,.035,'Same initial configuration   ·   Seed 42   ·   Simulation time is uncalibrated',ha='right',size=9,color='#a1c5d0')
f.savefig('comparison.png',dpi=145)
