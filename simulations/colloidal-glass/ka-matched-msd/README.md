# Weeks experimental windows versus Donati-type Kob–Andersen molecular dynamics

Question: At the same 3D mean-square displacement in diameter units, does a Newtonian binary LJ mixture reproduce the experimental fast-particle cluster size?
Sources: Weeks et al., https://doi.org/10.1126/science.287.5453.627 ; coordinates https://faculty.college.emory.edu/sites/weeks/data/mono.html ; Donati et al., https://doi.org/10.1103/PhysRevE.60.3107 . Simulation details and state points in sections III and VI and Table I of https://arxiv.org/abs/cond-mat/9810060 .

Run in this directory with NumPy, SciPy, pandas, matplotlib and the LAMMPS Python module (tested wheel 2025.7.22.4.0, MPICH). This uses LAMMPS' compiled force and time-integration kernels. On Linux the Python wheel may require pip install mpich and LD_LIBRARY_PATH pointing to its library directory.
```sh
curl -fLO https://faculty.college.emory.edu/sites/weeks/data/t19603q.txt.gz
for state in 0 1 2; do for seed in 41 42 43; do python run.py "$state" "$seed"; done; done
for seed in 41 42 43; do python run.py 2 "$seed" 2000 extended; done
python run.py 0 51 8000
python analyze.py
python large.py
python extended.py
python checks.py
python report.py
```

Model: equal masses; 80:20 A:B, epsilon AA/AB/BB = 1/1.5/0.5, sigma AA/AB/BB = 1/0.8/0.88, common cutoff 2.5 sigma_AA, shifted energies with unchanged pair forces, 3D periodic boundaries. Three published temperature-density pairs. Start from a randomized, hot melted FCC arrangement, cool at fixed density, then hold target T with a Nose–Hoover thermostat. Preparatory relaxation diagnostic is the orientation-averaged self-intermediate scattering function approximated along the three Cartesian axes at q=7.12, from one origin for species A. Principal-value displacements used for this diagnostic; minimum-image wrapping is immaterial for well-caged low-temperature particles. For fresh NVE production rescale initial kinetic temperature to target, gather 24 windows per seed with starts 1000 timesteps apart, step 0.003 in LJ units. Monitor mean T/P and NVE energy span. The coldest preparations may retain memory of initialization. These are newly generated trajectories, not the authors' equilibrium trajectories or exact preparation protocol. There is no unique mapping between colloidal packing fraction and KA temperature/density.

Common analysis: normalize experimental lengths by d=2.36 µm and simulated lengths by sigma_AA. Track matched endpoints inside a central 10 x 10 x 3 window; remove cohort drift. Use window-mean 3D MSD only to bracket the target. For the primary matched result, linearly interpolate coordinates inside the single bracketing timestep and bisect the lag to the target. Repeat the cluster analysis at each actual bracketing timestep as a sensitivity check. Quantile over all particle–origin displacements per condition gives the 95th percentile; sign and distance use endpoint displacement, not maximum excursion. Triangulate all starting particles (open Delaunay of the wrapped box for KA), then keep links between eligible fast particles. The A-only check ranks just A while retaining the full cloud as physical neighbors. Size is sum(s²)/sum(s), then equal-weight nonempty-window average. The null shuffles mobile labels within each eligible cohort using 12 draws. Velocity alignment is the normalized ensemble dot product between centered displacement and initial velocity fields. Experimental windows overlap and repeated origins on one MD trajectory are correlated. Report seed and experimental block dispersion descriptively.

The comparison tests a specific matched-MSD protocol. It does not compare either system at its non-Gaussian peak time or put molecular and experimental time in one-to-one correspondence.

Cold-state extension: take each original cold trajectory’s last sampled starting configuration, redraw velocities at target temperature, apply a further 36 LJ time units of NVT preparation and then up to 480 LJ units of monitored NVT, stopping once the diagnostic drops below 0.12 after at least four blocks. Independently regenerate NVE windows and rematch the MSD. This is a sensitivity check on preparation using the same three starting lineages.

## Matched-MSD results
The experimental target MSD/d² was 0.006060709. Windows had S=8.485 (within-window randomized mobile labels 2.450). In the main 2,000-particle NVE samples S was 1.703, 1.645 and 1.622 in order of decreasing preparation temperature. Their null values were 1.636, 1.659 and 1.641. The 8,000-particle warm-state run (one seed) gave 1.796; the three extended cold-state runs gave 1.652. None of those three extended runs passed the 0.12 decorrelation threshold within the extra monitored 480 time units (Fs=0.136–0.283). Even after these controls there is no unique equilibrium state-to-state mapping. Do not interpret these values as a contradiction of Donati's structural-relaxation result. Their t*=155.5 at T=0.451 is much later than our matched lag of approximately 0.074 LJ time units. The measured initial-velocity/displacement correlations of 0.74–0.84 in the main simulations support a short-time inertial interpretation.

The summary plot's white points represent separate simulation seeds; the gold diamonds represent randomized mobile labels. Data tables include the observed experimental endpoints with 31 overlapping windows in the form of per-window statistics; input coordinates are available from Weeks' public archive.
