"""Run beside comparison.csv, the six simulation binaries and t19813q.txt.gz (or place gzip in parent)."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

D=2.36
BOUNDS=np.array([0,1.4,2,3,4,6,9,15])
rows=[]
def collect(a,b,center,periodic,model,seed,seconds,t):
    p=a%12 if periodic else a
    q=b%12 if periodic else b
    keep=np.all((abs(p-center)<[5,5,1.5])&(abs(q-center)<[5,5,1.5]),axis=1)
    delta=(b-a)[keep].astype(float)
    delta-=delta.mean(0)
    mag=np.linalg.norm(delta,axis=1)
    k=int(np.ceil(.05*len(delta)))
    idx=np.argsort(-mag,kind='stable')[:k]
    v=delta[idx]/mag[idx,None]
    i,j=np.triu_indices(k,1)
    dot=np.sum(v[i]*v[j],axis=1)
    r=pdist(p[keep][idx])
    # Exact expectation of a uniform permutation of directions among fast sites.
    null=dot.mean()
    bins=np.searchsorted(BOUNDS[1:],r,side='left')
    assert max(bins)<len(BOUNDS)-1 and np.all(abs(dot)<=1+1e-12)
    for h in np.unique(bins):
        subset=dot[bins==h]
        rows.append([model,seed,seconds,t,h,len(subset),subset.sum(),len(subset)*null])
def load_experiment():
    path=next(p for p in [Path('t19813q.txt.gz'),Path('../t19813q.txt.gz')] if p.exists())
    raw=np.loadtxt(path)
    frames=[raw[raw[:,3]==i] for i in range(431)]
    for lag in [20,50]:
        for t in range(0,431-lag,10):
            a,b=frames[t],frames[t+lag]
            _,i,j=np.intersect1d(a[:,4],b[:,4],return_indices=True)
            collect(a[i,:3]/D,b[j,:3]/D,np.array([34,32,6.2])/D,False,'experiment',0,18*lag,t)
def load_sim():
    compare=pd.read_csv('comparison.csv')
    for contact in ['1.00000','1.03236']:
        for seed in [41,42,43]:
            rec=np.memmap(f'{contact}-seed{seed}.bin',mode='r',dtype=[('s','i4'),('p','f4',(1706,3))])
            lookup=dict(zip(rec['s'],rec['p']))
            for noisy in [False,True]:
                model=contact+('_noise' if noisy else '_clean')
                def frame(t):
                    x=lookup[t]
                    if noisy:
                        x=x+np.random.default_rng([seed,t,2026]).normal(size=x.shape)*[.02/D,.02/D,.05/D]
                    return x
                for _,row in compare[(compare.model==model)&compare.seconds.isin([360,900])].iterrows():
                    for t in range(0,30000,500):
                        collect(frame(t),frame(t+row.matched_step),6,True,model,seed,row.seconds,t)
def aggregate(df,keys):
    s=df.groupby(keys)[['pairs','cos_sum','null_sum']].sum().reset_index()
    s['observed']=s.cos_sum/s.pairs
    s['permuted']=s.null_sum/s.pairs
    s['excess']=s.observed-s.permuted
    return s
if __name__=='__main__':
    load_experiment()
    load_sim()
    obs=pd.DataFrame(rows,columns='model seed seconds origin bin pairs cos_sum null_sum'.split())
    obs.to_csv('direction-windows.csv.gz',index=False)
    summary=aggregate(obs,['model','seconds','bin'])
    assert np.allclose(obs.groupby(['model','seed','seconds','origin']).cos_sum.sum(),
                       obs.groupby(['model','seed','seconds','origin']).null_sum.sum())
    summary['lower_d']=BOUNDS[summary.bin]
    summary['upper_d']=BOUNDS[summary.bin+1]
    summary.to_csv('direction-curves.csv',index=False)
    exp=obs[obs.model=='experiment'].copy()
    exp['block']=exp.origin//110
    aggregate(exp,['seconds','block','bin']).to_csv('blocks.csv',index=False)
    independent=exp[exp.origin%(exp.seconds//18)==0]
    aggregate(independent,['seconds','bin']).to_csv('nonoverlap.csv',index=False)
    fig,axs=plt.subplots(1,2,figsize=(10,4.6),sharey=True,layout='constrained')
    for ax,sec in zip(axs,[360,900]):
        for name,label,style in [('experiment','Experiment','ko-'),('1.00000_clean','Baseline BD','s--'),('1.03236_noise','Diameter + noise BD','^:')]:
            sel=summary[(summary.seconds==sec)&(summary.model==name)&(summary.bin<6)]
            ax.plot(sel.bin,sel.excess,style,label=label)
        ax.axhline(0,color='grey',lw=.8)
        ax.set_xticks(range(6),['≤1.4','1.4–2','2–3','3–4','4–6','6–9'],rotation=25)
        ax.set_xlabel('Initial pair separation (particle diameters)')
        ax.set_title(f'{sec//60}-minute experimental lag')
    axs[0].set_ylabel('Mean direction cosine minus permutation mean')
    axs[1].legend(fontsize=9)
    fig.suptitle('Directional alignment of the fastest 5% at matched MSD')
    fig.savefig('Glass-directions.png',dpi=180)
