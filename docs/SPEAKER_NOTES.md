# Speaker notes — 20-minute talk

Generated from the `<aside>` notes in `index.html` by `tools/make_speaker_notes.py` (the same text appears in the presenter view, the **N** panel and the phone remote).
Each main slide's note starts with the timing cue and the spoken text, word for word as in `SCRIPT.md` (stage directions in parentheses). The part after *For questions* holds the mathematics, the precise numbers and the experimental details. Slide 2 keeps its original short note and takes 0:40.
Timing cues add up to 19:20; with 0:40 for slide 2, whose note has no cue, the main talk is 20:00. About 4,500 words of notes for the main talk.
Main talk: slides 1–22. Sources: 23. Backup: 24–57.

### 1. A Tale of Two Valleys: The Hidden Geometry of Excitons  

[0:25] Good afternoon. In this talk, the two valleys are K and K-prime in bilayer graphene, and the hidden geometry is the Berry curvature of the excitons that form there. The question I have been working on with Dr. Marwa Mannai is in blue: can we have topological excitons in biased bilayer graphene?
For questions: The title borrows from Dickens, A Tale of Two Cities.
By topological excitons I mean Berry curvature or topology of the exciton states themselves, as functions of the exciton's centre-of-mass momentum Q, not the well-known topology of the electron bands.
Plan: devices that already move excitons and polaritons; the electrons of biased bilayer graphene; exciton theory; my own calculation (slides 14-19); possible applications. Throughout I keep apart established physics, published results by others, my own model results, and open questions.

### 2. Why excitons?  

An exciton is an electron and a hole bound together, so it carries energy but no net charge. That makes it hard to steer with an ordinary voltage. Our hypothesis is that the geometry of the exciton band gives another handle on its motion, and that hypothesis is untested here.

### 3. Excitons and polaritons already carry information.  

[0:55] Excitons, and polaritons, which are excitons mixed with light, already carry information in the lab. Here are four room-temperature experiments.
(Left to right.) Excitons in a WSe₂ monolayer, guided along a channel and switched by a gate. A polariton transistor on a chip that switches and amplifies light in picoseconds. Polariton spin carried sixty microns and used in a logic gate. And valley routing, where K and K-prime states travel in opposite directions.
(Point to the tags.) Three of the four are polaritons, none is bilayer graphene, and none uses the Berry curvature of the excitons themselves. That is where my work fits.
For questions: Jiang et al., ACS Nano 2025 (Michigan): bare excitons in a WSe₂ monolayer pushed along a one-dimensional guide by a light-engineered force and switched by a gate.
Tassan et al., Light Sci. Appl. 2026 (IBM Research Zurich and collaborators): a polymer in silicon-photonics cavities, 2 × 2 µm², picosecond switching, amplification up to 60×.
Shi et al., Nat. Mater. 2025: perovskite microcavity; circular polarization (the polariton spin) travels 60 µm; a NOT gate and a spin-polarized beam splitter.
Jin et al., Nat. Commun. 2024: patterned perovskite valley-Hall lattice; topological kink states, gap about 9 meV; K and K′ states propagate in opposite directions. The topology is engineered into the photonic lattice, not intrinsic to the excitons.

### 4. Spin information travels 92 µm at room temperature.  

[1:15] This is the paper Dr. Mannai recommended, by Shang and colleagues in Nature Materials. The headline: spin-polarized polaritons travel ninety-two microns at room temperature, with an ordinary off-resonant laser.
(Point to the steps.) Three ingredients. First, bright excitons in a WS₂ monolayer mix with light in a waveguide and form long-lived, fast polaritons. Second, WS₂ also has dark excitons. Ordinary pumping fills them, and they act as a built-in source for both TE and TM guided modes. Third, TE and TM modes propagate differently, which turns linear polarization into circular: the optical spin Hall effect. (Point to the maps.) That gives these eight spin domains, and spin reaching across a hundred-micron cavity.
Long-range spin transport at room temperature is a step towards spin-polaritonic logic. (Orange box.) But the mechanism is the spin–orbit coupling of light in WS₂. It is not exciton Berry curvature, and it does not test my calculation. It is motivation.
For questions: Shang et al., Nat. Mater. (published 2 November 2026), with a research briefing by Zúñiga-Pérez and Malpuech. Spin-polarized polariton currents propagate 92 ± 1 µm at room temperature, with non-resonant pumping and a degree of circular polarization above 75 %. The briefing says this is one to two orders of magnitude further than electron spins travel, while the polaritons keep their nonlinearity.
Bright excitons have in-plane dipoles and couple to the guided modes of a SiN waveguide; the photons are below the light cone, so the polaritons live longer and move faster than in a vertical cavity.
Dark excitons have out-of-plane dipoles at lower energy. Under off-resonant pumping they act as a linearly polarized source that feeds a coherent superposition of quasi-TE and quasi-TM modes; normally that needs resonant excitation or a condensate.
Applications proposed by the authors: concatenated spin logic gates and integrated spin-polaritonic circuits; still missing are spin amplifiers and memories.
Figure from the Nature Materials research briefing, © the authors.

### 5. Bilayer graphene already works inside a cavity.  

[0:45] Why bilayer graphene? Because a gate tunes its band gap, and it already works in a cavity.
(Left.) This year, a group at ETH Zürich put gated bilayer graphene in a terahertz cavity and reached ultrastrong coupling. The cavity even creates an exciton-like state, but that binding comes from photons, at five kelvin, so it is not our exciton. (Right.) Duarte and colleagues predict exciton-polaritons whose branches are tuned by the bias, at the same hundred milli-electron-volts I use.
What is missing is the geometry of the exciton states themselves.
For questions: Helmrich et al., Nature 654, 361 (2026), ETH Zürich: dual-gated AB bilayer under a terahertz bow-tie resonator. The displacement field tunes the gap through the cavity frequency; coupling about 40 % of the photon frequency. A cavity-induced, exciton-like state (LP) is pulled out of the electron–hole continuum. The binding is photon-mediated, at gaps of a few meV and 5 K; ordinary Coulomb excitons were not resolved.
Duarte et al., Phys. Rev. B 111, 075411 (2025): theory of exciton-polaritons in biased bilayer graphene in an optical microcavity; the bias changes the exciton energy, the Hopfield mixing and the Rabi splitting. Excitons enter through a fitted Elliott model, with no geometry. Not yet measured.

### 6. Four orbitals and one gate-controlled bias.  

[1:10] To get there, we need the electrons first. (Point to the diagram.) AB bilayer graphene has four carbon sites per unit cell: A1 and B1 in the top layer, A2 and B2 in the bottom. Each site contributes one p-z orbital, so the tight-binding Hamiltonian is four by four.
Gamma-zero, three electron-volts, is the in-plane hopping. Gamma-one, 0.4 electron-volts, couples B1 and A2, which sit directly on top of each other. Gamma-three is a weaker skew hopping that warps the bands. The gate enters in one place only: a potential of plus U over two on the top layer and minus U over two on the bottom.
I use the lattice form over the whole Brillouin zone, because the exciton calculation involves both valleys. Near K it reduces to the familiar continuum model.
For questions: g(k) is the sum over the three nearest-neighbour vectors of exp(ik·δ). Near K, g ≈ −(√3a/2)(pₓ − ip_y), and the matrix reduces exactly to the continuum Hamiltonian; the code checks this numerically to 10⁻¹¹ eV.
The whole-zone form is needed because the screening and exchange sums run over the entire zone, including both valleys.
This is the established tight-binding model of McCann and Koshino; the parameters are standard values, not fitted to a device. Continuum derivations are in Appendix A.

### 7. A band gap you can dial.  

[0:55] Without bias, the two low-energy bands touch at K and K-prime, with an approximately parabolic dispersion. Switching on U opens a gap of order U. (Point to the animation.) As U grows, the band edge moves off K onto a small ring: the Mexican-hat shape.
Published calculations give gaps up to about three hundred milli-electron-volts; for the exciton calculation I fix U at one hundred.
The key point for later: the exciton is built from these conduction and valence states. So the exciton calculation needs not only their energies, but also their Bloch eigenstates.
For questions: Effective mass m* ≈ γ₁/2v², because the dimer orbitals are pushed away to ±γ₁. γ₃ adds trigonal warping close to the touching point (Appendix A).
The formula on the slide is the leading two-band result, E ≈ ±√(U²/4 + (ħ²p²/2m*)²). The full four-band result has the slight Mexican-hat shape shown in the animation.
Gaps up to about 300 meV at strong field: Sauer and Pedersen (DFT). In the discretized model at U = 100 meV, the lowest electron–hole pair energy at Q = 0 is about 93 meV, the continuum threshold used on slide 15.

### 8. Electronic Berry curvature flips with the bias.  

[1:30] Now the electronic topology. This is established physics, which I re-derived as my starting point. Electronic Berry curvature describes how the phase of a Bloch state changes as k goes around a small loop; it acts like a magnetic field in momentum space.
(Point to the animation.) Here it is concentrated near the band edge, it has three lobes because of trigonal warping, it is opposite in K and K-prime, and it flips sign when the bias reverses.
Integrating it over one valley gives the valley Chern number: minus or plus one, depending on the sign of U. The two valleys cancel, so the total Chern number is zero, but the valley difference reverses with the gate. That is the origin of valley Hall physics in this material. [cut if late] It also explains topological kink states at domain walls.
(Orange line.) All of this is about single electrons, in k. The exciton Berry curvature, as a function of the exciton momentum Q, has to be calculated separately.
For questions: Conduction band, two-band model: C(K) = −sgn U and C(K′) = +sgn U. Appendix A derives this and shows that trigonal warping does not change it. The valley difference is ±2 and reverses with the gate.
The animation is from my two-band model as U sweeps from +100 to −100 meV; blue is negative, red positive electronic Berry curvature.
Opposite signs in K and K′ follow from time-reversal symmetry; the sign change with U follows from layer inversion.

### 9. The story, in one picture.  

[0:45] This animation is a cartoon, not a calculation. Light excites an electron into the conduction band and leaves a hole behind. Their Coulomb attraction binds them into an exciton, which moves as one neutral object.
(As the exciton bends.) The sideways bend at the end is the question of this talk: does the exciton band have a Berry curvature that could deflect it?
For questions: The picture draws the electron in the top layer and the hole in the bottom layer for clarity. In the real calculation each exciton state is a superposition of many electron–hole configurations, including both layers and both valleys.
The animation is kept unchanged from the earlier version of the talk.

### 10. A composite boson with its own momentum Q.  

[0:30] Two kinds of particle to keep apart. A bare exciton is the bound electron–hole pair; an exciton-polariton also mixes in a cavity photon, so its mass and lifetime are different. Today is about bare excitons.
The key variable is Q, the momentum of the whole pair. Exciton Berry curvature is defined in Q, not in the electron momentum k.
For questions: At low density, when pairs do not overlap, excitons behave approximately as bosons; at high density the fermionic constituents matter again.
Convention: electron at k + Q/2, valence state at k − Q/2, so the pair carries total momentum Q and k labels the relative motion. Each exciton state gives a band E_S(Q).
Bosonic statistics alone gives none of condensation, topological order or protected transport.

### 11. Solving for excitons at finite momentum Q.  

[1:20] To include electron–hole interactions, I solve the Bethe–Salpeter equation using the electronic states from the tight-binding Hamiltonian.
(Top line.) An exciton at momentum Q is a superposition of electron–hole pairs, with the electron at k plus Q over two and the hole at k minus Q over two. With two conduction and two valence bands there are four transitions at each k, and both valleys are in the same matrix.
(Second line.) The equation has three parts. First, the independent electron–hole excitation energies on the diagonal. Second, the screened Coulomb attraction, which binds the pair. Third, electron–hole exchange, which is repulsive and can move the pair between valleys, so it couples K and K-prime excitons.
(Right.) Why finite Q? Exciton Berry curvature describes how the exciton states change with Q, so I need solutions on a grid of Q around zero, not only at Q equals zero. (Box.) And the weights A alone are not enough: I also need the Bloch states they multiply.
For questions: First line: c† creates an electron in conduction band c at k + Q/2; c removes an electron from valence band v at k − Q/2, which leaves the hole. The coefficients A are the exciton wavefunction in the space of pairs.
Second line: Bethe–Salpeter equation in the Tamm–Dancoff approximation. Diagonal: E_c(k+Q/2) − E_v(k−Q/2). K^d: direct term, the screened attraction. K^x: exchange, the pair annihilating and re-creating; the factor 2 is for spin singlets.
Gauge: each A is defined relative to an arbitrary phase of each Bloch state, so the Berry curvature cannot be obtained from A alone; it needs A together with the Bloch states (slide 17).
The structure is the standard one (ABINIT, Sauer–Pedersen); the kernels I use are in Appendix C.

### 12. Bright, dark, and a field-driven crossing.  

[1:10] One more piece of published physics. Bright excitons couple to light; dark excitons do not. In bilayer graphene, the lowest exciton is mostly dark because of an angular-momentum selection rule. Sauer and Pedersen showed that near 240 millivolts per ångström a bright state moves below it. This crossing changes which state couples to light; on its own, it is not a topological transition.
(Box.) My model is consistent with the dark character: at my bias, the lowest pair has only about fourteen percent of the dipole strength of the brightest low-lying state. I did not sweep the field, so I make no claim about a crossing.
And a link back to WS₂: there, too, dark excitons turned out to matter, for a different microscopic reason.
For questions: Sauer and Pedersen, PRB 105, 115416 (2022): DFT-based Bethe–Salpeter calculation for biased bilayer graphene. Their figure shows absorption from 60 to 300 mV/Å. The crossing position is nearly the same for suspended and hBN-encapsulated samples. This is their result, not mine.
Selection rule: in the rotationally symmetric picture the band pseudospin contributes angular momentum ∓2 in K and K′, so a 1s exciton has total angular momentum ±2 and is dark, while normal-incidence light needs ±1; trigonal warping relaxes this weakly (Appendix B).
My number: ≈ 0.14 of the dipole strength of the brightest of the six lowest states, on a coarse 456-point check grid. Their field in mV/Å and my U are not directly interchangeable because of screening.
In WS₂ the dark state has an out-of-plane dipole that couples to TM-like waveguide modes; in bilayer graphene darkness comes from the angular-momentum selection rule.

### 13. Electronic valley Chern numbers are established.  

[0:15] So the electronic valley Chern numbers are established. The question is whether the excitons have Berry curvature of their own. The next six slides are my calculation.
For questions: Six slides: the calculation, the exciton energies, the exciton Berry curvature, why it is non-Abelian, the numerical checks, and the interpretation. Then one slide on possible applications.

### 14. From the Hamiltonian to exciton Berry curvature.  

[1:00] I implemented the numerical calculations in Python. (Point along the row.) First, I construct the four-orbital tight-binding Hamiltonian and diagonalize it to get the electronic energies and Bloch eigenstates. I then construct the finite-Q Bethe–Salpeter Hamiltonian, with screened direct attraction and exchange, and solve it for the exciton energies and wavefunctions. The largest calculation couples nearly eight thousand electron–hole configurations.
From the solutions I identify the lowest, nearly degenerate exciton doublet, and calculate its non-Abelian Berry curvature using gauge-covariant Wilson loops. (Right.) The parameters are standard model values, not a specific device.
For questions: Code: Python with NumPy and SciPy, written for this project (BLG_multiband_Berry).
Largest calculation: 1980 k points × 4 transitions = 7920 coupled electron–hole configurations, solved with an iterative block Davidson method and checked against dense diagonalization on a smaller grid.
The k grid covers the full zone and is much denser around K and K′, because the low-energy valleys are narrow; a coarse uniform grid gives wrong exciton energies.
Screening: static RPA polarization from the same electronic states, resolved by layer, so intra- and interlayer interactions are screened differently. Exchange for spin singlets with 19 reciprocal-lattice vectors (37 checked).
Parameters: γ₀ = 3.0, γ₁ = 0.40, γ₃ = 0.30 eV; a = 2.46 Å; U = +100 meV; κ = 4.5 (uniform dielectric environment); layer spacing 3.35 Å; Gaussian orbital radius 0.6 Å as a short-distance form factor. Neutral, T = 0; gates and anisotropic hBN are not modelled.

### 15. The lowest excitons form a bound, nearly degenerate pair.  

[1:00] The first result is the exciton energies. (Left.) The lowest excitation is at about seventy milli-electron-volts, and the binding energy is about twenty-three: the energy needed to separate the electron and hole. The lowest level is really two nearly degenerate states, one K-like and one K-prime-like, split by only about a nano-electron-volt.
The next exciton states are nine milli-electron-volts higher, so this pair is well separated from the rest. That separation is what lets me treat the pair as one well-defined subspace. (Right.) When the exciton moves, its energy rises like a particle with mass, and the two states split slightly.
For questions: Most refined run: 1980 k points in the BSE, screening on 5712 k points. Lowest exciton 70.016 meV; lowest free electron–hole pair on the same grid 92.790 meV; binding 22.77 meV relative to that discrete threshold, the consistent reference within this calculation.
Splitting of the doublet at Q = 0: 1.3 × 10⁻⁹ eV. The K-like and K′-like excitons are related by time reversal and mixed by exchange.
Separation to the next exciton: 9.32 meV at Q = 0, 9.25 meV including the corners of the standard Wilson loop, and at least 9.0 meV over the whole local map.
The right panel uses the 864-point grid, so it starts at 70.8 meV. Model results with assumed parameters; not measurements and not GW-corrected.

### 16. Opposite Exciton Berry Curvature in the Two Valleys.  

[1:30] This is the central result. (Point to the two maps.) Each tile is one Q point I calculated, and its colour is set by the calculated value. Blue means negative Berry curvature, red means positive, and stronger colour means a larger magnitude. The exciton Berry curvature is largest at Q equals zero, about seven hundred and thirty square ångström, and it has opposite signs in the two valleys.
The two lowest excitons are nearly degenerate, so their Berry curvature is calculated together. The result is a two-by-two Berry-curvature matrix, and its two eigenvalues, lambda-minus and lambda-plus, are the two maps. Each eigenvalue belongs to a state that is more than ninety-nine point nine percent in one valley: the left map is the K-like state, the right map the K-prime-like state. So the K-like and K-prime-like excitons have opposite Berry curvature, as time-reversal symmetry requires.
Two cautions. These are eigenvalues for a two-state subspace, not Berry curvatures of two separate bands. And the calculation covers a small region near Q equals zero, not the full exciton Brillouin zone.
For questions: Most refined value at Q = 0: λ∓ = ∓733.85 Å² (1980 k points, smallest Wilson loop, side 3.75 × 10⁻⁴ Å⁻¹). I quote ≈ 730 Å² because the numerical uncertainty is much larger than the last digits.
The map: 5 × 5 points with |Qₓ|, |Q_y| ≤ 0.008 Å⁻¹, under 0.7 % of Γ–K even at the corners, on the 864-point grid, hence 741 Å² at the centre. Off-centre values 312–483 Å². Tile colours are the calculated values on a fixed ±800 Å² scale; no interpolation between points.
Valley polarization of the two eigenvectors: +0.999912 (λ₋, K) and −0.999912 (λ₊, K′), measured at Q = 0.
Scale: √734 Å² ≈ 27 Å, a length of the order of the exciton size here.
Bias reversal U → −U (456-point grid only): the same pair of values, with the valley assignment swapped. Links on the slide: bias reversal check and single states vs doublet (Appendix C).

### 17. Because the two lowest excitons are nearly degenerate, we calculate the Berry curvature of their combined subspace.  

[1:00] Why calculate the Berry curvature of the pair? Because the two states are nearly degenerate, a single energy eigenstate is not a smooth function of Q. (Point to the discs.) A tiny step in Q can rotate the lowest state almost entirely into the other one, so its own Berry phase is ill-defined. The two-state subspace, the green disc, changes smoothly.
(Top.) So I compute overlaps between exciton states at neighbouring Q, including the electron and hole Bloch states, so arbitrary phases cancel. Multiplying them around a small square gives a Wilson loop, and its eigenphases give the Berry-curvature eigenvalues. (Box.) The subspace gives about plus and minus seven hundred and thirty square ångström; the single energy branches give Berry curvature compatible with zero.
For questions: Overlap diagnostics: around the smallest loop at Q = 0, the overlap of the lowest energy state with itself drops to 0.012, so its Abelian Berry phase is meaningless there. For the two-state subspace, the smallest singular value of the overlap matrix M is at least 0.9996 everywhere on the map.
M_ST(Q,Q′) = BSE weights of the two states × electron Bloch overlap (k+Q/2, k+Q′/2) × valence Bloch overlap (k−Q′/2, k−Q/2), summed over band pairs. Differentiating A directly would give a gauge-dependent answer.
From each M take the closest unitary via the SVD and multiply around a small square: the Wilson loop W. With A = i⟨X|∇_Q X⟩, the eigenphases of W divided by the loop area give the eigenvalues of the Berry-curvature matrix F_xy. A U(2) rotation inside the doublet conjugates W and F, so the eigenvalues are basis-independent; tested with random U(2) rotations.
Single exchange-mixed branches, away from the central degeneracy: |Ω| < 4 × 10⁻⁷ Å² at all tested points. Interpretation: exchange makes the energy eigenstates nearly equal K/K′ mixtures, whose opposite Berry curvatures cancel.

### 18. Stable under grid refinement and gauge changes.  

[0:30] Can we trust the number? Refining the grid moves it from about 770 to 740 to 736 square ångström, so the scale is stable, although not converged to the last digit. Random gauge changes leave it unchanged.
[cut if late] What remains are the physical approximations, such as static screening.
For questions: (a) Fixed loop side 1.5 × 10⁻³ Å⁻¹: 771.3 (456 k), 741.5 (864 k), 735.9 Å² (1980 k). The exciton energy over the same refinement goes from 71.0 to 70.0 meV.
(b) At 1980 k, halving the loop side twice: 735.9, 734.9, 733.8 Å². A finite Wilson loop measures the average Berry-curvature flux through the square; the Berry curvature peaks at Q = 0, so smaller loops approach the local value from above.
Gauge checks: random phases of all Bloch states change the Berry curvature by 6 × 10⁻¹⁰ Å²; random U(2) rotations of the doublet change the eigenvalues by about 10⁻⁹ Å².
Screening grid level 7 → 8: Δ|λ| ≈ 0.002 Å², energy 0.003 meV. Exchange sum 19 → 37 reciprocal vectors: Δ|λ| ≈ 0.0006 Å². Doublet ≥ 9.0 meV below the third state over the whole map. Iterative solver reproduces dense diagonalization.
Not claimed: full k-grid convergence, or survival of the number once static screening, no GW, Tamm–Dancoff and model orbitals are replaced. Convergence within a model is not agreement with experiment.

### 19. What we calculated, and what remains open.  

[0:45] Back to the question. What I calculated: opposite Berry-curvature eigenvalues of about seven hundred and thirty square ångström, strong valley polarization, and a nearly degenerate lowest doublet that is well separated from other states.
What remains open: I calculated the Berry curvature only near Q equals zero, so I have not calculated a Chern number or any global invariant. There is no transport calculation or measurement yet, and no device model. So: substantial, valley-contrasting exciton Berry curvature; topology in the strong sense remains open.
For questions: The trace λ₊ + λ₋ of the Berry-curvature matrix is zero to 6 × 10⁻⁹ Å² on the local map, as time-reversal symmetry suggests. A Chern number of the doublet would be the integral of the trace over the whole exciton Brillouin zone; a local zero does not determine it, and it has not been calculated.
A valley-resolved exciton invariant would need the Berry curvature over the whole exciton Brillouin zone, with the doublet isolated everywhere, or a Wilson-loop spectrum on closed paths.
Bias reversal: tested once, on the 456-point grid. No edge-state or transport calculation, and no measurement.
Not in the model: GW corrections, dynamic screening, spin–orbit coupling, triplets, phonons and disorder, a full ab initio dielectric response, a calibrated device environment. I do not claim a topological exciton insulator.

### 20. Can exciton geometry steer information?  

[1:15] Could this ever be useful? These are proposed research directions, not results.
(Left.) Direction A, valley-dependent exciton transport. Under a suitable force, Berry curvature adds a velocity perpendicular to the force. Since the K-like and K-prime-like excitons have opposite Berry curvature, they would drift to opposite sides. Because the lowest excitons form a nearly degenerate doublet, a complete treatment needs non-Abelian wavepacket dynamics, plus a realistic force on a neutral exciton and the rate of intervalley mixing.
(Right.) Direction B, electrically tunable exciton-polaritons. If these excitons couple to cavity photons, the gate could tune the polariton energies. The next calculations would be the optical dipole matrix elements, the light–matter coupling, and the losses.
(Bottom.) Spin and valley transport already work in other materials, and bilayer graphene already works in cavities. Intrinsic exciton Berry curvature in bilayer graphene is the missing piece.
For questions: A: in the semiclassical picture the anomalous velocity is perpendicular to the force and proportional to the Berry curvature. Possible forces on a neutral exciton: a field gradient, strain, or a dielectric pattern. Exchange mixes K and K′, so a valley-polarized packet will not stay polarized; the intervalley coherence and relaxation times decide whether a drift survives.
B: the route of Duarte and colleagues, but starting from these exciton states: optical transition dipoles, light–matter coupling to a given cavity, detuning, Hopfield mixing and linewidths. The lowest doublet is optically weak (slide 12), so brighter states may dominate the coupling. One could then ask whether the polaritons inherit any valley-contrasting geometry, for example in their polarization response.
Context: spin carried 60–92 µm in perovskite and WS₂ polaritons; valley routing in an engineered perovskite lattice; bilayer graphene ultrastrongly coupled to a cavity; Thompson et al. (Nat. Commun. 2025) predict that exciton quantum geometry can enhance diffusion.

### 21. Ateno AX.  

[0:20] Twenty seconds on Ateno, which I co-founded. We are building a chip for on-device 3D mapping, so robots can map places where GPS fails, such as tunnels and warehouses. Our FPGA prototype became 3.9 times faster in ten days; silicon is next.
For questions: Gaussian-splat mapping; the FPGA prototype renders a 1080p frame of 173,161 Gaussians; per-frame time went from 1.02 s to 262 ms. Early stage: no silicon yet; tape-out with design partners is next.

### 22. Can we have topological excitons in biased bilayer graphene?  

[1:05] To conclude, back to the question on the cover. Established physics: the electrons of biased bilayer graphene have valley Chern numbers that reverse with the bias, and bright and dark excitons, polariton spin transport and bilayer graphene in cavities are all published. My calculated result: the lowest, nearly degenerate exciton doublet has opposite Berry curvature in the two valleys, about seven hundred and thirty square ångström near Q equals zero. Remaining questions: a global invariant, a measurable transport response, and device-level modelling.
So, can we have topological excitons in biased bilayer graphene? We have found the hidden geometry. Whether it becomes topology is the next chapter of the tale.
Thank you to Dr. Mannai and to CQTS. I am happy to take questions.
For questions: Calculated in a four-orbital, two-valley, finite-Q Bethe–Salpeter model with RPA screening and exchange; stable under gauge changes and grid refinement within the model.
Derivations, convergence tables and checks are in the appendix (slides 24–57).

### 23. Sources.  

Every entry links to its source. Electronic figures come from my own continuum and lattice models with McCann–Koshino parameters; the exciton figures on the published-physics slides are reproduced from Sauer and Pedersen with attribution. All exciton Berry-curvature numbers and plots are from my own lattice Bethe–Salpeter calculation, generated directly from its saved output files.
The device and polariton papers are grouped as experiments or theory. The WS₂ spin-current figure is from the Nature Materials research briefing, copyright the authors; the bilayer-graphene cavity and polariton figures are reused under CC BY 4.0.

## Appendix (backup, for questions)

### 24. Appendix.  

Stop here in the main talk. These slides are for questions. Click a section title to jump straight to it. Section C holds every number behind the results slides.

### 25. Four bands, then two, with threefold warping.  

We start from the standard four-band model of bilayer graphene and reduce it to two low-energy bands. Skew hopping warps the band edge into a threefold pattern, which matters because excitons are built from these states. This is my own analytic working calculation, and the seven-step derivation is in the appendix.

### 26. The four-band Hamiltonian.  

Basis A1, B1, A2, B2 near valley K. Intralayer Dirac hopping alpha0 pi on the off-diagonal blocks, the dimer coupling gamma1 between B1 and A2, the skew hopping alpha3 between the non-dimer sites, and plus or minus U over 2 on the diagonal. K-prime follows by time reversal. Every result in the next slides is derived from this matrix.

### 27. Eliminating the dimer sites.  

The dimer sites B1 and A2 are pushed to plus or minus gamma1 by the strong interlayer bond. Eliminating them with a Schur complement and expanding to leading order in E over gamma1 gives an effective two-band Hamiltonian on the non-dimer sites A1 and B2. The only second-order path is A1 to B1, across the dimer bond, then A2 to B2, which produces the quadratic term minus alpha0 squared over gamma1 times pi-dagger squared; the skew hop gives the linear alpha3 pi term directly.

### 28. Spectrum and threefold symmetry.  

Writing pi = k e^(i theta), h has two terms with different winding. Their interference gives the cos 3 theta term in |h| squared, which is the analytic origin of trigonal warping. The exact four-band secular equation is quadratic in E squared, and its constant term contains the same cos 3 theta piece, minus 2 gamma1 alpha3 alpha0 squared k cubed cos 3 theta. Because cos 3(theta + 2 pi/3) = cos 3 theta, the spectrum is invariant under 2 pi/3 rotations only: C infinity is reduced to C3. With gamma3 = 0 the angle drops out of the determinant altogether.

### 29. Where the bands touch.  

At zero bias, a band touching requires h = 0. Factoring out k e^(-2i theta) leaves alpha3 e^(3i theta) = beta k. Since k is real and positive, e^(3i theta) = 1, so theta = 0, 2 pi/3, 4 pi/3, at radius k_s = alpha3/beta = 2 gamma1 gamma3 over root 3 a gamma0 squared, about 6.26 times 10^-3 inverse angstrom. Together with k = 0 this gives one central and three satellite Dirac points, plotted on the right.

### 30. Winding numbers, computed.  

Definition: the winding number counts how many times the pseudospin vector d rotates as k goes once around a contour. Without gamma3, d = minus beta k squared (cos 2 theta, sin 2 theta); the numerator of the winding integrand is 2 beta squared k^4 and the denominator beta squared k^4, so w = +2 exactly. With gamma3, near k = 0 the linear term dominates, d is approximately alpha3 (kx, -ky), which rotates clockwise: w = -1. Expanding around the satellite at (k_s, 0), the constant terms cancel because beta k_s = alpha3, and the Jacobian is diag(-alpha3, -3 alpha3) with positive determinant, so w = +1. C3 maps the satellites onto each other preserving orientation. Total: -1 + 3 = +2.

### 31. Watch the pseudospin wind.  

Animation of the winding numbers derived on the previous slide. Left: k goes once around K. Middle: for the quadratic touching (gamma3 = 0), d = -beta k^2 (cos 2 theta, sin 2 theta) turns twice in the same direction: w = +2. Right: near the central Dirac point with gamma3, d is approximately alpha3 (kx, -ky), which turns once the other way: w = -1. The counters show the accumulated winding.

### 32. Berry curvature in closed form.  

For a two-band Hamiltonian d dot sigma, the Berry curvature is minus-plus one half d dot the cross product of its momentum derivatives over |d| cubed. With d = (alpha3 kx - beta(kx^2 - ky^2), -alpha3 ky - 2 beta kx ky, u) the cross product has only a z component, 4 beta^2 k^2 - alpha3^2, and the triple product is u times that. Hence the closed form. Two corollaries: the Berry curvature is odd in U, so reversing the bias reverses the valley Hall response while the energies are even; and the Berry curvature changes sign on the ring k = alpha3 / 2 beta, which is where the lobes in the Berry-curvature animation come from.

### 33. Valley Chern number, integrated.  

Integrate the Berry curvature over the plane at gamma3 = 0, where it is independent of theta. The angular integral gives 2 pi; the radial integral is minus-plus 2 u beta squared times integral of k cubed over (u^2 + beta^2 k^4)^(3/2). Substituting t = beta k^2 turns it into minus-plus u times integral of t over (u^2 + t^2)^(3/2), whose antiderivative is minus 1 over root(u^2 + t^2). Evaluated from 0 to infinity this gives minus-plus u over |u|, so C = minus-plus sgn U. K-prime has the opposite sign by time reversal, so the net charge Chern number vanishes; what survives is a valley Chern number.

### 34. Why γ₃ cannot change it.  

Two independent arguments that trigonal warping leaves the valley Chern number unchanged. First, topological: for nonzero bias the gap 2 root(u^2 + |h|^2) is at least |U| everywhere, so turning on gamma3 is an adiabatic deformation, and the Chern number is fixed by the asymptotic winding, w infinity = 2, giving minus-plus sgn u. Second, local: each massive Dirac point contributes minus-plus w_D over 2 times sgn u. The central point (w = -1) gives plus-minus one half, the three satellites (w = +1) give minus-plus three halves; the sum is minus-plus sgn U, the same answer. These are two-band results; the four-band values remain predictions to be checked with a converged four-band integration.

### 35. The exciton, as an equation.  

Note on conventions: this slide follows the Sauer–Pedersen notation with the electron at k + Q and the hole at k. My own calculation uses the symmetric choice, electron at k + Q/2 and valence state at k − Q/2 (Appendix C). The two labelings are related by a shift of k; the geometry calculation must use one convention consistently, and mine is the symmetric one. The exciton at centre-of-mass momentum Q is a superposition of electron-hole transitions with Bethe-Salpeter coefficients A. The BSE is an eigenvalue problem: band energy differences plus a kernel with a screened direct attraction and a repulsive exchange part. In a bilayer the direct kernel splits into intralayer and interlayer pieces; the interlayer one is softened by the vertical separation 2d of about 3.48 angstroms. The optical matrix element P is a coherent sum of single-transition matrix elements weighted by A, so contributions can cancel (dark) or add (bright). The exciton energy is the gap minus the binding energy.

### 36. Why the ground exciton is dark.  

In the rotationally symmetric continuum picture, the exciton carries total angular momentum m = m_pseudo + m_env, with m_pseudo = -2 in K and +2 in K-prime. Normal-incidence light needs m = plus or minus 1. A 1s envelope has m_env = 0, so m = plus or minus 2: forbidden, dark. A 2p envelope with m_env = plus or minus 1 gives m = plus or minus 1: bright. Trigonal warping reduces C infinity to C3, where angular momentum is only defined modulo 3, and -2 is congruent to +1 mod 3, so the coupling is allowed by symmetry but small, set by the warping strength. That is why the ground state is mostly, not completely, dark. The emission rate goes as |P| squared times sin squared phi, the classical dipole pattern.

### 37. Interlayer, anti-aligned excitons.  

At low field the anti-aligned interlayer configuration dominates: hole bottom, electron top, dipole opposite to the field, because of the bias-induced charge redistribution. As the field grows, intralayer weight increases, the electron-hole overlap and so |P| grow: this links to the dark-to-bright switch. The field controls the layer composition, hence the dipole, of the composite.

### 38. Light-like excitons from exchange.  

Exchange couples the K and K-prime excitons. Its matrix element is proportional to 1/Q times (Q dot p_K star)(Q dot p_K-prime), where p is the interband momentum matrix element at the valley. The numerator is quadratic in Q and the prefactor removes one power, so the coupling is linear in Q, and the splitting 2|<K|v_x|K-prime>| is linear in Q. One combination becomes light-like, E0 + alpha|Q|, with P parallel to Q; the other is particle-like, E0 + hbar^2 Q^2 / 2M, with P perpendicular to Q. For the dark exciton p is approximately zero, so the same formula predicts almost no splitting, which is what the DFT-BSE calculation finds.

### 39. Light cone, lifetime, temperature.  

Radiative decay must conserve energy and in-plane momentum, so only excitons with Q below omega over c can emit directly: the light cone. With hbar omega = 0.2 eV and hbar c = 1973 eV angstrom this is about 10^-4 inverse angstrom, a hundred times smaller than the inter-minivalley scale, so the trigonal anisotropy barely matters for emission. The observable rate is a Boltzmann average over exciton bands and momenta; the lifetime is its inverse. With a dark ground state, tau first drops as bright states are populated above the onset temperature (E3 - E1)/4 k_B, then rises again as excitons spread outside the light cone. The emission angle follows from sin theta = cQ/omega.

### 40. Why τ(T) drops, then rises.  

Schematic with illustrative parameters, not the paper data. Left: dark and bright exciton bands with their thermal populations; the yellow strip is the light cone, exaggerated for visibility. Right: the resulting radiative lifetime. At low T almost everything sits in the dark state, so tau is long. As T rises the bright band is populated and tau drops. At higher T excitons spread to large Q, outside the light cone, and tau rises again. This reproduces qualitatively the non-monotonic tau(T) found by Sauer and Pedersen.

### 41. Minivalleys imprint on the exciton band.  

This is the exciton energy plotted against its own momentum Q. The threefold pattern of the electrons shows up in the exciton band at higher field. But this is only energy, so it says nothing yet about exciton Berry curvature, which is the quantity we want.

### 42. Interaction model used in the calculation.  

Backup: the interaction model. The polarization Π is computed from the same four-band electronic states as the BSE, at T = 0 for the neutral insulator, resolved into the two layers, with a factor 2 for spin; both valleys are already in the full-zone k sum. V is the bare layer-resolved Coulomb interaction in a uniform dielectric κ = 4.5, with the Gaussian orbital form factor exp(−r_o²q²/2), r_o = 0.6 Å, which sets the short-distance behaviour; it is a model form factor, not an ab initio pz orbital. W = (1 − VΠ)⁻¹V.
Approximations: Π is averaged over six directions of q and interpolated on 110 logarithmic points, so it keeps the dependence on |q| and the layer matrix but not the full angular dependence; the full dielectric matrix in G, G′ is not computed; W is static. No adjustable screening wavevector from my earlier models is used.
Direct kernel: D sums W over reciprocal vectors with the orbital phase factors exp(iG·(τa − τb)), with orbital positions τ = (0, δ1, δ1, 2δ1). Exchange uses transition densities u*_c u_v, the unscreened V and momentum Q + G with 19 vectors G (37 checked); at Q = G = 0 the divergent term cancels by orthogonality of c and v while a finite interlayer term survives.

### 43. Every run behind the results.  

Backup: the full convergence record. All rows are from the JSON output files. The trend with BSE grid is monotonic: 771 → 741 → 736 Å², with the energy settling near 70.0 meV; the screening grid matters far less than the BSE grid (the two 1980 rows differ by 0.002 Å² and 0.003 meV). The loop-size series shows the finite-loop average approaching the local value. The min-link column is the smallest singular value of the doublet overlap on the loop: always above 0.997, so the subspace is well transported. The 192-point grid is a cautionary example: a coarse uniform grid misses the narrow valleys and gives an unphysical answer (128 meV, 35 Å²), which is why the production grids are dense near K and K′. I did not extrapolate to infinite k-point density, and I do not claim full convergence.

### 44. Checks of gauge invariance and numerics.  

Backup: the individual checks, all from the output files. Re-solving the BSE after random phases on every electronic eigenvector changes the energies only at machine precision, and the Berry curvature by 6 × 10⁻¹⁰ Å²; random U(2) rotations of the exciton pair change the Berry-curvature eigenvalues by ~10⁻⁹ Å². The Hamiltonian satisfies H(k+G) = D†(G) H(k) D(G) with the orbital phase matrix to 6 × 10⁻¹⁵ eV, and reduces to my continuum Hamiltonian near K to 10⁻¹¹ eV. I independently rebuilt every Wilson loop of the map from the stored raw 2×2 overlap matrices: agreement to 6 × 10⁻¹⁰ Å².
One important caveat: invariance under phases and U(2) rotations does not mean independence of every convention. Exciton Berry curvature depends on which point of the pair is used as the coordinate — electron, hole or centre — and on the orbital embedding. I use the symmetric centre and the embedding τ = (0, δ1, δ1, 2δ1) throughout; results with other conventions would differ by well-understood terms (see Exciton Berryology).

### 45. Reversing U swaps the valleys, not the pair of values.  

Optional results slide: bias reversal. On the 456-point check grid at loop side 1.5 × 10⁻³ Å⁻¹, U = +100 meV gives λ₋ = −771.27 Å² with a K-polarized eigenvector and λ₊ = +771.27 Å² K′-polarized. At U = −100 meV the values are identical but the valley assignment is swapped: now the negative eigenvalue is K′-like. So the bias reverses the valley-associated sign — just as it reverses the electron valley Chern numbers — while the unordered pair {−λ, +λ} stays the same. This is one reverse-bias test, not a field sweep; I do not draw any curve of λ versus U.
Second check on the same grid: switching exchange off changes |λ| from 771.3 to 764.8 Å², under 1%, and makes the valley polarization even purer (0.999998). So the Berry curvature belongs to the valley-resolved excitons formed by the direct attraction; exchange's main role is to mix K and K′ in the energy eigenstates, which is exactly why the single-branch Berry curvature comes out near zero.

### 46. The subspace is smooth where its states are not.  

Backup for results slide 4. Left map: for each small loop, the smallest overlap between the energy-sorted lowest state at neighbouring corners. It is 0.98–0.998 away from the centre, but 0.012 for the loop around Q = 0: there the sorted state jumps, so its Abelian Berry phase is undefined. Right map: the smallest singular value of the 2×2 overlap matrix of the doublet, which is at least 0.99956 everywhere: the two-dimensional subspace is transported smoothly.
Right panel: the lowest four exciton levels along Qx on the 864-point grid. Levels 1 and 2 are split by exchange by only 0.05–0.17 meV on the local map, while the third level is about 9 meV higher. The doublet therefore must be treated as a unit near Γ.
Away from the centre, where single-branch links are healthy, the Abelian Berry curvature of each branch is below 3.5 × 10⁻⁷ Å² — compatible with zero on this grid — in sharp contrast to the ±300–480 Å² eigenvalues of the doublet at the same points.

### 47. What would turn local geometry into a topological claim.  

These are the next steps, in rough priority order, and the questions I would like to discuss.
Global topology first: the present Berry curvature is local. To speak of a topological exciton phase we need the Berry curvature, or Wilson-loop spectra, over the whole exciton Brillouin zone, and we need to know where the doublet stays isolated from higher states; a valley-resolved Chern number only makes sense if the valley decomposition stays well defined.
Bias: repeat at several U values, and connect U to an applied field with a realistic screening model; that also lets us connect to the published dark–bright crossing.
Physics and numerics: the listed approximations, each of which could change magnitudes.
Observable: in a time-reversal-symmetric system the two valleys cancel in any Hall-like response, so an anomalous drift needs valley imbalance, for example from circularly polarized excitation; we should estimate its size. Edge states require a ribbon or domain-wall calculation.

### 48. Two different Berry curvatures, one composite.  

Concept slide from the proposal, updated. Panel a is the Berry curvature of one electron band over electron momentum k. Panel b is the exciton as a bound composite. Panel c is now computed: the eigenvalues of the 2×2 non-Abelian Berry curvature of the lowest exciton doublet over the pair momentum Q (results slide 3). The key point survives: exciton geometry is a separate quantity and had to be calculated, not read off from electron valley Chern numbers.

### 49. Exciton Berry curvature, defined.  

Superseded. This was the proposal before the calculation: an Abelian, single-band exciton Berry curvature with the electron at k + Q and the hole at k, to be evaluated with Fukui–Hatsugai–Suzuki plaquettes. The calculation showed that the lowest exciton states form a nearly degenerate doublet, so a single-band Abelian Berry curvature is not well defined near Q = 0. The actual calculation uses the symmetric pair coordinate and non-Abelian Wilson loops for the doublet (results slides 1 and 4, Appendix C). Kept for the record.

### 50. Three levels, three kinds of evidence.  

These three claims are often blurred, and each needs different evidence. Ordinary diffusion needs no geometry at all. Sideways drift needs exciton Berry curvature, and edge transport needs a true topological invariant plus modes that survive disorder. None of them has been shown for this project.

### 51. What exciton Berry curvature would do.  

An exciton is neutral, but if it has an out-of-plane dipole then a spatial gradient of the perpendicular field pushes it in-plane. If an isolated exciton branch has nonzero Berry curvature, that push could produce a sideways velocity, like a Hall effect without charge. This is our proposal, the two valleys would cancel unless populated unequally, and the animation is a schematic rather than a result.

### 52. Closest scientific precedents.  

These four papers are the closest work to ours, and none of them is the calculation we propose. One covers the same material but studies polaritons, and another finds exciton Berry curvature on a different graphene platform. The other two are theories of enhanced diffusion and of collective polariton response, which helps define what would be new here.

### 53. Three questions, kept separate.  

Conceptual guardrail: Berry curvature, enhanced diffusion, anomalous Hall-like motion and protected edge states are not interchangeable claims.

### 54. From electron bands to exciton motion.  

Central research-direction slide, proposed and unverified. Start from the electronic eigenstates, solve the electron-hole problem in the biased four-band basis at finite Q, evaluate the exciton Berry curvature, and ask whether a force produces an anomalous velocity. The pseudospin winding characterises the electrons; it does not by itself determine the exciton Chern number, and an electron valley Chern number does not set it.

### 55. From working calculations to a transport claim.  

Step one is a set of analytic working calculations in Appendix A, not independently validated. Step two formulates the exciton problem at finite Q. Step three computes Omega_X with the plaquette method, the diffusion tensor, the anomalous response and finite-edge spectra, benchmarked against limiting cases. Step four compares with bias-tunable optical or spatial signatures.

### 56. Excitons are already being routed and switched.  

Backup. Why should anyone care whether excitons have band geometry? Because excitons are already being used to carry and switch signals.
Left: the University of Michigan optoexcitonic switch. These are bare excitons: neutral electron–hole pairs that are guided and gated in a nanoengineered structure at room temperature. It is a working prototype. It is not topological and not bilayer graphene.
Right: the integrated polariton transistor from IBM Research Zurich and collaborators. This is a different particle: an exciton-polariton, an exciton strongly mixed with a cavity photon. The device switches in picoseconds with gain, on a silicon-photonics platform. Again a working prototype, but polaritonic, not topological.
Message: excitons carry energy and information without net charge. That makes them attractive for low-loss optoelectronics, but also hard to steer with a voltage. Band geometry is one candidate handle. None of these devices demonstrates topological exciton transport in biased bilayer graphene.

### 57. Topology and geometry are entering exciton physics.  

Backup. Three more examples, now closer to topology and geometry. The pills say what each one is: development project, experiment or theory; and which particle: polaritons or bare excitons.
PolArt is a European research project building neuromorphic hardware from polariton microcavities. It is in development, not a product.
The perovskite experiment of Jin et al. shows topological valley kink states of exciton-polaritons at room temperature, with a gap of about 9 meV. This is an experiment, but with polaritons, in a patterned photonic lattice, not with bare excitons in bilayer graphene.
Thompson et al. is a theory prediction for bare excitons: the quantum geometry of the exciton band can enhance diffusion. It is not an experiment and not protected edge transport.
Together: geometry and topology are becoming useful words for exciton and polariton transport. But none of these is a demonstration of topological exciton transport in biased AB bilayer graphene. That gap is what motivates our calculation: first find out whether the exciton states there have geometry at all.
