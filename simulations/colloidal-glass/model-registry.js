'use strict';

// See MODEL-GUIDE.md for the trajectory format and registration steps.
// Each experimental state selects its own default simulation here.
const defaultModels = {
  field: 'quasi-hard-spheres',
  glass: 'quasi-hard-spheres'
};

const simulationModels = {
  'quasi-hard-spheres': {
    title: 'Quasi-hard spheres · Brownian dynamics',
    tableLabel: 'Quasi-hard spheres',
    measurements: ['simulations/colloidal-glass/quasi-hard-spheres/windows.csv', 'Simulated window measurements'],
    reference: ['https://github.com/kisunyoon/living-math/tree/main/simulations/colloidal-glass/quasi-hard-spheres', 'Simulation code and diagnostics'],
    fieldNote: 'Model trajectories use the measured observation dimensions and experimental sampling cadence. The 36 simulated windows span three independent preparations and three waiting-time groups.',
    notes: 'Diameters vary by 5% around 2.36 μm. The periodic system uses steep repulsion, size-dependent Brownian diffusion and no solvent-mediated coupling. Both states share one clock fitted to liquid MSD at four lags. Glass mobility and all cluster statistics are predictions. The preparation produces disordered configurations; equivalence to an equilibrated liquid or a long-aged experimental glass requires further validation.',
    async load({experimentId, readAsset}) {
      const run = await readAsset('quasi-hard-spheres/'+experimentId+'.dat');
      const {summary, scene} = run;
      const duration = summary.frameSeconds*(summary.samples-1);
      const msd = summary.byAge.reduce((sum,age)=>sum+age.msd_um2,0)/summary.byAge.length;
      return {
        scene,
        half: summary.half,
        stats: summary.stats,
        caption: 'φ = '+summary.phi+' · '+formatNumber(duration)+' s · seed '+summary.selected.seed,
        status: 'Mean endpoint MSD at '+formatNumber(duration)+' s · experiment '+summary.expMsd.toFixed(4)+' μm² · simulation '+msd.toFixed(4)+' μm² ('+(msd/summary.expMsd).toFixed(2)+'× experiment)'
      };
    }
  },
  donati: {
    title: 'Donati reference · binary Lennard–Jones',
    tableLabel: 'Lennard–Jones',
    measurements: ['simulations/colloidal-glass/weeks/windows.csv', 'Molecular measurements (rows labeled 0.451)'],
    reference: ['https://doi.org/10.1103/PhysRevE.60.3107', 'Donati et al.'],
    fieldNote: 'The molecular panel shows a smaller slab from the same supercooled reference run in both views. Field size affects the largest observable cluster.',
    notes: 'The molecular simulation uses 2,000 particles in an 80:20 binary Lennard–Jones mixture at reduced temperature T = 0.451. A central slab of 10 × 10 × 3 molecular length units is shown. The molecular lag was chosen using the supercooled-liquid displacement scale. Weeks et al. cite Donati et al. (reference 14). The gallery shows our implementation of the mixture.',
    async load({experimentId, readAsset}) {
      const [molecular, weeks] = await Promise.all([readAsset('ka-v2.dat'), readAsset('weeks-v2.dat')]);
      const group = molecular['0.451'];
      const track = group.scenes[2];
      const clusters = weeks.scenes['0.451'][2];
      return {
        scene: withClusterOverlay(track, clusters),
        half: [5, 5, 1.5],
        stats: weeks.stats['0.451'],
        caption: 'T = 0.451 · Steps '+formatNumber(track.time)+'–'+formatNumber(track.time+group.lag),
        status: experimentId === 'glass'
          ? 'The molecular panel shows the same supercooled reference used in the liquid view.'
          : 'The molecular observation interval is calibrated to the supercooled liquid’s displacement scale.'
      };
    }
  },
  'brownian-glass': {
    title: 'Brownian dynamics · full field',
    tableLabel: 'Brownian',
    measurements: ['simulations/colloidal-glass/aged-glass/windows.csv', 'Window measurements (Brownian rows)'],
    reference: ['https://github.com/kisunyoon/living-math/tree/main/simulations/colloidal-glass/aged-glass', 'Brownian model and analysis'],
    fieldNote: 'The simulation samples a slab with the dimensions of the experimental field.',
    notes: 'This earlier calculation uses 13,987 monodisperse particles at nominal volume fraction 0.596. The short preparation and MSD calibration do not establish an age equivalent to the experimental glass.',
    async load({experimentId, readAsset}) {
      if (experimentId !== 'glass') throw Error('The Brownian glass run requires the aged-glass experiment');
      const run = await readAsset('glass-bd-v2.dat');
      const track = run.scenes[1];
      return {
        scene: track,
        half: run.summary.half,
        stats: run.stats,
        caption: 'Steps '+formatNumber(track.time)+'–'+formatNumber(track.time+run.summary.modelLag),
        status: 'The simulation lag is the saved interval closest to the experimental mean-square displacement.'
      };
    }
  }
};
