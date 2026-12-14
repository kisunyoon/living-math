# Colloidal glass — lag sweep and two sensitivity checks

Data from Weeks et al., Science 287, 627–631 (2000).
https://doi.org/10.1126/science.287.5453.627
https://faculty.college.emory.edu/sites/weeks/data/mono.html

Run in this directory with Python 3, numpy, scipy, pandas, matplotlib and a C++17 compiler:

```sh
curl -fLO https://faculty.college.emory.edu/sites/weeks/data/t19813q.txt.gz
c++ -std=c++17 -O3 bd.cpp -o bd
for diameter in 1.00000 1.03236; do
  for seed in 41 42 43; do ./bd "$seed" "$diameter"; done
done
python validate.py
python figures.py
python ranges.py
```

The two simulated repulsions have U/kBT=750 max(0,a-r/d)^2. The first-order Barker–Henderson diameter integrates 1-exp(-U/kBT) over r and gives d_eff/d = a - sqrt(pi)/(2 sqrt(750)) erf(sqrt(750)a). Changing a from 1 to 1.03236 targets d_eff/d=1 without changing the box, neighbor rule, number, or length units. This two-body mapping does not establish the dense fluid equation of state or dynamical equivalence. Both models start from random coordinates with diameter ramped for 4000 steps and relaxation for 8000. Replicate seeds 41–43. No solvent-mediated coupling, exposure blur or polydispersity.

Noise scenarios add independent zero-mean Gaussian errors with standard deviations (20,20,50) nm to simulated positions before cropping, drift subtraction, ranking and edge detection. They reuse each noisy frame for every analysis. This is a sensitivity scenario, not a measurement of tracking accuracy for this file. Reference for the order of magnitude: Hunter & Weeks, Rep. Prog. Phys. 75 066501 (2012), https://arxiv.org/abs/1106.3581 .

All windows are 10 × 10 × 3 nominal particle diameters and require both endpoints. For each window, subtract its mean displacement, select ceil(0.05 N) fastest by endpoint displacement, then link at initial separation <=1.4d. Size is sum(s²)/sum(s). Experimental time origins every 10 frames irrespective of lag; longer windows overlap. Each scenario has its own clock interpolated at the experimental 18 s 3D MSD. Physical-time curves interpolate MSD and size between simulated lags. Matched-MSD curves use the nearest sampled simulation lag in mean MSD, without using cluster size for selection. Observations are equally weighted within each curve. Native observations, selected lags, and all per-axis MSDs are in CSVs. The x/y/z columns are in µm²; experimental lag units are camera frames of 18 s; simulation lag units are integration steps. A single sample path and spatial window do not define population uncertainty; sectioning, noise calibration, crystallization and stationarity remain potential sources of bias.
