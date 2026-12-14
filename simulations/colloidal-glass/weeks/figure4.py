"""Check Figure 4A cluster counts across origins and neighbor-map timestamps."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import Delaunay
from scipy.spatial.distance import pdist
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from itertools import combinations

raw = np.loadtxt(sys.argv[1])
raw = raw[np.argsort(raw[:, 3], kind='stable')]
frames = np.split(raw, np.cumsum(np.bincount(raw[:, 3].astype(int)))[:-1])
frames = [f[np.argsort(f[:, 4])] for f in frames]
xyz = np.full((len(frames), int(raw[:, 4].max())+1, 3), np.nan)
neighbors = []
for k, f in enumerate(frames):
    ids = f[:, 4].astype(int)
    xyz[k, ids] = f[:, :3]
    tetra = ids[Delaunay((f[:, :3]-[34,32,5.8])/2.36).simplices]
    neighbors.append(tetra.astype(np.int32))

results = []
for lag in (55,56):
    for start in range(len(frames)-lag):
        last = start+lag
        ids = np.flatnonzero(np.isfinite(xyz[start,:,0]) & np.isfinite(xyz[last,:,0]))
        paths = xyz[start:last+1,ids]
        # Eliminate paths whose bounding box cannot span the cutoff.
        extent = np.nanmax(paths,axis=0)-np.nanmin(paths,axis=0)
        fast = []
        for i in np.flatnonzero(np.linalg.norm(extent,axis=1)>.67):
            visited = paths[:,i]
            visited = visited[np.isfinite(visited[:,0])]
            if pdist(visited,'sqeuclidean').max()>.67**2:
                fast.append(ids[i])
        if len(fast)<119:
            continue
        for when,frame in [('start',start),('middle',start+lag//2),('end',last)]:
            visible = np.array(fast)[np.isfinite(xyz[frame,fast,0])]
            lookup = np.full(xyz.shape[1],-1)
            lookup[visible] = np.arange(len(visible))
            tetra = lookup[neighbors[frame]]
            pairs = np.concatenate([tetra[:,[i,j]] for i,j in combinations(range(4),2)])
            edges = pairs[(pairs>=0).all(axis=1)]
            graph = coo_matrix((np.ones(len(edges)),edges.T), shape=(len(visible),len(visible)))
            _, labels = connected_components(graph,directed=False)
            sizes = sorted(np.bincount(labels).tolist(),reverse=True)
            if 69 in sizes and 50 in sizes:
                results.append(dict(start_frame=start,end_frame=last,neighbors=when,sizes=sizes))
print(json.dumps(dict(window_counts={55:len(frames)-55,56:len(frames)-56},matches=results),indent=2))
