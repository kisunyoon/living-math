import numpy as np, pathlib as pl, sys, gzip, base64
sys.path.insert(0,'.')
from analyze import nearby,N,L
def pack(p):
 t=p.stem
 w=float(t.split('_')[0]); pos=np.memmap(p,mode='r',dtype='float64',shape=(121,N,3))
 a=np.empty((121,N,4),dtype='<u2')
 a[:,:,:3]=np.rint(pos%L*(65536/L)).astype('<u2')
 csv=np.loadtxt(p.with_suffix('.csv'),skiprows=1,delimiter=',')
 for i,x in enumerate(pos):
  big,cc,pairs=nearby(x,1+w)
  assert csv[i,2]==big and csv[i,1]==pairs
  a[i,:,3]=np.bincount(cc)[cc]
 diff=np.diff(a,axis=0,prepend=np.zeros_like(a[:1]))
 # Separate byte planes for compressibility
 raw=diff.view('u1').transpose(0,2,1).tobytes()
 z=gzip.compress(raw,compresslevel=2,mtime=0)
 pl.Path('smooth/'+t+'.txt').write_bytes(base64.b64encode(z))
 print(t,len(z),flush=True)
if __name__=='__main__':
 from multiprocessing import Pool
 with Pool(4) as pool:pool.map(pack,sorted(pl.Path('runs').glob('0*.bin')),chunksize=1)
