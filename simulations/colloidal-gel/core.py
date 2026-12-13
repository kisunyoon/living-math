"""Exploratory, retrospective analysis of persistent members. Membership selection biases mobility downward."""
from analyze import *
from pathlib import Path
import csv
with open('persistent.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['run','persistent_N','fraction','msd400','msd800','msd1600','msd3200','msd6400','msd12000','log_slope','retained_pair_fraction'])
 for path in sorted(Path('runs').glob('0*4[234].bin')):
  if path.stat().st_size!=N*24*121:continue
  arr=np.memmap(path,dtype='float64',mode='r',shape=(121,N,3))
  rc=1+float(path.stem.split('_')[0])
  members=np.ones(N,dtype=bool)
  for frame in arr[60::3]:
   n,cc,pairs=nearby(frame,rc)
   members&=(cc==np.bincount(cc).argmax())
  vals=[]
  for lag in (1,2,4,8,16,30):
   disp=arr[60+lag:121:3]-arr[60:121-lag:3]
   disp-=disp.mean(1,keepdims=True)
   vals.append(float((disp[:,members]**2).sum(2).mean()) if members.any() else float('nan'))
  def contacts(frame):return cKDTree(frame%L,boxsize=L).query_pairs(rc)
  start=contacts(arr[60]);end=contacts(arr[-1])
  w.writerow([path.stem,members.sum(),members.mean(),*vals,np.log(vals[-1]/vals[0])/np.log(30),len(start&end)/len(start)])
