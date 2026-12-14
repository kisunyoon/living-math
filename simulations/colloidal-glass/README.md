# Colloidal Glass

The live gallery uses the [Weeks mobility analysis](weeks/README.md). The endpoint-based analysis below generates the base trajectories and records the earlier comparison.
Weeks et al., Science 287, 627–631 (2000). https://doi.org/10.1126/science.287.5453.627 . Dataset t19603q, phi 0.562, 18 seconds per frame, diameter 2.36 micrometers. The published panel and public trajectory have different empirical thresholds. The gallery is an independent analysis of the public record.

## Reproduce
Requires C++17, Python 3, NumPy and SciPy.
```sh
curl -fLO https://faculty.college.emory.edu/sites/weeks/data/t19603q.txt.gz
c++ -O3 -std=c++17 bd.cpp -o bd
for seed in 41 42 43; do ./bd "$seed" 1.03236; done
python build.py
```

The simulation uses 1,855 spheres in a periodic box of side 12 diameters, Euler–Maruyama with dt 0.0001, independent noise, a harmonic repulsion of 750 max(0,1.03236-r/d)^2 in thermal units, a 4,000-step diameter ramp and 8,000 equilibration steps. Crystallinity and equilibration are unverified. No explicit hydrodynamics or imaging noise. Experimental time origins overlap. No independent dilute diffusion calibration for this sample. Matched lag uses only the window-averaged drift-corrected 3D MSD.

Fixed experimental origins every 14 frames and simulated origins every 500 steps. Require both endpoints. Compute one pooled 95th percentile per field/model. Analyze 3D Delaunay connectivity from all observed starting positions before cropping. Full-field and cropped statistics differ. The reported mean is the equal-window mean of sum(s²)/sum(s). CSV files provide window and cluster statistics. Running build.py writes paired-v2.dat and field-v2.dat with every available source sample (57 experimental and 19 Brownian time points), quantized to 0.001d, with gaps masked. Arrows show lab-frame displacement; ranking removes uniform drift. Three displayed origins per view were fixed independently of outcomes.

For the molecular comparison follow ka-matched-msd/README.md to generate paths and observations. Run python gallery_scene.py inside ka-matched-msd and copy ka-v2.dat to its parent directory. The viewer interpolates between saved coordinates and crossfades to the starting configuration for the cluster and displacement maps. The slice uses the initial z coordinate.
