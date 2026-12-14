# Polydisperse quasi-hard Brownian spheres

The two full-field views use the same dynamics at nominal volume fractions 0.562 and 0.596. Each periodic run starts with independently randomized positions. Diameters have a bounded uniform distribution with number mean 2.36 µm and coefficient of variation exactly 0.05. The periodic box has aspect ratio 32:32:12 and volume set by the sum of particle volumes. The displayed field is cropped to the measured dimensions of each confocal recording. Spheres in the viewer use the mean display diameter.

## Dynamics and preparation

The overdamped Euler–Maruyama update uses free-draining Stokes–Einstein mobility and uncorrelated Brownian increments. Length, energy and diffusion units are the mean diameter d, kBT, and the mean-size particle's isolated diffusivity D0. Each pair has a repulsive harmonic potential of energy 750 (1 − r/c)² below the cutoff c, and zero outside it. The cutoff is the arithmetic mean of the two diameters divided by 1 − √(π/3000). This adjusts for the thermal penetration of the steep core using the effective hard-sphere diameter integral. It is a quasi-hard approximation with no solvent-mediated mobility coupling.

Grow the cores over 4,000 steps from 55% to full size, then measure at three preparation ages (0.6, 1.2, 2.4 d²/D0). Each of three independent seeds contributes four nearby origins per age. The measurement branches use independent noise, preserve the preparation trajectory, and use a finer integration step (0.000005 versus 0.0001 d²/D0). Windows sharing a seed are correlated. Equilibrium and equivalence to the experimental glass age are not assumed.

## Shared clock and independent cluster comparison

The time conversion minimizes the mean squared log mismatch between the whole-periodic-system liquid MSD and the measured liquid MSD at 252, 504, 756 and 1,008 s. The four calibration targets use the published liquid coordinates and the same 31 start frames as the gallery. The glass uses that same conversion with no refit. Record the nearest integration step at each experimental frame time. The liquid has 57 samples separated by 18 s and the glass has 26 separated by 120 s. Drift is removed for the endpoint MSD. Calibration residuals, including their lag dependence, are in [calibration.csv](calibration.csv).

For each trajectory, retain particles present at both endpoints of the observation slab. Omit intermediate samples outside the slab. Apply the existing Weeks analysis to the sampled paths: maximum separation between any two observed positions, a pooled 95th-percentile mobility threshold per state, and connected components in the initial 3D Delaunay neighbor network of all visible particles. Compute cluster sizes after freezing the common clock. An illustrated run is selected from the latest waiting-time group by proximity to that group's median largest cluster. The statistics table includes all 36 windows in each state.

[summary.json](summary.json) identifies the displayed runs and the mean endpoint MSD, orientationally averaged self-intermediate scattering function at qd = 2π, and crystalline fraction by preparation age. The crystalline fraction uses the existing local q6 diagnostic. [diagnostics.csv](diagnostics.csv) gives these diagnostics and the experimental MSD comparison at four lags. [windows.csv](windows.csv) reports largest and particle-weighted cluster sizes by window. Experimental position uncertainty, missed tracks, and the age since experimental stirring are not simulated. Tests over these finite preparation ages cannot establish complete structural relaxation in the liquid or the age of an experimental glass.

## Reproduce

Requires C++17, Python 3, NumPy and SciPy with sph_harm_y. From this directory, run:

```sh
curl -fLO https://faculty.college.emory.edu/sites/weeks/data/t19603q.txt.gz
curl -fLO https://faculty.college.emory.edu/sites/weeks/data/t19607i.txt.gz
OPENBLAS_NUM_THREADS=1 python analyze.py ./runs t19603q.txt.gz t19607i.txt.gz --workers 6
```

The driver builds the C++ solver, writes checkpoints and measurement trajectories under runs/, and exports both compressed playback assets plus the result tables here. Use --prepared to repeat the calibration and analysis from existing preparation checkpoints.

[Weeks laboratory coordinates](https://faculty.college.emory.edu/sites/weeks/data/mono.html) · [Weeks et al., Science (2000)](https://doi.org/10.1126/science.287.5453.627)
