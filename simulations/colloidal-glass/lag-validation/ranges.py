import pandas as pd
data=pd.read_csv('observations.csv.gz')
pairs=pd.read_csv('comparison.csv')
out=[]
for r in pairs.itertuples():
    e=data[(data.model=='exp')&(data.lag==r.seconds//18)].copy()
    e['block']=(e.origin//110).clip(upper=3)
    byblock=e.groupby('block')['size'].mean()
    b=data[(data.model==r.model)&(data.lag==r.matched_step)]
    byseed=b.groupby('seed')['size'].mean()
    out.append([r.model,r.seconds,len(e),len(byblock),byblock.min(),byblock.max(),byseed.min(),byseed.max()])
pd.DataFrame(out,columns='model seconds n_exp_windows n_blocks exp_block_min exp_block_max sim_seed_min sim_seed_max'.split()).to_csv('ranges.csv',index=False)
