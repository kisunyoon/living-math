"""Run beside analyze.py after the matched-MSD analysis and seed-41 production runs."""
from pathlib import Path
import base64,gzip,json
import numpy as np
import pandas as pd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from analyze import cohort,triangulate

def make_group(state,temperature):
    stats=pd.read_csv('observations.csv',dtype={'source':str})
    stats=stats[(stats.source==str(temperature))&(stats.group=='all')&(stats.kind=='matched')]
    lag=float(stats.lag.iloc[0]);threshold=float(stats.cutoff.iloc[0])
    z=np.load(f'run-{state}-41/paths.npz')
    L=float(z['L']);paths=z['paths'];scenes=[]
    for t in (0,12,23):
        traj=paths[t].astype(float);p=traj[0]%L-L/2
        times=np.r_[np.arange(int(lag)+1),lag]
        disp=traj-traj[0];disp-=L*np.rint(disp/L)
        k=int(lag);final=disp[k]+(lag-k)*(disp[k+1]-disp[k])
        ids,r,_,_=cohort(p,np.arange(len(p)),final,z['types'],'all')
        mobile=np.where(r>=threshold)[0]
        lookup=np.full(len(p),-1);lookup[ids[mobile]]=np.arange(len(mobile))
        edges=lookup[triangulate(p)];edges=edges[(edges>=0).all(axis=1)]
        i,j=edges.T
        g=coo_matrix((np.ones(len(i)),(i,j)),shape=(len(mobile),)*2)
        _,lab=connected_components(g,directed=False);sizes=np.bincount(lab)
        labels=np.zeros(len(ids),int);labels[mobile]=np.argsort(np.argsort(-sizes,kind='stable'))[lab]+1
        expected=stats[(stats.seed==41)&(stats.origin==t)].iloc[0]
        assert np.isclose(sizes@sizes/len(mobile),expected['size'])
        coords=np.rint((p[ids]+np.concatenate([disp[:k+1,ids],final[None,ids]]))*1000).astype('<i2');coords[1:]=np.diff(coords,axis=0)
        scenes.append(dict(time=t*1000,track=base64.b64encode(coords.tobytes()).decode(),fraction=(times/lag).tolist(),labels=labels.tolist(),edges=mobile[edges].tolist()))
    return dict(lag=lag,temperature=temperature,meanSize=stats['size'].mean(),msd=stats.MSD.mean(),scenes=scenes)

groups={str(t):make_group(i,t) for i,t in enumerate([.5495,.4795,.451])}
Path('ka-v2.dat').write_bytes(gzip.compress(json.dumps(groups,separators=(',',':')).encode(),mtime=0))
