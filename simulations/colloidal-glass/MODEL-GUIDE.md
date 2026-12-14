# Gallery simulation models

Edit [model-registry.js](model-registry.js) to choose the default model independently for each experiment. The public Compare menu selects the experimental state. Both defaults currently use `quasi-hard-spheres`, which reads a separate trajectory for each state. Select `donati` to restore the molecular reference. To display the earlier Brownian calculation for the glass alone, change `defaultModels.glass` to `'brownian-glass'`. Use `field` for the supercooled liquid. The existing Brownian glass entry is a working example of a single-file model.

## Add a model

1. Export a representative trajectory and all-window cluster statistics. Put the compressed JSON assets beside the registry, or in a subdirectory. Use a new filename when updating a cached trajectory.
2. Add an entry to `simulationModels` with a unique ID, panel `title`, `tableLabel`, and `notes`. Optional fields are `fieldNote`, `measurements`, and `reference`. Each link is a pair containing a URL and its visible label. Link URLs are relative to the gallery HTML or absolute.
3. Implement `async load({experimentId, readAsset})`. Use the experiment ID to select the appropriate run if a model supports both states. `readAsset(filename)` loads gzip-compressed JSON relative to the registry directory and caches successful reads. Return the following fields.
4. Assign the ID to the intended state in `defaultModels`. Open `Colloidal-Glass.html?view=field` and `?view=glass` on an HTTP server. Check the particle counts, cluster stage, table, source links, and the model shown after changing states. When deploying a changed registry under the same filename, update the registry script's version in the HTML to refresh browser caches.

| Returned field | Meaning |
|---|---|
| `scene` | One trajectory with particle-aligned labels and neighbor edges, described below. |
| `half` | Three positive half-widths of the centered observation box, in the trajectory’s length units. The displayed particle diameter is one length unit. |
| `stats` | All-window `windows`, `median`, `maximum`, and `at15`. The latter counts windows with a largest fast-particle cluster of at least 15. |
| `caption`, `status` | Optional text describing the selected simulation interval, its units, and its relationship to the experiment. |

The scene has a start coordinate `time` and normalized sample times `fraction` (at least two strictly increasing values spanning 0 to 1). Each entry in `labels` corresponds to one particle: 0 for background and positive cluster IDs ranked by size starting at 1. Each edge in `edges` is a pair of zero-based particle indices. Supply sample-major, particle-major XYZ coordinates as a flat absolute `xyz` array in thousandths of a length unit, or use the gallery's compact `track` string. The latter is base64-encoded little-endian signed int16, with absolute coordinates at the first sample and successive differences thereafter. An absent position has all three decoded components set to −30000. Existing exporters in [aged-glass](aged-glass/analyze.py) and [ka-matched-msd](ka-matched-msd/gallery_scene.py) implement this encoding. A model with separate mobility labels can attach them with `withClusterOverlay(track, clusters)`.
