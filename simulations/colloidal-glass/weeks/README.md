# Weeks mobility and clustering

This directory supplies the classifications and window statistics used by the current Colloidal Glass gallery. The original coordinate assets and earlier endpoint-based comparison tables are retained for reproducibility. Cluster labels embedded in the earlier assets are replaced at display time by weeks-v2.dat. No rounded display coordinates are used to rank particles.

## Mobility and neighbors

For each particle and window, compute the maximum Euclidean separation over every pair of saved positions (Weeks et al., Science 287, 627–631, note 29). Use measured positions with both endpoints present, and skip missing intermediate samples. The experimental paths use lab coordinates. Simulated paths use continuous displacements across periodic boundaries. The viewer's arrows still represent net displacement. The data contain 57 observed experimental times per window; simulations retain their own native saved steps and the archived interpolated terminal point for the molecular comparison.

Compute one pooled 95th percentile per parent sample over all eligible particle-windows, including all three seeds for each simulated condition. The small simulation models use the parent box; the full-field simulation uses the measured slab. Apply the sample threshold before evaluating the cropped region. Mean-drift removal enters the archived endpoint MSD used to match lags, but not the trajectory diameter. Time origins and lags match the prior gallery comparison. In particular the model lag is selected by experimental MSD; the paper used characteristic relaxation times. This is a methodological alignment of mobility and clustering, not an identification of equal physical clocks.

The primary neighbor graph uses an open 3D Delaunay triangulation of the starting cloud, including slow particles and those present only at the start. Retain edges between eligible fast particles and count undirected connected components (including singletons). For the Figure 5D statistic count each fast particle's direct fast neighbors only in components of at least 15. Pool counts over windows and normalize per particle-window. Sources with no qualifying particle-windows have no conditional distribution or rows in figure5d.csv. A window's weighted size is the sum of squared component sizes divided by the number of fast particles.

## Figure 4A sensitivity check

Run figure4.py with t19603q.txt.gz. The published scene reports a rounded 0.67 μm cutoff, 1,000 s lag, and clusters of sizes 69 and 50. The public sampling interval is 18 s. The search tests the fixed published cutoff, both bracketing integer lags and every available origin. It builds the neighbor map at the start, the middle (earlier central frame for odd lags), or the end. A match requires both component sizes, irrespective of rank. A count match would still need a spatial comparison. The public materials do not uniquely specify frame selection, precision of the threshold, missing-track handling or timing of the neighbor map. The gallery uses the empirical threshold from its sampled origins. Reported candidates are in figure4-search.json.

## Rebuild

Use Python 3.10+, NumPy and SciPy. First generate the BD trajectories, molecular paths and base gallery assets using the parent, full-field and ka-matched-msd reproduction instructions. Run from this directory, supplying the locations of the original data and runs:

```sh
python build.py --experiment /path/to/t19603q.txt.gz --small /path/to/small-bd-runs --large /path/to/full-bd-runs --ka /path/to/ka-matched-msd
python figure4.py /path/to/t19603q.txt.gz > figure4-search.json
```

The build checks both endpoints and particle ordering against each archived displayed trajectory. It writes ../weeks-v2.dat, windows.csv, summary.json and figure5d.csv. The full-field summary table reports the median and maximum of the per-window largest component and the number of windows containing a qualifying component (size ≥15). Experimental windows overlap and simulated windows share trajectories.
