# Colloidal glass — volume fraction sweep
Use g++ with C++17 and Python 3 with NumPy, SciPy (sph_harm_y), pandas and matplotlib.
```sh
g++ -O3 -march=native -std=c++17 sweep.cpp -o sweep
for phi in 0.500 0.535 0.562 0.580; do
  for seed in 41 42 43 44; do ./sweep "$phi" "$seed" 1855 96000; done
  for seed in 41 42 43; do ./sweep "$phi" "$seed" 512 64000; done
done
python analyze.py 512
python analyze.py 1855
python analyze.py 1855 --fluid
python summarize.py
python report.py
```
Each density is prepared separately. Primary simulations keep 1,855 particles and vary the periodic box length. Same overdamped Euler–Maruyama dynamics as the gallery with harmonic repulsion U/kBT=750 max(0,1.03236-r/d)^2 and dt=0.0001 d²/D0. A Verlet list accelerates force calculation. Warmup comprises a 4,000-step diameter ramp and 20,000 full-diameter steps. Production is 96,000 steps per main run. Unwrapped coordinates saved to native-endian float32 snapshots. The 512-particle sensitivity runs have only 3 seeds and 64,000 steps. No hydrodynamic coupling, change in solvent or added polydispersity.

At each lag form the full periodic-sample net displacements with center-of-mass drift removed. Compute the 3D non-Gaussian parameter 3<r⁴>/(5<r²>²)-1 within each seed, averaging particle and time-origin moments before the ratio. Pool resulting seed curves equally. The maximum on the sampled lag grid determines t*. Lags are steps in CSV; multiply by 0.0001 to obtain d²/D0. The axis-marginal check uses 3 mean(v_axis⁴)/mean(r²)²-1. Time origins separated by 2,000 steps can overlap.

For cluster statistics use the same gallery rule: retain endpoints in the centered 10d × 10d × 3d window, subtract its mean drift, apply a common 95th-percentile cutoff across pooled particle-origin pairs of one density and lag. Connect the fast subset by Delaunay edges from the entire starting snapshot (open triangulation of the wrapped cube, as in the gallery). The smaller test uses an 0.8L × 0.8L × 3d window. Size is sum(s²)/sum(s) averaged within nonempty windows, then equally across seeds. Random control selects the same number of particles in the same window, 8 times per origin. Clusters CSV also includes adjacent sampled lags and seed-specific peak lags. These are net-displacement clusters, not the maximum-excursion clusters of Donati et al.

Crystal-order check: compute local q6 spherical harmonics on periodic distance neighbors within 1.4d. Classify a particle as solid-like when at least seven neighbors have normalized q6 dot product above 0.7. This operational indicator is sampled at production start, midpoint and end. Random seeds are independent within a density. Reused seed IDs across densities permit a paired descriptive comparison. This finite-time survey does not establish thermodynamic equilibrium, a transition point or critical scaling.

Sensitivity to crystal ordering: --fluid samples the local-order indicator every 4,000 steps and truncates each seed at the last checkpoint before 5% solid-like particles is first reached. Windows must both begin and end before or at that checkpoint. Recompute the maximizer of α₂ and all displacement thresholds with these truncated paths. A lag must have at least four origins per seed. The 5% criterion is operational and does not establish a fully amorphous equilibrium branch.

## Findings
With 1,855 particles, four seeds and all production windows, the fast-particle weighted cluster sizes at each model-selected peak were 2.54, 2.92, 3.94 and 4.40 at φ=0.500, 0.535, 0.562 and 0.580. Same-count random controls were 1.62–1.73. The peak lag increased from 2,000 to 16,640 steps. In the smaller 512-particle setup the full-record ordering persisted.

At the two highest concentrations mean solid-like fractions reached 18.2% and 29.3% by the end. Restricting to early low-order intervals gave S=2.54, 2.92, 3.82 and 3.63. At φ=0.580 the early-window maximum lies at the largest usable lag; its t* and corresponding size remain unresolved. These runs support a concentration trend up to 0.562 but do not establish monotonic growth throughout the metastable liquid or locate a glass transition. Peak lags in this analysis are not matched to experimental physical time.
