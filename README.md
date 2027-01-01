# entropy-dimension-lean

Lean formalization code for the paper:

**Microcanonical Entropy and Dimension: Conditional Equivalence, n–N Asymmetry, and No Universal Dimension-Only Entropy Bound**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Repository layout

- `Fop.lean` — the Lean skeleton, with every declaration classified (see below).
- `verify/verify_fop_numeric.py` — the SymPy script that performs the paper's numerical and symbolic checks (Proposition 1 and the finite-N slice).
- `verify/verify_fop_numeric.out` — the captured output of that script, as deposited.
- `lean-toolchain` — the pinned toolchain (Lean 4.36.0).

Run the verification from the repository root:

    python verify/verify_fop_numeric.py

## Status disclosure

Every declaration in `Fop.lean` falls into exactly one of three classes.

**Machine-checked (Lean, exit code 0).** The algebraic counting on which the paper's propositions rest: the degree-of-freedom count `dof n N = n * N`, its symmetry in the spatial dimension and the particle number (`dof_symmetric`), and its positivity for a nonempty system (`dof_positive`).

**Placeholders (not proved).** The continuum statements of the paper — the phase-space volume of the momentum ball, the digamma peak and the two-sided monotonicity, Proposition 1 (conditional equivalence with the constant `-k_B ln(2 eps_f)`), Proposition 2 (per-particle entropy with the classical-regime condition), the finite-N slice remainder, and the fixed-density form of Proposition 1 — are declared as `placeholder_*` with `True` statements and a gap note stating exactly what would be required. **No continuum claim of the paper is represented here as a machine proof.** Mathlib is not available for this project (statements over the reals, logarithms and the Gamma function are therefore out of scope of this file).

**Cited physical inputs (axioms, not proofs).** `area_law` (Ryu–Takayanagi, PRL 96, 181602) and `second_law` (the second law).

The paper's numerical results are checked by the SymPy script in `verify/`, whose output is deposited with it. The script covers Proposition 1 (the constant offset and its relative size) and the finite-N slice, including the classical-regime condition `V/(N lambda^n) >> 1`; the slice reported in the paper lies inside that regime for every dimension shown, and the script also records the earlier slice, which lies outside it.

## Relation to OpenAI's openai/math releases (checked 2027-01-01)

OpenAI maintains a public collection of mathematical manuscripts and Lean formalizations produced by an unnamed internal model (the `openai/math` repository; families are listed in its `CONTENTS.md`, releases in `history.md`). OpenAI states that these are raw research data rather than polished papers and notes that some unformalized results may contain issues; press coverage of the 26 October 2026 company statement reports that OpenAI is not submitting these results to a journal. In the release log, three manuscripts were withdrawn on 2026-10-07 after a sign error and 14 other manuscripts were revised. Everything quoted below is therefore cited as an unrefereed preprint with its formalization status stated explicitly.

No declaration in this repository is a consequence of those results, and none of them is imported here as a proof.

### Items checked against this repository

- Family 265, "Area laws and tensor networks for two-dimensional gapped systems" (2026-09-24): proves an entropy area law for unique ground states of finite-range Hamiltonians on square-lattice domains, and a PEPS approximation with polynomial bond dimension. As of 2027-01-01 no Lean formalization for this family is listed in OpenAI's `lean/docs` catalogue (no `265.md`), so the area law remains class C (`axiom area_law`) here and is not upgraded to a machine-checked input.
- Family 390, "Failure of weak and strong cosmic censorship in vacuum" (2026-12-30, Lean-formalized): constructs four-dimensional asymptotically flat vacuum data on which both forms of cosmic censorship fail. The declarations here rest on the Ryu-Takayanagi area law, the second law and microcanonical phase-space estimates; none of them assumes that singularities are hidden behind horizons or assumes global hyperbolicity, so the failure of cosmic censorship does not bear on any declaration in this file.
- The manuscript's open question about how the microcanonical entropy approaches the bound once self-gravity is included is unchanged; family 390 supplies extreme vacuum-collapse scenarios for that question, cited as a preprint only.

## Citation and identifier

The paper of this repository is deposited on aiXiv. The links below are the ones aiXiv itself provides for that record.

- Paper page (aiXiv): https://aixiv.online/abs/2701.00006
- PDF of the deposited version: https://aixiv.online/pdf/2701.00006v2
- LaTeX source of the deposited version: https://aixiv.online/src/2701.00006v2
- BibTeX: https://aixiv.online/bibtex/2701.00006
- Deposited version: v2; content hash of the deposited LaTeX source: `sha256:393c8e4283968266f3565d2bc03319ed443b1f4bfa1d03d342ab5aaf29716967`
- Primary category: gr-qc

aiXiv does not expose a DOI field for this record at the time of writing, so the identifier of the deposit is its aiXiv number; the links above are the canonical ones, and the version hash is the immutable evidence of the deposited bytes.

```bibtex
@misc{zheng2027aixiv270100006,
  title         = {Microcanonical Entropy and Dimension: Conditional Equivalence, n--N Asymmetry, and No Universal Dimension-Only Entropy Bound},
  author        = {Yue Zheng},
  year          = {2027},
  eprint        = {2701.00006},
  archivePrefix = {aiXiv},
  primaryClass  = {gr-qc},
  url           = {https://aixiv.online/abs/2701.00006},
  note          = {aiXiv:2701.00006v2, sha256:393c8e4283968266…. Code: https://github.com/Across2005/entropy-dimension-lean}
}
```

The repository code and the deposited paper are kept in step: the scripts in `verify/` are the ones quoted in the paper, and the Lean file carries the same three-way classification (machine-checked, explicitly labelled placeholder, cited input).

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Fop.lean
