# Talk script — A Tale of Two Valleys: The Hidden Geometry of Excitons

CQTS Research Symposium, NYU Abu Dhabi · 20 minutes · slides 1–22

This is the spoken version: about 2,170 words, which fills 20 minutes at roughly 110 words a minute, a calm pace that leaves room to pause on the figures and animations. The clock after each heading is where you should be when that slide ends. Builds on the slides play by themselves, so there are no clicks to time. *Italics* are stage directions, not text to read. The same spoken text opens each slide's presenter notes (N key, presenter view, phone remote); the notes then add, under *For questions*, the technical detail and the precise numbers, which are also in `SPEAKER_NOTES.md`.

If you are running late, cut the lines marked **[cut if late]**; together they save about 0:20. If more time is needed, give slide 3 one sentence per experiment and skip the *Bottom* paragraph of slide 20 (about 0:30 together).

---

## 1 · Title — *0:25*

Good afternoon. In this talk, the two valleys are K and K-prime in bilayer graphene, and the hidden geometry is the Berry curvature of the excitons that form there. The question I have been working on with Dr. Marwa Mannai is in blue: can we have topological excitons in biased bilayer graphene?

## 2 · Why excitons? — *1:05*

An exciton is an electron and a hole bound together by their Coulomb attraction. It is bound, so it moves as one particle. It is neutral, so it carries energy without carrying charge, which also means a voltage cannot simply push it. The hypothesis behind this work is that the exciton's own band geometry could give another way to control its motion. I want to be clear from the start: this hypothesis is not yet tested.

## 3 · Excitons and polaritons already carry information — *2:00*

Excitons, and polaritons, which are excitons mixed with light, already carry information in the lab. Here are four room-temperature experiments.

*Left to right.* Excitons in a WSe₂ monolayer, guided along a channel and switched by a gate. A polariton transistor on a chip that switches and amplifies light in picoseconds. Polariton spin carried sixty microns and used in a logic gate. And valley routing, where K and K-prime states travel in opposite directions.

*Point to the tags.* Three of the four are polaritons, none is bilayer graphene, and none uses the Berry curvature of the excitons themselves. That is where my work fits.

## 4 · Spin information travels 92 µm at room temperature — *3:15*

This is the paper Dr. Mannai recommended, by Shang and colleagues in Nature Materials. The headline: spin-polarized polaritons travel ninety-two microns at room temperature, with an ordinary off-resonant laser.

*Point to the steps.* Three ingredients. First, bright excitons in a WS₂ monolayer mix with light in a waveguide and form long-lived, fast polaritons. Second, WS₂ also has dark excitons. Ordinary pumping fills them, and they act as a built-in source for both TE and TM guided modes. Third, TE and TM modes propagate differently, which turns linear polarization into circular: the optical spin Hall effect. *Point to the maps.* That gives these eight spin domains, and spin reaching across a hundred-micron cavity.

Long-range spin transport at room temperature is a step towards spin-polaritonic logic. *Orange box.* But the mechanism is the spin–orbit coupling of light in WS₂. It is not exciton Berry curvature, and it does not test my calculation. It is motivation.

## 5 · Bilayer graphene already works inside a cavity — *4:00*

Why bilayer graphene? Because a gate tunes its band gap, and it already works in a cavity.

*Left.* This year, a group at ETH Zürich put gated bilayer graphene in a terahertz cavity and reached ultrastrong coupling. The cavity even creates an exciton-like state, but that binding comes from photons, at five kelvin, so it is not our exciton. *Right.* Duarte and colleagues predict exciton-polaritons whose branches are tuned by the bias, at the same hundred milli-electron-volts I use.

What is missing is the geometry of the exciton states themselves.

## 6 · Four orbitals and one gate-controlled bias — *5:10*

To get there, we need the electrons first. *Point to the diagram.* AB bilayer graphene has four carbon sites per unit cell: A1 and B1 in the top layer, A2 and B2 in the bottom. Each site contributes one p-z orbital, so the tight-binding Hamiltonian is four by four.

Gamma-zero, three electron-volts, is the in-plane hopping. Gamma-one, 0.4 electron-volts, couples B1 and A2, which sit directly on top of each other. Gamma-three is a weaker skew hopping that warps the bands. The gate enters in one place only: a potential of plus U over two on the top layer and minus U over two on the bottom.

I use the lattice form over the whole Brillouin zone, because the exciton calculation involves both valleys. Near K it reduces to the familiar continuum model.

## 7 · A band gap you can dial — *6:05*

Without bias, the two low-energy bands touch at K and K-prime, with an approximately parabolic dispersion. Switching on U opens a gap of order U. *Point to the animation.* As U grows, the band edge moves off K onto a small ring: the Mexican-hat shape.

Published calculations give gaps up to about three hundred milli-electron-volts; for the exciton calculation I fix U at one hundred.

The key point for later: the exciton is built from these conduction and valence states. So the exciton calculation needs not only their energies, but also their Bloch eigenstates.

## 8 · Electronic Berry curvature flips with the bias — *7:35*

Now the electronic topology. This is established physics, which I re-derived as my starting point. Electronic Berry curvature describes how the phase of a Bloch state changes as k goes around a small loop; it acts like a magnetic field in momentum space.

*Point to the animation.* Here it is concentrated near the band edge, it has three lobes because of trigonal warping, it is opposite in K and K-prime, and it flips sign when the bias reverses.

Integrating it over one valley gives the valley Chern number: minus or plus one, depending on the sign of U. The two valleys cancel, so the total Chern number is zero, but the valley difference reverses with the gate. That is the origin of valley Hall physics in this material. **[cut if late]** It also explains topological kink states at domain walls.

*Orange line.* All of this is about single electrons, in k. The exciton Berry curvature, as a function of the exciton momentum Q, has to be calculated separately.

## 9 · The story, in one picture — *8:20*

This animation is a cartoon, not a calculation. Light excites an electron into the conduction band and leaves a hole behind. Their Coulomb attraction binds them into an exciton, which moves as one neutral object.

*As the exciton bends.* The sideways bend at the end is the question of this talk: does the exciton band have a Berry curvature that could deflect it?

## 10 · A composite boson with its own momentum Q — *8:50*

Two kinds of particle to keep apart. A bare exciton is the bound electron–hole pair; an exciton-polariton also mixes in a cavity photon, so its mass and lifetime are different. Today is about bare excitons.

The key variable is Q, the momentum of the whole pair. Exciton Berry curvature is defined in Q, not in the electron momentum k.

## 11 · Solving for excitons at finite momentum Q — *10:10*

To include electron–hole interactions, I solve the Bethe–Salpeter equation using the electronic states from the tight-binding Hamiltonian.

*Top line.* An exciton at momentum Q is a superposition of electron–hole pairs, with the electron at k plus Q over two and the hole at k minus Q over two. With two conduction and two valence bands there are four transitions at each k, and both valleys are in the same matrix.

*Second line.* The equation has three parts. First, the independent electron–hole excitation energies on the diagonal. Second, the screened Coulomb attraction, which binds the pair. Third, electron–hole exchange, which is repulsive and can move the pair between valleys, so it couples K and K-prime excitons.

*Right.* Why finite Q? Exciton Berry curvature describes how the exciton states change with Q, so I need solutions on a grid of Q around zero, not only at Q equals zero. *Box.* And the weights A alone are not enough: I also need the Bloch states they multiply.

## 12 · Bright, dark, and a field-driven crossing — *11:20*

One more piece of published physics. Bright excitons couple to light; dark excitons do not. In bilayer graphene, the lowest exciton is mostly dark because of an angular-momentum selection rule. Sauer and Pedersen showed that near 240 millivolts per ångström a bright state moves below it. This crossing changes which state couples to light; on its own, it is not a topological transition.

*Box.* My model is consistent with the dark character: at my bias, the lowest pair has only about fourteen percent of the dipole strength of the brightest low-lying state. I did not sweep the field, so I make no claim about a crossing.

And a link back to WS₂: there, too, dark excitons turned out to matter, for a different microscopic reason.

## 13 · The question — *11:35*

So the electronic valley Chern numbers are established. The question is whether the excitons have Berry curvature of their own. The next six slides are my calculation.

## 14 · From the Hamiltonian to exciton Berry curvature — *12:35*

I implemented the numerical calculations in Python. *Point along the row.* First, I construct the four-orbital tight-binding Hamiltonian and diagonalize it to get the electronic energies and Bloch eigenstates. I then construct the finite-Q Bethe–Salpeter Hamiltonian, with screened direct attraction and exchange, and solve it for the exciton energies and wavefunctions. The largest calculation couples nearly eight thousand electron–hole configurations.

From the solutions I identify the lowest, nearly degenerate exciton doublet, and calculate its non-Abelian Berry curvature using gauge-covariant Wilson loops. *Right.* The parameters are standard model values, not a specific device.

## 15 · The lowest excitons form a bound, nearly degenerate pair — *13:35*

The first result is the exciton energies. *Left.* The lowest excitation is at about seventy milli-electron-volts, and the binding energy is about twenty-three: the energy needed to separate the electron and hole. The lowest level is really two nearly degenerate states, one K-like and one K-prime-like, split by only about a nano-electron-volt.

The next exciton states are nine milli-electron-volts higher, so this pair is well separated from the rest. That separation is what lets me treat the pair as one well-defined subspace. *Right.* When the exciton moves, its energy rises like a particle with mass, and the two states split slightly.

## 16 · Opposite Exciton Berry Curvature in the Two Valleys — *15:05*

This is the central result. *Point to the two maps.* Each tile is one Q point I calculated, and its colour is set by the calculated value. Blue means negative Berry curvature, red means positive, and stronger colour means a larger magnitude. The exciton Berry curvature is largest at Q equals zero, about seven hundred and thirty square ångström, and it has opposite signs in the two valleys.

The two lowest excitons are nearly degenerate, so their Berry curvature is calculated together. The result is a two-by-two Berry-curvature matrix, and its two eigenvalues, lambda-minus and lambda-plus, are the two maps. Each eigenvalue belongs to a state that is more than ninety-nine point nine percent in one valley: the left map is the K-like state, the right map the K-prime-like state. So the K-like and K-prime-like excitons have opposite Berry curvature, as time-reversal symmetry requires.

Two cautions. These are eigenvalues for a two-state subspace, not Berry curvatures of two separate bands. And the calculation covers a small region near Q equals zero, not the full exciton Brillouin zone.

## 17 · Berry curvature of the combined two-state subspace — *16:05*

Why calculate the Berry curvature of the pair? Because the two states are nearly degenerate, a single energy eigenstate is not a smooth function of Q. *Point to the discs.* A tiny step in Q can rotate the lowest state almost entirely into the other one, so its own Berry phase is ill-defined. The two-state subspace, the green disc, changes smoothly.

*Top.* So I compute overlaps between exciton states at neighbouring Q, including the electron and hole Bloch states, so arbitrary phases cancel. Multiplying them around a small square gives a Wilson loop, and its eigenphases give the Berry-curvature eigenvalues. *Box.* The subspace gives about plus and minus seven hundred and thirty square ångström; the single energy branches give Berry curvature compatible with zero.

## 18 · Stable under grid refinement and gauge changes — *16:35*

Can we trust the number? Refining the grid moves it from about 770 to 740 to 736 square ångström, so the scale is stable, although not converged to the last digit. Random gauge changes leave it unchanged.

**[cut if late]** What remains are the physical approximations, such as static screening.

## 19 · What we calculated, and what remains open — *17:20*

Back to the question. What I calculated: opposite Berry-curvature eigenvalues of about seven hundred and thirty square ångström, strong valley polarization, and a nearly degenerate lowest doublet that is well separated from other states.

What remains open: I calculated the Berry curvature only near Q equals zero, so I have not calculated a Chern number or any global invariant. There is no transport calculation or measurement yet, and no device model. So: substantial, valley-contrasting exciton Berry curvature; topology in the strong sense remains open.

## 20 · Can exciton geometry steer information? — *18:35*

Could this ever be useful? These are proposed research directions, not results.

*Left.* Direction A, valley-dependent exciton transport. Under a suitable force, Berry curvature adds a velocity perpendicular to the force. Since the K-like and K-prime-like excitons have opposite Berry curvature, they would drift to opposite sides. Because the lowest excitons form a nearly degenerate doublet, a complete treatment needs non-Abelian wavepacket dynamics, plus a realistic force on a neutral exciton and the rate of intervalley mixing.

*Right.* Direction B, electrically tunable exciton-polaritons. If these excitons couple to cavity photons, the gate could tune the polariton energies. The next calculations would be the optical dipole matrix elements, the light–matter coupling, and the losses.

*Bottom.* Spin and valley transport already work in other materials, and bilayer graphene already works in cavities. Intrinsic exciton Berry curvature in bilayer graphene is the missing piece.

## 21 · Ateno — *18:55*

Twenty seconds on Ateno, which I co-founded. We are building a chip for on-device 3D mapping, so robots can map places where GPS fails, such as tunnels and warehouses. Our FPGA prototype became 3.9 times faster in ten days; silicon is next.

## 22 · Conclusion — *20:00*

To conclude, back to the question on the cover. Established physics: the electrons of biased bilayer graphene have valley Chern numbers that reverse with the bias, and bright and dark excitons, polariton spin transport and bilayer graphene in cavities are all published. My calculated result: the lowest, nearly degenerate exciton doublet has opposite Berry curvature in the two valleys, about seven hundred and thirty square ångström near Q equals zero. Remaining questions: a global invariant, a measurable transport response, and device-level modelling.

So, can we have topological excitons in biased bilayer graphene? We have found the hidden geometry. Whether it becomes topology is the next chapter of the tale.

Thank you to Dr. Mannai and to CQTS. I am happy to take questions.

---

## Likely questions, short answers

- **"Is it topological, then?"** Not shown. I calculated the Berry curvature only near Q = 0, so no Chern number or other global invariant has been calculated. A valley-resolved invariant would need the whole exciton Brillouin zone; that is the next calculation.
- **"Isn't that just the electronic Berry curvature?"** No. It is calculated for the bound pair as a function of its own momentum Q, from gauge-covariant overlaps of the full exciton states. The electronic result does not determine it.
- **"Why not one band at a time?"** The two lowest states are degenerate to 10⁻⁹ eV. The individual branches jump around in Q and have Berry curvature compatible with zero. Only the two-state subspace is smooth (slide 17).
- **"How sure is ±730 Å²?"** The scale is stable within the model: 771 → 741 → 736 Å² as the grid is refined, and 733.85 Å² at the smallest loop. It is gauge-invariant to 10⁻⁹ Å², not converged to the last digit, and it rests on static screening, no GW and Tamm–Dancoff (backup C).
- **"What did you implement yourself?"** All the numerical steps on slide 14, in Python with NumPy and SciPy: the tight-binding model, the screening, the finite-Q BSE with an iterative block Davidson solver checked against dense diagonalization, and the Wilson loops.
- **"Does the WS₂ result use your mechanism?"** No. It comes from TE–TM splitting of light modes. It motivates the application side only.
- **"Could you measure it?"** Possibly, as a valley-selective sideways drift under valley-polarized excitation, but intervalley mixing by exchange would compete. That is direction A, and it is not yet calculated.
