# entropy-dimension-lean

Lean formalization code for the paper:

**Microcanonical Entropy and Dimension: Conditional Equivalence, n–N Asymmetry, and No Universal Dimension-Only Entropy Bound**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Status disclosure

B (analytic, sorry with gap notes): microcanonical lemmas A-C, Propositions 1-2, contraction, crossover. C (axiom, cited): area law, second law.

- A class: self-contained Lean-core proofs (nat / definitional skeleton), machine-checked.
- B class: `sorry` placeholders with explicit gap notes; not machine-proved.
- C / D class: `axiom` declarations for cited physical inputs and labelled conjectures; not proofs.

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Fop.lean

