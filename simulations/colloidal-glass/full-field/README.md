# Full confocal field and Brownian dynamics

The side-by-side gallery compares the public Weeks t19603q recording at φ ≈ 0.562 with three new overdamped Brownian trajectories. The periodic simulation contains 13,190 independently initialized particles in a 32 × 32 × 12 box in diameter units. Its nominal volume fraction is Nπ/(6V) ≈ 0.562. Initial positions are uniform. Contact diameter, spring constant, ramp, preparation, noise amplitude and timestep follow the gallery's smaller BD model. Each run starts with 4,000 ramp steps and 8,000 further preparation steps, followed by 12,000 production steps.

For the observation window we take the global coordinate spans of the experimental particle centers and apply the same rectangular dimensions to a central slab in each simulation. These are empirical spans of detected centers. A rectangular mask does not reproduce microscope tracking losses or localization error. Forces are periodic in all three dimensions; the observed slab is interior. For each window, use all initially visible particles for open 3D Delaunay connectivity, and rank only particles visible at both endpoints. The simulation uses unwrapped trajectories. Remove the endpoint cohort's mean displacement before computing MSD and ranking mobility. Each dataset uses its pooled 95th percentile. The statistic uses endpoint displacement; the paper's footnote 29 uses maximum separation between two positions during the window.

Select the nearest saved integer lag to the window-average experimental MSD, using the first rising bracket. The experiment has 31 overlapping 1,008-second windows. The model has 24 origins separated by 500 integration steps in each of three seeds. Displayed experimental origins are frames 0, 196 and 392; the corresponding display choices for simulation are steps 0, 6000 and 11500 of seed 41. These are separate physical systems, and matching the displacement scale does not establish a shared physical clock. Simulation clusters are computed before scene encoding. All coordinates displayed are saved trajectory samples quantized to 0.001 particle diameters.

The table summarizes the largest connected component in each window and counts windows reaching the 86-particle experimental example. The threshold of 86 comes from a displayed experimental scene. Results are descriptive across correlated windows. Equilibration, hydrodynamic coupling and experimental state matching beyond the selected MSD have not been established.

## Reproduce

Run from this directory with C++17, Python, NumPy and SciPy. The experimental reference measurements in the parent windows.csv are reproducible with the parent build.py.

```sh
curl -fLO https://faculty.college.emory.edu/sites/weeks/data/t19603q.txt.gz
c++ -O3 -std=c++17 run.cpp -o full-bd
for seed in 41 42 43; do ./full-bd "$seed" 1.03236; done
python analyze.py
```

The script writes windows.csv, summary.json and the gallery asset ../full-bd-v2.dat. The binary trajectories are intermediate files. The window table contains seed, start, eligible and fast particle counts, largest component, particle-weighted cluster size and drift-corrected MSD.
