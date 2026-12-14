"""Summarize peak selection checks and replicate dispersion."""
import pandas as pd
for label in ['512','1855','1855-fluid']:
    curves=pd.read_csv(f'alpha-{label}.csv')
    clusters=pd.read_csv(f'clusters-{label}.csv')
    rows=[]
    for phi,cs in curves.groupby('phi'):
        mean=cs.groupby('lag')[['alpha','alpha_axis']].mean()
        peak=mean.alpha.idxmax()
        values=clusters[(clusters.phi==phi)&clusters.peak].groupby('seed')[['size','shuffled']].mean()
        own=[]
        own_lags=[]
        for seed,subset in cs.groupby('seed'):
            own_peak=int(subset.set_index('lag').alpha.idxmax())
            own_lags.append(own_peak)
            own.append(clusters[(clusters.phi==phi)&(clusters.seed==seed)&(clusters.lag==own_peak)]['size'].mean())
        rows.append([phi,peak,peak*.0001,mean.loc[peak,'alpha'],mean.alpha_axis.idxmax(),min(own_lags),max(own_lags),mean.index.min()<peak<mean.index.max(),values['size'].mean(),values['size'].min(),values['size'].max(),values.shuffled.mean(),sum(own)/len(own)])
    df=pd.DataFrame(rows,columns='phi peak_steps peak_time alpha_peak axis_peak_steps seed_peak_min seed_peak_max interior S S_seed_min S_seed_max random_S S_own_peak'.split())
    df.to_csv(f'summary-{label}.csv',index=False)
    print(label,df.round(3).to_string(index=False))
