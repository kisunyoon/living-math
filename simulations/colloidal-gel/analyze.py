import numpy as np,glob,sys,os
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
N=13213
L=60/1.12
def nearby(x,cut):
 a,b=cKDTree(x%L,boxsize=L).query_pairs(cut,output_type='ndarray').T
 _,cc=connected_components(coo_matrix((np.ones(len(a)),(a,b)),shape=(N,N)),directed=False)
 return np.bincount(cc).max(),cc,len(a)
if __name__=='__main__':
 for name in sorted(glob.glob('runs/0*bin')):
  s=os.path.getsize(name)//(N*24)
  x=np.fromfile(name,offset=(s-1)*N*24).reshape(-1,3)
  print(name,s,*[nearby(x,r)[0] for r in (1+float(name.split('/')[1].split('_')[0]),1.08,1.16)])
def spans(x,cut):
 y=x%L
 a,b=cKDTree(y).query_pairs(cut,output_type='ndarray').T
 _,cc=connected_components(coo_matrix((np.ones(len(a)),(a,b)),shape=(N,N)),directed=False)
 return ''.join('xyz'[i] for i,t in enumerate(y.T) if np.intersect1d(cc[t<.5],cc[t>L-.5]).size) or '-'
