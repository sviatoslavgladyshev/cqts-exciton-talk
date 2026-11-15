# Changelog — fourth revision: clarity for a mixed audience (November 2026)

Goal: about 15–20 % easier to follow on first hearing, with the same physics, equations and numbers. Deck: still 57 slides; main talk 1–22 (20:00), references 23, backup 24–57. No numerical result was changed or added.

## Throughout
- **"Berry curvature" in full everywhere**: electronic, exciton and non-Abelian Berry curvature; Berry-curvature matrix and eigenvalues. Applied to slide text, captions, alt text, all presenter notes (main and backup), `SCRIPT.md`, `SPEAKER_NOTES.md`, `RESULTS_SUMMARY.md` and `APPLICATIONS.md`.
- **Script and notes are now one text.** Each main-slide `<aside>` starts with its timing cue and the spoken text of `SCRIPT.md` word for word, then *For questions:* with the technical detail and the precise numbers moved off the slides. Slide 2 keeps its original note.
- **No trace → Chern inference.** Slides, notes and docs now say that a locally vanishing trace of the Berry-curvature matrix does not determine a global Chern number, which has not been calculated.

## Slides
| # | Slide (`id`) | Change |
|---|---|---|
| 3 | `devices` | One-line **Takeaway** per experiment replaces the descriptive sentence; "Not:" distinctions kept |
| 4 | `shang` | Rebuilt right column: 92 µm headline, three short steps (bright excitons, dark excitons, optical spin Hall effect), **Why it matters**; orange box now says it does not test our mechanism |
| 5 | `why-blg` | Shorter captions; same figures and caveats |
| 6 | `bbg-hamiltonian` | Legend for the four orbitals, γ₀, γ₁, γ₃ and ±U/2; Hamiltonian and g(k) kept |
| 7 | `platform` | Parabolic dispersion, gap opening, **Mexican hat**, and why the Bloch eigenstates matter for excitons |
| 8 | `berry` | Title "Electronic Berry curvature flips with the bias."; one-line definition; box separating electronic (k) from exciton (Q) Berry curvature |
| 11 | `bse-main` | Title "Solving for excitons at finite momentum Q."; the three BSE terms numbered; **Why finite Q?** |
| 12 | `dark-bright` | States that a bright–dark crossing is not by itself a topological transition |
| 14 | `res-model` | **"Numerical calculations implemented in Python"** label with a small Python mark; six numbered workflow steps (Hamiltonian → diagonalize → BSE Hamiltonian → solve → lowest doublet → exciton Berry curvature) with the same build and flow animations; "≈ 8,000 coupled electron–hole configurations"; parameters condensed to two muted lines |
| 15 | `res-energies` | Title "The lowest excitons form a bound, nearly degenerate pair."; ≈ 70 meV, ≈ 23 meV binding, 9.3 meV to higher excitons |
| 16 | `res-curvature` | **Numbers removed from all 50 tiles**; colours unchanged and data-driven (diverging scale ±800 Å² applied to `lattice_local_map.npz`, as in `tools/make_result_figures.py`); same pop-in animation, axes, colour bar and Q = 0 outline. Title "Opposite Exciton Berry Curvature in the Two Valleys"; single summary "≈ ±730 Å²" (∓733.8 moved to notes); map labels "Non-Abelian Berry-curvature eigenvalue λ₋ — K-like state" / "λ₊ — K′-like state"; legend, joint-calculation and near-Q = 0 statements |
| 17 | `res-nonabelian` | Title is the takeaway: "Because the two lowest excitons are nearly degenerate, we calculate the Berry curvature of their combined subspace."; equations and Wilson-loop construction kept; overlap diagnostics (0.012, 0.9996, 4 × 10⁻⁷ Å²) moved to notes |
| 18 | `res-validation` | Convergence plots kept; checks stated qualitatively (gauge invariance, U(2) invariance, screening/exchange, isolation, solver); small residuals moved to notes; remaining approximations named |
| 19 | `res-meaning` | **What we calculated** / **What remains open** (global topology, transport response, device modelling); no Chern inference |
| 20 | `steer` | A: transverse velocity from Berry curvature under a force, non-Abelian dynamics for the doublet. B: cavity coupling, optical dipole matrix elements, light–matter coupling, losses, and the weak lowest doublet. Still labelled as proposals |
| 22 | `takeaway` | Established physics / Our calculated results / Remaining questions |
| 13, 51, backup | | Wording only (Berry curvature, "Electronic valley Chern numbers") |

Unchanged: slide 2, the exciton animation (slide 9), Ateno (21, note shortened to 20 s), references, all equations and figures, presenter mode, navigation, phone remote.

## Timing
Cover 0:25 and conclusion 1:05 (were 0:20 and 0:55); devices 0:55 and bands 0:55 (were 1:00 and 1:05). Total still 20:00. Script: about 2,170 spoken words, roughly 110 words a minute.

## Tools
- `tools/make_speaker_notes.py` regenerates `docs/SPEAKER_NOTES.md` from the `<aside>` notes.

## Checks
- All 57 slides rendered at 1920 × 1080 in headless Chromium after their build animations: no overflow (the Ateno zoom remains the known false positive) and no console errors. Slides 3–8, 11–20, 22, 33, 44 and 51 were also inspected visually.
- Presenter notes: the **N** panel shows the new note on all 22 main slides; navigation, jump by number, the grid (57 thumbnails, none broken), all 22 `data-go` links and the remote page load correctly.
- No numbers in the slide 16 tiles; the tile colours were checked against `DIVERGE((λ/800+1)/2)` applied to `lattice_local_map.npz`.
- No bare "curvature" is left in slide text, notes or docs (only the file name `res-curvature-map.png`).
- Thumbnails regenerated for the 20 slides whose content changed.

---

# Changelog — third revision: applications (November 2026)

Prompted by Dr. Marwa Mannai's suggestion to address the physical applications of the work, starting from Shang et al., *Nat. Mater.* (2026).
Deck: 57 slides. Main talk 1–22 (20:00), references 23, backup 24–57. The calculation, its numbers and figures are unchanged.

## Main talk

| # | Slide (`id`) | Status | Time |
|---|---|---|---|
| 1 | A Tale of Two Valleys (`cover`) | Retained; notes preview the new arc | 0:20 |
| 2 | Why excitons? (`why-excitons`) | **Retained unchanged** | 0:40 |
| 3 | Excitons and polaritons already carry information (`devices`) | **New**, replaces the two earlier device slides: four room-temperature experiments (Jiang, Tassan, Shi, Jin) with animated icons and experiment/material/particle tags | 1:00 |
| 4 | Spin information travels 92 µm at room temperature (`shang`) | **New**: Shang et al. 2026, measured polarization maps from the research briefing, the bright/dark/TE–TM mechanism in three steps, and an explicit “different physics from ours” box | 1:15 |
| 5 | Bilayer graphene already works inside a cavity (`why-blg`) | **New**: Helmrich et al. 2026 (experiment, real spectra) next to Duarte et al. 2025 (theory, real dispersion at 100 meV bias) | 0:45 |
| 6–8 | Hamiltonian, bands and gap, electron Berry curvature | Retained, retimed 1:10 / 1:05 / 1:30 | 3:45 |
| 9 | Exciton animation (`recreation`) | **Retained unchanged** | 0:45 |
| 10–11 | Composite boson, finite-Q BSE | Retained, retimed 0:30 / 1:20 | 1:50 |
| 12 | Bright, dark, and a field-driven crossing (`dark-bright`) | Modified: one line linking dark excitons to the WS₂ device, with the caveat that the mechanism differs | 1:10 |
| 13–19 | Results: question, model, energies, curvature, non-Abelian, validation, meaning | Retained; model, non-Abelian and validation retimed 1:00 / 1:00 / 0:30 | 6:00 |
| 20 | Can exciton geometry steer information? (`steer`) | **New**, proposal pill: A valley-dependent transport (animated drift cartoon), B tunable BLG exciton-polaritons (animated anticrossing), what each would need, links back to slides 3–5 | 1:15 |
| 21 | Ateno AX (`ateno`) | Retained, shortened | 0:20 |
| 22 | Conclusion (`takeaway`) | Modified: four categories now include polariton/cavity work and the open application question | 0:55 |
| 23 | Sources (`references`) | Modified: three columns (foundations, experiments, theory); added Shang, the briefing, Helmrich, Shi | — |

## Moved
- `devices-1` and `devices-2` (the earlier two device slides, including PolArt and Thompson et al.) moved to backup D, after `roadmap`, without timing cues. Their content is merged into slide 3 and the Thompson reference into slide 20.

## External figures and licences
- `assets/ext-shang-8fold.jpg`, `assets/ext-shang-100um.jpg`: polarization maps cropped from Fig. 1 of the Nature Materials research briefing, © 2026 Shang, Q. et al. **Not openly licensed**; credited on the slide. Ask the authors or Springer Nature before reusing outside the talk.
- `assets/ext-helmrich-spectra.png`: Fig. 3a-equivalent panel from arXiv:2408.00189 (published in *Nature* 654, 361 (2026) under CC BY 4.0).
- `assets/ext-duarte-fig4.png`: Fig. 4 of arXiv:2502.06640 (CC BY 4.0), published as *Phys. Rev. B* 111, 075411 (2025).
- Jin et al. (CC BY-NC-ND), Tassan et al. and Thompson et al. (CC BY) are cited but no figures are reused; Shi et al. and Jiang et al. are not open access and are cited only.

## Verified sources
All DOIs resolved and checked against Europe PMC metadata and abstracts (authors, journal, volume, pages, date, licence). Claims on the slides are taken from the abstracts, the briefing (provided as PDF), or the open full text (Helmrich, Duarte).

## Checks
- All 57 slides rendered at 1920 × 1080: no overflow (Ateno zoom is the known false positive), no console errors; thumbnails regenerated.
- Interaction tests pass: navigation, jump by number, build-ins, notes, grid chapters, all `data-go` targets, exciton animation, images, presenter view, remote page, results animations, Ateno video.

---

# Changelog — second revision (November 2026)

## Slides
- **13 · What was computed:** the pipeline boxes pop in one by one and each arrow draws itself after its box; a dot then keeps travelling along every arrow while the slide is showing.
- **14 · Exciton energies:** redesigned as one large energy ladder drawn to scale (continuum, next states, the lowest pair), with the binding energy (22.8 meV) and the gap (9.3 meV) on animated brackets, and a card with the exciton bands E(Qₓ) drawn in from the 864-point data. Replaces the static level PNG and the list of numbers.
- **15 · Exciton Berry curvature:** the two maps are now 5 × 5 tiles built in the slide from `lattice_local_map.npz`, popping in from the centre outwards; plain-language text (opposite signs in the two valleys, near Q = 0 only, computed as a pair). Map titles still read “Non-Abelian curvature eigenvalue λ₋ / λ₊”. Notes start with a plain spoken version; the technical text follows for questions.
- **19 · Ateno AX:** moved from the end of the backup into the main talk, just before the conclusion (0:30). New dark design with the chip render, a Gaussian-splat video and map pictures from the Ateno website (`assets/ateno/`). The appendix loses section E.
- Timing: results validation and conclusion 0:45 each, so the main talk still adds up to 20:00. Slides from 19 on are renumbered; main talk 1–20, sources 21, backup 22–53.
- Build-in engine: new `wipe` (draws in from the left) and `drop` effects, fractional order numbers; videos restart when their slide is entered.

## Presenting
- **Projector reconnect:** in Presenter mode, when a display is unplugged and plugged back in, the slides window is moved back onto it automatically; if the browser refuses, the next key or clicker press does it. New *Send slides to display* button in the presenter header and key **S**.
- **Phone remote reliability:** commands now go over two public MQTT brokers at once, with ntfy.sh only as a fallback (its 250-messages-a-day limit per network was the main cause of the remote dropping out). Every command is acknowledged by the computer with the current slide; unanswered commands are resent once through ntfy. Dead links after the phone sleeps or changes network are detected and reopened.
- **Drawing:** *Draw · Point* on the phone opens a full-screen pad, turned sideways on an upright phone (about 3× the area of the preview), with laser, pen in four colours, Undo and Clear. Ink appears on the projector and the presenter view and stays on its slide; **E** clears it from the keyboard.

## Checks
- Every slide rendered at 1920 × 1080 with no overflow and no console errors; interaction tests pass (navigation, grid, notes, presenter, links, animation, remote).
- Remote tested end to end on the real relays: with MQTT, and with MQTT blocked on the phone (ntfy fallback); both move the deck in under 1.2 s and keep two phones in step. Pen strokes, Undo and Clear arrived in 4 of 4 runs.

---

# Changelog — results revision (November 2026)

The talk no longer proposes an exciton Berry-curvature calculation; it presents the completed lattice finite-Q BSE calculation from `BLG_multiband_Berry/`.
Deck: 53 slides. Main talk 1–19 (20 minutes), references 20, backup 21–53.

## Main talk, new order

| # | Slide | Status | Time |
|---|---|---|---|
| 1 | Title (`cover`) | Rewritten subtitle: the research question | 0:20 |
| 2 | Why excitons? (`why-excitons`) | **Preserved byte for byte** | 0:40 |
| 3 | Excitons are already being routed and switched (`devices-1`) | Moved from 17; new title; prototype and particle-type pills | 1:30 |
| 4 | Topology and geometry are entering exciton physics (`devices-2`) | Rewritten: PolArt, valley polaritons, Thompson et al. as three cards | 1:30 |
| 5 | Four orbitals and one gate-controlled bias (`bbg-hamiltonian`) | **New**: lattice H(k,U) used in the calculation, AB-stacking diagram | 1:15 |
| 6 | A band gap you can dial (`platform`) | Rewritten text: parabolic bands, gap, U = 100 meV; animation kept | 1:15 |
| 7 | Electron Berry curvature and valley Chern numbers flip with the bias (`berry`) | Animation kept; valley-Chern panel and sign table added | 1:30 |
| 8 | The story, in one picture (`recreation`) | **Preserved** (animation and slide unchanged); moved from 3 | 0:45 |
| 9 | A composite boson with its own momentum Q (`composite`) | Q row added (symmetric pair coordinate) | 0:45 |
| 10 | From electron–hole pairs to exciton bands (`bse-main`) | Rewritten with the calculation's equations (k ± Q/2, four transitions, 2K^x) | 1:30 |
| 11 | Bright, dark, and a field-driven crossing (`dark-bright`) | Published figure kept; separate "This work" box added | 1:00 |
| 12 | Can we have topological excitons…? (`question`) | Rewritten divider | 0:15 |
| 13 | Results 1 · What was computed (`res-model`) | **New**: pipeline diagram and parameters | 1:15 |
| 14 | Results 2 · Exciton energies (`res-energies`) | **New**: level diagram from data | 1:00 |
| 15 | Results 3 · Exciton Berry curvature (`res-curvature`) | **New**: λ₋/λ₊ local map from `lattice_local_map.npz` | 1:30 |
| 16 | Results 4 · Why a non-Abelian calculation (`res-nonabelian`) | **New**: M_ST, Wilson loop, single branch vs doublet | 1:15 |
| 17 | Results 5 · Numerical checks (`res-validation`) | **New**: convergence plots and gauge checks | 1:00 |
| 18 | Results 6 · What this does and does not show (`res-meaning`) | **New**: claims and non-claims, conclusion sentence, limitations | 0:45 |
| 19 | Conclusion (`takeaway`) | Rewritten: four-way status, thank you | 1:00 |
| 20 | Sources (`references`) | Added Yu et al. (Wilson loops) and Exciton Berryology | — |

## Backup (21–53)

- **21 Appendix index**: rewritten with sections A–E.
- **A · Electronic derivations (22–31)**: `electron-start` moved here from the main talk; the 9 derivation slides unchanged.
- **B · Exciton mathematics (32–38)**: unchanged, apart from a convention note in the BSE notes (Sauer–Pedersen use k + Q, k; the calculation uses k ± Q/2). `inheritance` (minivalley exciton band) moved here from the main talk.
- **C · Results: methods and checks (39–44)**, all new: interaction model (Π, W, K^d); full convergence tables; validation checks; bias reversal and exchange-off comparison (the optional results slide); single states vs doublet with overlap maps and dispersion; next steps and questions.
- **D · Earlier proposal and context (45–52)**: `three-geometries` (panel c now shows the computed map), `exciton-berry` (labelled *Earlier proposal · superseded*: Abelian, single-band, k + Q convention), `hierarchy`, `drift` (still a proposal), `precedents`, `three-questions`, `bridge`, `roadmap` (labelled as pre-calculation).
- **E · Ateno (53)**: unchanged.

## Removed

- `status` (“What is known, derived and proposed”): it said no exciton curvature had been computed. Its four-way status now lives on slides 18–19.
- `open-questions` (pre-calculation questions for Dr. Mannai): replaced by the new backup slide `bk-next`.
- Thumbnails `status.jpg`, `open-questions.jpg` and the already orphaned `literature.jpg`.

## Added files

- `assets/res-curvature-map.png`, `res-levels.png`, `res-convergence.png`, `res-links.png`, `res-dispersion.png`, `res-numbers.json`: built only from the calculation outputs by `tools/make_result_figures.py`. That script also rebuilds every Wilson loop of the map from the stored raw overlap matrices and stops if they disagree.
- `assets/eq-r-*.png`: 16 new equations, built by `tools/make_equations.py`; their sources are in `latex/results-equations.tex`.
- `docs/SPEAKER_NOTES.md`, `docs/RESULTS_SUMMARY.md`, this file.

## Viewer

- Speaker notes keep paragraph breaks (`white-space: pre-line`) in the notes panel, the presenter view and `remote.html`. No other viewer code changed.
- All 53 thumbnails were regenerated.

## Checks run

- Every slide rendered headless at 1920 × 1080: no element overflows the slide, and there are no console or network errors.
- Keyboard navigation, number jump, the grid (12 chapters), notes, presenter mode, internal links (all `data-go` targets exist), the build-in animations, the exciton animation iframe, all images and the remote page were tested.
