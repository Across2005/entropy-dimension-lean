# entropy-dimension-lean

Lean formalization code for the paper:

**Microcanonical Entropy and Dimension: Conditional Equivalence, n–N Asymmetry, and No Universal Dimension-Only Entropy Bound**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Status disclosure

B (analytic, sorry with gap notes): microcanonical lemmas A-C, Propositions 1-2, contraction, crossover, the v17 finite-N slice remainder (B - A = -[lnGamma(N+1) - (N ln N - N)]/N, negative O(ln N/N); the earlier +0.9956 double-count is withdrawn), and the fixed-density Proposition 1 constant (S_B - S_H = -k_B ln(2 eps_f), relative difference O(1/f)). C (axiom, cited): area law, second law.

- A class: self-contained Lean-core proofs (nat / definitional skeleton), machine-checked.
- B class: `sorry` placeholders with explicit gap notes; not machine-proved.
- C / D class: `axiom` declarations for cited physical inputs and labelled conjectures; not proofs.

## Relation to OpenAI's openai/math releases (checked 2027-01-01)

OpenAI maintains a public collection of mathematical manuscripts and Lean formalizations produced by an unnamed internal model (the `openai/math` repository; families are listed in its `CONTENTS.md`, releases in `history.md`). OpenAI states that these are raw research data rather than polished papers and notes that some unformalized results may contain issues; press coverage of the 26 October 2026 company statement reports that OpenAI is not submitting these results to a journal. In the release log, three manuscripts were withdrawn on 2026-10-07 after a sign error and 14 other manuscripts were revised. Everything quoted below is therefore cited as an unrefereed preprint with its formalization status stated explicitly.

No declaration in this repository is a consequence of those results, and none of them is imported here as a proof.

### Items checked against this repository

- Family 265, "Area laws and tensor networks for two-dimensional gapped systems" (2026-09-24): proves an entropy area law for unique ground states of finite-range Hamiltonians on square-lattice domains, and a PEPS approximation with polynomial bond dimension. As of 2027-01-01 no Lean formalization for this family is listed in OpenAI's `lean/docs` catalogue (no `265.md`), so the area law remains class C (`axiom area_law`) here and is not upgraded to a machine-checked input.
- Family 390, "Failure of weak and strong cosmic censorship in vacuum" (2026-12-30, Lean-formalized): constructs four-dimensional asymptotically flat vacuum data on which both forms of cosmic censorship fail. The declarations here rest on the Ryu-Takayanagi area law, the second law and microcanonical phase-space estimates; none of them assumes that singularities are hidden behind horizons or assumes global hyperbolicity, so the failure of cosmic censorship does not bear on any declaration in this file.
- The manuscript's open question about how the microcanonical entropy approaches the bound once self-gravity is included is unchanged; family 390 supplies extreme vacuum-collapse scenarios for that question, cited as a preprint only.

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Fop.lean

