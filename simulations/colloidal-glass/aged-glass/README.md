# Aged glass at nominal volume fraction 0.596

The full-field experimental movie uses publicly tracked centers in [t19607i.txt.gz](https://faculty.college.emory.edu/sites/weeks/data/mono.html). The Weeks laboratory identifies this as a long-aged glass, sampled every 120 s. Its glass movie uses a 3,000 s mobility interval (25 steps, 26 recorded positions). This differs from the φ ≈ 0.61 example in the printed Figure 4B.

Analyze all 3,000 s windows spaced six frames apart in the public recording. The displayed origins are the first, middle and last of these starts. Define the observable cuboid by the global coordinate extrema. Include tracks with both endpoints and use every available position between them. Mobile particles exceed the sample's pooled 95th percentile of maximum pairwise 3D separation (Weeks et al., note 29). Use starting 3D Delaunay neighbors among all visible particles and take connected components of eligible fast particles. For Figure 5D-style degree frequencies, include particles in components of size ≥15. Missing intermediate positions are hidden in playback. Experimental windows overlap and are not independent replicates.

Brownian dynamics uses 13,987 monodisperse particles in a periodic 32 × 32 × 12 box (diameter units), the same repulsion, noise, density convention and preparation schedule as the lower-density gallery calculation. Three independent simulated seeds each contribute 24 windows. The matched lag is the nearest saved positive step in the first bracket of the average experimental endpoint MSD after subtracting mean drift. The simulator has no physical-time calibration for the aged glass. Within each scene the original simulation samples are played over the same motion phase as the experimental samples. Sampling cadence can affect trajectory diameter. The two displayed origins are paired for illustration, not simultaneous realizations. Experiments and simulations share the empirical observation dimensions; idealized detection in the slab does not reproduce microscope tracking errors.

A finite preparation and matching density and MSD do not demonstrate a long-aged or dynamically arrested model state. structure.csv gives an additional local crystalline-order diagnostic at three production steps per seed. Neighbors within 1.4 diameters form a crystalline bond if their normalized local q6 dot product exceeds 0.7; particles with at least seven such bonds are counted. This is a check for crystalline order, not a measure of glass age.

## Rebuild

Requires C++17, Python, NumPy and SciPy with sph_harm_y. Run from this directory. Each run writes an intermediate binary file in the current directory.

```sh
curl -fLO https://faculty.college.emory.edu/sites/weeks/data/t19607i.txt.gz
c++ -O3 -std=c++17 ../full-field/run.cpp -o glass-bd
for seed in 41 42 43; do ./glass-bd "$seed" 1.03236 13987; done
python analyze.py t19607i.txt.gz .
```

The analysis writes summary.json, windows.csv, figure5d.csv, structure.csv and the two compressed gallery assets in the parent directory. Coordinates are encoded to 0.001 diameter for playback after analysis. The source coordinate file has SHA-256 16d442ddff8df8b3f8a25c6aa97f7dba2f4c778bbd888f7513426ac824c91fa4.
