# Colloidal Glass — quantitative pilot

Reference: E. R. Weeks et al., Science 287, 627–631 (2000), https://doi.org/10.1126/science.287.5453.627 .
Coordinates by Eric Weeks and colleagues: https://faculty.college.emory.edu/sites/weeks/data/mono.html . Sample t19813q, approximate volume fraction 0.517, diameter 2.36 µm, 18 s/frame. This is a supercooled liquid. Coordinates are not redistributed.

## Reproduce
From this directory, with a C++17 compiler and Python 3 with NumPy and SciPy installed:
```sh
curl -fLO https://faculty.college.emory.edu/sites/weeks/data/t19813q.txt.gz
c++ -std=c++17 -O3 bd.cpp -o bd
for seed in 41 42 43; do ./bd "$seed"; done
python analysis.py > results.txt
python dashboard.py
```
Input gzip SHA256: 8e04943954375e696ff876dc3e35ad2494cd02cab2d8e66864cc0254cac659f0. Generated binaries use native byte order, int32 time and float32 unwrapped coordinates. Run producer and consumer on the same architecture. Random sequences can depend on the C++ standard library.

## Methods and scope
Free-draining overdamped Euler–Maruyama BD in a periodic 12d cube, 1706 equal spheres, nominal volume fraction 0.517. Length unit d, time unit d²/D0. Independent Gaussian particle increments. Pair potential U/kBT = 750 max(0, 1-r/d)^2 at full diameter. Soft overlap changes effective hard-sphere packing. Preparation: random positions, 4000 compression steps, 8000 relaxation steps. Production 30000 steps at dt=0.0001. Equilibration, crystallinity, timestep and finite-size convergence have not been established.

Identical open observation window (10 × 10 × 3 diameters), both endpoints inside, identical track ID required, mean cohort drift subtracted. Rank net displacement, select ceil(0.05 N), connect initial positions inside cutoff. No edges across window boundaries. Compute sum(s²)/sum(s) in each window, then average windows equally. Cluster size measures membership, not a length or directional alignment. Random baseline uses 20 draws without replacement per window. 43 experimental time origins spaced by 180 s, 60 per BD seed spaced by 500 steps. Time origins within each trajectory are correlated.

Calibrate an effective time conversion by interpolating simulated 3D MSD at the 18 s experimental value; compare the resulting simulation prediction at 180 s. Separately, choose the nearest sampled simulation lag by mean MSD at 180 s, with cluster statistics excluded from lag selection. This does not measure dilute D0. Experimental exposure, anisotropic localization error and hydrodynamic interactions are not modeled. A single sample, one spatial window, one validation lag, three independent simulation seeds. No significance or equivalence claim.
