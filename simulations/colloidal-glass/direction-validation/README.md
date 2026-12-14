# Colloidal glass — spatial correlation of displacement directions

The 6- and 15-minute observations use the same public sample t19813q, window, lab-frame diameters, drift subtraction and displacement ranking as the preceding validation. Use the experimental coordinates from https://faculty.college.emory.edu/sites/weeks/data/mono.html . The publication is https://doi.org/10.1126/science.287.5453.627 .

Run in a directory containing the files from this archive. Python dependencies: numpy, pandas, scipy, matplotlib. Rebuild the six full-resolution BD trajectories and use the included matched lag table:
```sh
curl -fLO https://faculty.college.emory.edu/sites/weeks/data/t19813q.txt.gz
c++ -O3 -std=c++17 bd.cpp -o bd
for a in 1.00000 1.03236; do for seed in 41 42 43; do ./bd "$seed" "$a"; done; done
python direction.py
```

For each time origin, select the fastest ceil(0.05 N) particles after subtracting the observation window's mean displacement. Use the cosine between unit net displacements, pooling unordered pairs by their initial Euclidean separation in nominal diameters. Dot products near +1 imply parallel motion; -1 implies oppositely directed motion. The exact permutation mean per window is the average over all distinct fast-particle pairs, regardless of separation. This preserves the full direction distribution in that window. Subtract this expectation using identical pair weights in every distance bin. By construction, pair-count-weighted excess sums to zero across all distances. A negative excess alone does not imply antiparallel motion. Pair counts are repeated pair observations and are not independent sample sizes.

Results include raw, permuted and excess correlation in direction-curves.csv, contiguous time-block means and a non-overlapping-start sensitivity analysis (first possible offset only). Bins are upper-inclusive; bin 0 includes the nearest pairs. The plotted labels are bin boundaries; the CSV also includes the sparsely populated 9–15 diameter tail. The corrected model increases the harmonic contact diameter by 3.24% and adds independent coordinate noise of (20,20,50) nm before selection. All four model variants use the matched MSD lags from comparison.csv. No fit uses displacement directions. A single recording supplies the experiment, with multiple repeated time origins. These descriptive summaries do not identify a causal mechanism.
