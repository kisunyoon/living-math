// Entries contain the heading, equations, reading guide and optional model notes.
const mathNotes = {
  0: [
    "Reciprocal scaling",
    "b(t) = 1 + 0.065 cos(1.8t)\n(x′, y′) = (bx, y/b)\ndet diag(b, 1/b) = 1",
    "The scale factors multiply to one, so this transformation preserves planar area. It acts on the bell in local coordinates. The rim has its own ripples, and the drawing makes no assumption about the volume of a swimming animal.",
    "Along a thin tentacle, s runs from 0 at the base to 1 at the tip. One lateral displacement is 37s sin(1.3t − 6s + a), where a is the attachment angle. Constant phase moves toward larger s, and the amplitude grows toward the tip. The base also moves with b(t). The traveling wave has its own frequency, so the code does not propagate a delayed copy of the bell pulse."
  ],
  2: [
    "From a sphere to a disk",
    "α = π(3 − √5) ≈ 2.399963\nzᵢ = 1 − 2i/330\nθᵢ = iα + 0.025 sin(3t + i)\nrᵢ = 261√(1 − zᵢ²) + δᵢ",
    "For i = 0, …, 329, the base azimuth advances by the golden angle, about 137.5°. Equal steps in height z divide a unit sphere into bands of equal area. The square root gives the projected radius before the artist’s adjustments.",
    "The code uses 2.399963 radians for α and indexes the tufts from 0. Each tuft has a fixed radial offset 0 ≤ δᵢ < 22 in drawing units. Its center lies at (rᵢ cos θᵢ, rᵢ sin θᵢ) before the whole seed head sways. The offset and sway make this a variation on a spherical Fibonacci arrangement. Even spacing in height does not imply equal distances between neighbors."
  ],
  9: [
    "Radial displacement",
    "P₂(c) = (3c² − 1)/2\nH = sin³θ cos(3φ + 0.68t)\nr = 181 + 83 P₂(cos θ) + 144 H\n    + 18 sin(6θ − 2t)",
    "Here θ is the polar angle and φ is the azimuth. Up to normalization, the first two shape terms are a degree-2 zonal harmonic and a rotating real degree-3 harmonic of order 3. The last sine adds a separate ripple.",
    "The degree-2 term adds 83 units at each pole and subtracts 41.5 at the equator. The phase 0.68t mixes the sine and cosine components of order 3. The final ripple depends only on θ and time and is not a single spherical harmonic. Here r is a signed radial coordinate. Where r dips below zero, the point crosses the origin and appears on the opposite ray. The entire drawing also rotates in the image plane."
  ],
  10: [
    "Shell geometry and ring motion",
    "hᵢ = 1 − (2i + 1)/N\nφᵢ = iπ(3 − √5) + Ωt\nfᵢ = 1 + 0.085 sin(ωᵢt + αᵢ)\n       + 0.035 sin(νᵢt + βᵢ)",
    "Before tilt, node i has height hᵢ and azimuth φᵢ. The inner shell has 96 nodes and turns at −0.18 rad/s. The outer shell has 390 and turns at +0.115 rad/s. Each outer ring has its own pair of frequencies and phases.",
    "The phases αᵢ and βᵢ and angular frequencies ωᵢ and νᵢ are fixed for each ring. For i = 0, …, N − 1, the heights sample the midpoints of equal-area bands on a unit sphere. Nodes are linked when their squared chord distance is less than 21/N. The multiplier fᵢ lies between 0.88 and 1.12 because the sine amplitudes sum to 0.12. It scales both semiaxes of the drawn ellipse. The ±12% bound applies to this pulse alone, independently of foreshortening as the shell turns."
  ],
  11: [
    "A finite Fourier series",
    "r = 222 + 49 sin(3u + 2a + 0.82t)\n    + 27 sin(5u − 3a − 0.56t)\n    + 11 sin(8u + a + t)",
    "The parameter u runs from 0 to 2π around a loop. Loop j has offset a = 2πj/360. The integers 3, 5 and 8 count oscillations per turn. They guarantee closure in u, regardless of the time t.",
    "At fixed a, the third and eighth modes travel toward decreasing u, while the fifth travels toward increasing u. The code starts with (r cos u, r sin u), rescales the vertical coordinate and adds a vertical displacement proportional to r. The plotted distance from the center can therefore differ from r. The apparent shell is a family of planar curves."
  ],
  12: [
    "Interference of two d-like modes",
    "u = 2xy,   v = x² − y²\nδ = 0.64t\nI = |u + v exp(iδ)|²\n  = u² + v² + 2uv cos δ",
    "Here x and y are components of a unit direction, and i is the imaginary unit. Up to normalization, u and v are real d-orbital angular functions of degree 2 and order 2. At δ = π/2 the cross term vanishes, leaving I = (x² + y²)².",
    "The phase difference is imposed for the animation. Two eigenstates of a time-independent Hamiltonian with the same eigenvalue would acquire the same phase factor and retain their relative phase. For a sampled radius r, the drawing weights I by q⁴ exp(4 − 4q), with q = r/154. Thresholding, opacity limits and overlapping points affect the final brightness. The image is an artistic rendering of interference, not a normalized electron probability density."
  ],
  13: [
    "Angular displacement",
    "φᵢ = 2.4i\nβᵢ = 0.59 + 0.24 sin(0.77t + 3zᵢ)\n    + 0.065 sin(φᵢ + 1.7t)\nΔθᵢ = βᵢs² + 0.055s sin(7s − 1.8t + φᵢ)",
    "Here i indexes the filaments, s runs from 0 at the root to 1 at the tip, and zᵢ is the depth of a rotating unit direction. The main bend grows as s². The smaller wave grows linearly with s.",
    "The code rotates each projected direction through Δθᵢ, scales it by the strand length times s, then adds a horizontal sway proportional to s². All three operations leave the root at the origin. The formula describes the rotation step, before the sway. The curves are prescribed geometrically, without a magnetic field or force law."
  ],
  14: [
    "Binary branching",
    "Nₙ = 32 × 2ⁿ\nLₙ = L₀(0.73)ⁿ\nn = 0, 1, …, 6",
    "Nₙ counts branches at generation n. Each daughter spans 73% of its parent’s end-to-end distance. Six rounds of branching give 2,048 terminal tips. L₀ varies between stems. Lₙ measures the chord, not the arc length.",
    "Each starting branch has its own initial span L₀ and pulse phase. The phase is passed to all its descendants. A flash takes the same time to cross each generation, even though the spans shrink. This timing illustrates recursion. It does not model nerve conduction."
  ],
  15: [
    "Ornstein–Uhlenbeck fluctuations",
    "dXₜ = θ(μ − Xₜ) dt + σ dWₜ\nθ = 1.7,  μ = 0,  σ = 0.62",
    "Each of the 2,640 particles has two independent sources of angular motion. X is one fluctuating angular velocity, W is a standard Brownian motion, and θ sets the rate of return to the mean μ. The parameter σ controls the strength of the noise.",
    "At 30 steps per second, each component uses the exact Gaussian transition of the Ornstein–Uhlenbeck process. The drawing adds a latitude-dependent drift and attraction toward 24 moving centers, then normalizes each position to the unit sphere. Particles share these currents but have independent noise. The model applies to the velocity fluctuations, not to the projected positions. Overlapping trails add light and fade over time. The ensemble illustrates stochastic motion. It does not estimate an asset price."
  ],
  16: [
    "Gray–Scott reaction and diffusion",
    "∂u/∂τ = Dᵤ Δu − uv² + F(1 − u)\n∂v/∂τ = Dᵥ Δv + uv² − (F + k)v",
    "Two concentrations, u and v, spread at different rates. The reaction consumes u and produces v. The feed F replenishes u, while F + k controls the loss of v. Bright ridges trace changes in v.",
    "Six connected 130 × 130 grids cover the sphere. Δ is a four-neighbor graph Laplacian with neighbors across face boundaries, an approximation that omits spherical metric corrections. The explicit Euler update uses Dᵤ = 0.16, Dᵥ = 0.08 and one model time unit per step, with 55 steps per animation second. At step τ, F = 0.034 + 0.005 sin(0.003τ) and k = 0.0605 + 0.0026 sin(0.0047τ). A small patch is reseeded every 48 steps after the initial growth period. The rotation is a separate visual effect."
  ]
}
