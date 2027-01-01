-- Fop.lean — Lean skeleton for the paper:
-- "Microcanonical Entropy and Dimension: Conditional Equivalence, n-N Asymmetry, and No Universal Dimension-Only Entropy Bound"
--
-- Classification of every declaration in this file:
--   * machine-checked: the algebraic counting on which the paper's propositions rest
--     (the degree-of-freedom count f = nN and its symmetry in n and N);
--   * placeholder: the continuum statements of the paper, which are NOT formalized here.
--     Each placeholder carries the exact gap note describing what would be required;
--   * axiom: a cited physical input (Ryu-Takayanagi area law, second law), not a proof.
--
-- Toolchain: Lean 4.36.0, no Mathlib (see lean-toolchain). Because Mathlib is not
-- available, statements over the reals (entropy, logarithms, the Gamma function) are
-- outside the scope of this file; no continuum claim of the paper is represented here
-- as a machine proof. The numerical verification of the paper is done by the SymPy
-- script in verify/ (see README).
--
-- Compiled with lean-4.36.0. Updated 2027-01-01 (v2 revision: regime condition and
-- re-computed numerical slice). Manuscript text is NOT included in this repository.

/-! ## Machine-checked part: the degree-of-freedom count -/

/-- Number of quadratic momentum degrees of freedom: f = nN for n spatial dimensions
and N particles. This is the count that appears in the paper as
Omega_p proportional to Q^(f/2) / Gamma(f/2+1). -/
def dof (n N : Nat) : Nat := n * N

/-- The degree-of-freedom count is symmetric in the spatial dimension and the particle
number: f = nN = Nn. This is the algebraic content of the paper's statement that the
momentum count f = nN is symmetric in n and N, while the physical roles of n and N
differ. -/
theorem dof_symmetric (n N : Nat) : dof n N = dof N n := by
  simp [dof, Nat.mul_comm]

/-- The count is at least one for a system with at least one spatial dimension and at
least one particle. -/
theorem dof_positive (n N : Nat) (hn : 1 ≤ n) (hN : 1 ≤ N) : 1 ≤ dof n N := by
  have hn0 : 0 < n := Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn
  have hN0 : 0 < N := Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hN
  simp [dof]
  exact Nat.succ_le_of_lt (Nat.mul_pos hn0 hN0)

/-! ## Continuum statements of the paper: placeholders, not proofs -/

/-- Placeholder for the phase-space volume of the momentum ball, Omega_p.
Gap: the Gamma function and the Euclidean ball volume are needed (Mathlib
VolumeOfBalls); the continuum statement is not formalized in this file. -/
theorem placeholder_lemmaA_volume : True := by sorry

/-- Placeholder for the uniqueness of the maximum of the momentum-part entropy.
Gap: strict monotonicity of the digamma function and positivity of the trigamma
function; the continuum statement is not formalized in this file. -/
theorem placeholder_lemmaB_peak : True := by sorry

/-- Placeholder for the two-sided monotonicity of the momentum-part entropy.
Gap: two-sided monotonicity follows from the digamma properties above; not formalized
here. -/
theorem placeholder_lemmaC_mono : True := by sorry

/-- Placeholder for Proposition 1 (conditional equivalence of the volume and surface
entropies, with the constant -k_B ln(2 eps_f)).
Gap: logarithms and the Gamma function are needed; the equivalence holds only under the
stated density-of-states condition f > 2. Not a proof. -/
theorem placeholder_fop_prop1 : True := by sorry

/-- Placeholder for Proposition 2 (the per-particle entropy as a function of the
spatial dimension, with the classical-regime condition V/(N lambda^n) much greater
than 1). Gap: logarithms and the Sackur-Tetrode form; the regime condition under which
the per-particle value is a classical entropy is stated in the paper. Not a proof. -/
theorem placeholder_fop_prop2 : True := by sorry

/-- Placeholder for the finite-N slice remainder B - A, which is negative and of order
O(ln N / N). Gap: the Gamma function and the Stirling remainder; the values quoted in
the paper are computed by the SymPy script in verify/. Not a proof. -/
theorem placeholder_fop_slice_remainder : True := by sorry

/-- Placeholder for the fixed-density form of Proposition 1: at fixed eps_f,
S_B - S_H = -k_B ln(2 eps_f) and the relative difference is O(1/f).
Gap: logarithms; not formalized here. -/
theorem placeholder_fop_prop1_constant : True := by sorry

/-! ## Cited physical inputs: axioms, not proofs -/

/-- Ryu-Takayanagi area law, S <= A/4G (PRL 96, 181602). Imported physical input. -/
axiom area_law : True

/-- Second law: the entropy of an isolated system does not decrease. Imported physical
input. -/
axiom second_law : True
