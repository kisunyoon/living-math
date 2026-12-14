"""Weeks note 29 mobility and connected fast-particle clusters."""
from collections import Counter
import numpy as np
from itertools import combinations
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial.distance import pdist

def mobility(paths,scale):
    values=[]
    for track in paths.transpose(1,0,2):
        valid=track[np.isfinite(track[:,0])]
        values.append(np.sqrt(pdist(valid,'sqeuclidean').max())*scale)
    return np.array(values)

def groups(tetra,eligible,fast):
    lookup=np.full(tetra.max()+1,-1)
    lookup[eligible[fast]]=np.arange(len(fast))
    tri=lookup[tetra]
    pairs=np.concatenate([tri[:,[i,j]] for i,j in combinations(range(4),2)])
    edges=np.unique(np.sort(pairs[(pairs>=0).all(axis=1)],axis=1),axis=0)
    graph=coo_matrix((np.ones(len(edges)),edges.T),shape=(len(fast),len(fast)))
    _,component=connected_components(graph,directed=False)
    sizes=np.bincount(component)
    labels=np.zeros(len(eligible),int)
    labels[fast]=1+np.argsort(np.argsort(-sizes,kind='stable'))[component]
    degree=np.bincount(edges.ravel(),minlength=len(fast))
    histogram=Counter(degree[sizes[component]>=15].tolist())
    return labels,fast[edges],sizes,histogram

