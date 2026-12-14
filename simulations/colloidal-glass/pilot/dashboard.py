"""Build the offline, paired observation-window viewer after analysis.py."""
import csv, gzip, json
from pathlib import Path
import numpy as np
from analysis import cohort, D
from scipy.spatial import cKDTree
rows = list(csv.DictReader(open('windows.csv')))
a = np.loadtxt('t19813q.txt.gz')
data = {}
for name in ['experiment','BD-41','BD-42','BD-43']:
    data[name] = []
    if name!='experiment':
        b = np.memmap('seed'+name[3:]+'.bin',dtype=[('t','i4'),('p','f4',(1706,3))],mode='r')
        frames = dict(zip(b['t'],b['p']))
    for row in (r for r in rows if r['sample']==name and r['cutoff_d']=='1.4'):
        t,l = int(row['start_frame_or_step']),int(row['lag'])
        if name=='experiment':
            p,q = a[a[:,3]==t],a[a[:,3]==t+l]
            _,i,j = np.intersect1d(p[:,4],q[:,4],return_indices=True)
            x,s = cohort(p[i,:3]/D,q[j,:3]/D,np.array([34,32,6.2])/D)
        else:
            x,s = cohort(frames[t],frames[t+l],6,True)
        n=int(row['n_mobile'])
        idx=np.argsort(-s,kind='stable')
        x=x[idx]
        edges=cKDTree(x[:n]).query_pairs(1.4,output_type='ndarray')
        data[name].append([np.round(x.astype(float),3).tolist(),n,edges.tolist(),round(float(row['weighted_size']),2),t])
Path('Colloidal-Glass.html').write_text(Path('viewer.template').read_text().replace('DATA_HERE',json.dumps(data,separators=(',',':'))))
