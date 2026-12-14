import base64,csv,gzip,json
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.spatial import Delaunay
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
D=2.36
raw=np.loadtxt('t19603q.txt.gz')
fr=[f[np.argsort(f[:,4])] for f in np.split(raw[np.argsort(raw[:,3])],np.cumsum(np.bincount(raw[:,3].astype(int)))[:-1])]
sim={}
for seed in [41,42,43]:
    f=np.memmap(f'1.03236-seed{seed}.bin',mode='r',dtype=[('t','i4'),('p','f4',(1855,3))])
    sim[seed]=dict(zip(f['t'],f['p']))
def frame(key,seed,t):
    if key=='bd':
        p=sim[seed][t]
        return np.arange(len(p)),p
    return fr[t][:,4],fr[t][:,:3]/D-np.array([34,32,5.8])/D
def endpoints(key,seed,t,lag):
    aid,a=frame(key,seed,t);bid,b=frame(key,seed,t+lag)
    ids,i,j=np.intersect1d(aid,bid,return_indices=True)
    pos=a%12-6 if key=='bd' else a
    x=pos[i];v=b[j]-a[i]
    keep=np.ones(len(x),bool) if key=='field' else np.all((abs(x)<[5,5,1.5])&(abs(x+v)<[5,5,1.5]),axis=1)
    return pos,aid,x[keep],ids[keep],v[keep]
def magnitudes(d):
    v=d[-1];return np.linalg.norm(v-v.mean(0),axis=1)*D
def msd(d):
    return np.mean(magnitudes(d)**2)
times=list(range(0,424,14))
origins=[(s,t) for s in sim for t in range(0,12000,500)]
target=np.mean([msd(endpoints('experiment',0,t,56)) for t in times])
def modelmsd(lag):
    return np.mean([msd(endpoints('bd',s,t,lag)) for s,t in origins])
# Bracket and refine on a one-step grid.
coarse=[(k,modelmsd(k)) for k in [1,8,16,32,64,128,160,250,400]]
u=next(i for i in range(1,len(coarse)) if coarse[i][1]>=target)
best=min([(k,modelmsd(k)) for k in range(coarse[u-1][0],coarse[u][0]+1)],key=lambda p:abs(p[1]-target))
out=dict(lag=best[0],target=float(target),modelMSD=float(best[1]),groups={})
rows=[];hist=[]
for key in ['field','experiment','bd']:
    lag=best[0] if key=='bd' else 56
    starts=origins if key=='bd' else [(0,t) for t in times]
    datasets=[endpoints(key,s,t,lag) for s,t in starts]
    threshold=np.quantile(np.concatenate([magnitudes(d) for d in datasets]),.95)
    group={'threshold':float(threshold),'scenes':[]};out['groups'][key]=group
    for idx,((s,t),d) in enumerate(zip(starts,datasets)):
        pos,aid,x,ids,v=d
        mobile=np.flatnonzero(magnitudes(d)>=threshold)
        active=np.full(len(pos),-1);active[np.searchsorted(aid,ids[mobile])]=np.arange(len(mobile))
        tri=active[Delaunay(pos).simplices]
        pairs=np.concatenate([tri[:,[i,j]] for i,j in combinations(range(4),2)])
        edges=np.unique(np.sort(pairs[(pairs>=0).all(1)],axis=1),axis=0)
        graph=coo_matrix((np.ones(len(edges)),(edges[:,0],edges[:,1])),shape=(len(mobile),)*2)
        _,lab=connected_components(graph,directed=False);sizes=np.bincount(lab)
        labels=np.zeros(len(x),int)
        if len(lab): labels[mobile]=np.argsort(np.argsort(-sizes,kind='stable'))[lab]+1
        rows.append([key,s,t,len(x),len(mobile),sizes.max(initial=0),sizes.dot(sizes)/max(1,len(mobile)),msd(d)])
        hist.extend([key,s,t,int(n)] for n in sizes)
        if idx not in ([0,12,23] if key=='bd' else [0,14,28]):continue
        steps=np.arange(lag+1)
        track=[]
        _,a=frame(key,s,t)
        for k in steps:
            bid,b=frame(key,s,t+k)
            _,i,j=np.intersect1d(ids,bid,return_indices=True)
            p=np.full(x.shape,-30.)
            p[i]=x[i]+(b[j]-a[np.searchsorted(aid,ids[i])])
            track.append(p)
        coords=np.rint(np.array(track)*1000).astype('<i2')
        coords[1:]=np.diff(coords,axis=0)
        packed=base64.b64encode(coords.tobytes()).decode()
        group['scenes'].append(dict(time=t,track=packed,fraction=(steps/lag).tolist(),labels=labels.tolist(),edges=mobile[edges].tolist()))
    print(key,threshold,np.mean([r[-2] for r in rows if r[0]==key]))
for filename,head,vals in [('windows.csv','source seed start tracked fast largest weighted_size MSD_um2',rows),('clusters.csv','source seed start size',hist)]:
    with open(filename,'w') as f:
        w=csv.writer(f);w.writerow(head.split());w.writerows(vals)
field=out['groups'].pop('field')
for name,obj in [('paired-v2.dat',out),('field-v2.dat',field)]:
    Path(name).write_bytes(gzip.compress(json.dumps(obj,separators=(',',':')).encode(),mtime=0))
