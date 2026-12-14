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
    fieldNote: 'Model trajectories use the measured observation dimensions and experimental sampling cadence. The 36 windows share three independent simulation runs.',
    notes: 'Our Brownian model uses repelling spheres with mean diameter 2.36 μm and a diameter standard deviation of 5% of the mean. It omits hydrodynamic coupling between particles. We fit one time scale to the liquid’s drift-corrected mean squared displacement (MSD) at four lags and use it unchanged for the glass. At 1,008 s the model liquid MSD is 1.25 times the measured value. At 3,000 s the model glass MSD is 5.68 times the measured value. Both states yield smaller median largest clusters than the experiments. The glass therefore differs in both overall mobility and spatial clustering. The experimental glass was long aged; the simulated preparation ages have no established equivalence to its age.',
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
