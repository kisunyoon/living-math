"""Finite-size Kob-Andersen trajectories at three state points from Donati Table I."""
import os
os.environ.setdefault("UCX_TLS","self")
os.environ.setdefault("OMP_NUM_THREADS","1")
from pathlib import Path
import sys, json
import numpy as np
from lammps import lammps
states=[(.5495,1.0859),(.4795,1.1651),(.4510,1.1910)]
index,seed=map(int,sys.argv[1:3])
T,rho=states[index]
N=int(sys.argv[3]) if len(sys.argv)>3 else 2000
assert N in (2000,8000)
L=(N/rho)**(1/3)
root=Path(f'run-{index}-{seed}'+('-8000' if N==8000 else ''))
previous=root
extended=len(sys.argv)>4 and sys.argv[4]=='extended'
if extended:root=Path(str(root)+'-extended')
root.mkdir(exist_ok=True)
rng=np.random.default_rng(seed)
lmp=lammps(cmdargs=['-log',str(root/'thermo.log'),'-screen','none'])
def cmd(s):lmp.commands_string(s)
def pos():
    return np.ctypeslib.as_array(lmp.gather_atoms('x',1,3)).reshape(N,3).copy()
def thermo():
    return [float(lmp.get_thermo(k)) for k in ('temp','pe','press','etotal')]
basis=np.array([[0,0,0],[0,.5,.5],[.5,0,.5],[.5,.5,0]])
cells=int(np.ceil((N/4)**(1/3)))
p=((np.indices((cells,)*3).reshape(3,-1).T[:,None,:]+basis).reshape(-1,3)*L/cells)[rng.permutation(4*cells**3)[:N]]
typ=rng.permutation([1]*(4*N//5)+[2]*(N//5))
if extended:
    with np.load(previous/'paths.npz') as saved:
        p=saved['paths'][-1,0].astype(float)%L
        typ=saved['types']
with (root/'start.data').open('w') as f:
    f.write(f'KA start\n\n{N} atoms\n2 atom types\n\n')
    for ax in 'xyz':f.write(f'0 {L:.15f} {ax}lo {ax}hi\n')
    f.write('\nAtoms # atomic\n\n')
    for i,(xyz,k) in enumerate(zip(p,typ),1):f.write(f'{i} {k} '+' '.join(map(str,xyz))+'\n')
cmd(f"""units lj
atom_style atomic
atom_modify map array
read_data {root}/start.data
mass * 1
pair_style lj/cut 2.5
pair_coeff 1 1 1 1
pair_coeff 1 2 1.5 .8
pair_coeff 2 2 .5 .88
pair_modify shift yes
neighbor .28 bin
neigh_modify every 1 delay 0 check yes
timestep .003
thermo 1000
thermo_style custom step temp pe press etotal""")
if not extended:
    cmd(f"""velocity all create 1.5 {1000+seed} mom yes dist gaussian
thermo 1000
thermo_style custom step temp pe press etotal
fix bath all nvt temp 1.5 1.5 .3
run 5000
unfix bath
fix bath all nvt temp 1.5 {T} .3
run 10000
unfix bath""")
else:
    cmd(f'velocity all create {T} {2500+seed} mom yes dist gaussian')
cmd(f'fix bath all nvt temp {T} {T} .3')
# Stationarity and structural relaxation check during preparation.
cmd('run 12000')
start=pos()
prep=[]
for block in range(40 if extended else 12):
    cmd('run 4000')
    dr=pos()-start;dr-=L*np.rint(dr/L)
    fs=np.cos(7.12*dr[typ==1]).mean()
    prep.append([block+1,float(fs),*thermo()])
    if block>=3 and fs<.12:break
# Use NVE snapshots; save independent velocity seeds and origin-specific ballistic control.
cmd(f'unfix bath\nvelocity all scale {T}\nfix motion all nve\nrun 0')
allpaths=[];obs=[];vel=[]
for i in range(24):
    steps=np.arange(0,49)
    paths=[pos()]
    vel.append(np.ctypeslib.as_array(lmp.gather_atoms('v',1,3)).reshape(N,3).copy())
    # A dense local trajectory allows matched MSD selection without temporal interpolation.
    for j in steps[1:]:
        cmd('run 1 pre no post no')
        paths.append(pos())
    allpaths.append(np.array(paths,dtype='f4'))
    obs.append(thermo())
    cmd('run 952')
np.savez(root/'paths.npz',paths=allpaths,vel=np.array(vel,dtype='f4'),types=typ,L=L,T=T,prep=prep,production=obs)
lmp.close()
