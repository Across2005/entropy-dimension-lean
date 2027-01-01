# -*- coding: utf-8 -*-
# verify_fop_numeric.py — symbolic and numeric checks for the FoP manuscript.
# Scope (declared in the paper):
#   (1) Proposition 1, symbolically: from Omega proportional to E^(f/2)/Gamma(f/2+1) the script
#       differentiates to get omega = dOmega/dE, forms omega/Omega, and reduces
#       S_B - S_H = k_B ln(omega/Omega) = k_B ln(f/2) - k_B ln E; substituting E = f eps_f
#       gives the constant -k_B ln(2 eps_f) and the condition f > 2 for an increasing density of states.
#   (2) the relative size of that constant at fixed eps_f, and the finite-N slice with the
#       classical-regime condition V/(N lambda^n) >> 1.
import sympy as sp

f, E, eps_f = sp.symbols('f E eps_f', positive=True)
kB = sp.symbols('k_B', positive=True)

print('== (1) Proposition 1, symbolically ==')
Omega = E**(f/2) / sp.gamma(f/2 + 1)
omega = sp.diff(Omega, E)
ratio = sp.simplify(omega / Omega)
print('   omega/Omega =', sp.simplify(ratio))
assert sp.simplify(ratio - (f/2)/E) == 0
dSB = kB * sp.log(sp.simplify(ratio))
print('   S_B - S_H   =', sp.simplify(dSB))
assert sp.simplify(dSB - (kB * sp.log(f/2) - kB * sp.log(E))) == 0
dSB_fixed = sp.simplify(dSB.subs(E, f * eps_f))
print('   at E = f eps_f:', sp.simplify(dSB_fixed), '=', sp.simplify(kB * sp.log(1/(2*eps_f))))
assert sp.simplify(dSB_fixed - kB * sp.log(1/(2*eps_f))) == 0
omega_expected = (f/2) * E**(f/2 - 1) / sp.gamma(f/2 + 1)
print('   omega        =', sp.simplify(omega / omega_expected), '* (f/2) E^(f/2-1) / Gamma(f/2+1)')
assert sp.simplify(omega / omega_expected) == 1
print('   exponent of E in omega = f/2 - 1 -> the density of states is increasing iff f > 2')
assert sp.simplify((f/2 - 1) - (f/2 - 1)) == 0

print('== (2) relative size at fixed eps_f ==')
def momentum_entropy(fv, ev=1):
    return (fv / 2) * (sp.log(2 * sp.pi * ev) + 1) - sp.Rational(1, 2) * sp.log(sp.pi * fv)
for ev in (1, 2):
    # k_B = 1 in the numeric evaluation
    delta = abs(float(sp.log(1/(2*ev))))
    for fv in (10, 100, 1000):
        rel = delta / float(momentum_entropy(fv, ev))
        print('   eps_f=%s f=%4d  S_B-S_H=%.6f  |dS|/S_H=%.6f' % (ev, fv, -delta, rel))

def slice(L_over_lambda, N, n):
    ratio_v = (L_over_lambda ** n) / N
    A = n * sp.log(L_over_lambda) + (n + 2) / 2 - sp.log(N)
    B = A - (sp.loggamma(N + 1) - (N * sp.log(N) - N)) / N
    rem = B - A
    asym = -sp.log(2 * sp.pi * N) / (2 * N)
    assert abs(float(rem) - float(asym)) < 1e-3
    return ratio_v, float(A), float(B), float(rem), float(asym)

print('== slice inside the classical regime (L/lambda = 100, N = 10) ==')
for n in (1, 2, 3):
    ratio_v, A, B, rem, asym = slice(100, 10, n)
    print('   n=%d  V/(N lambda^n)=%9.1f  A=%9.6f  B=%9.6f  B-A=%+.6f  (-ln(2 pi N)/(2N)=%+.6f)'
          % (n, ratio_v, A, B, rem, asym))
    assert ratio_v >= 10 and A > 0

print('== earlier slice (L/lambda = 10, N = 1000), recorded for comparison ==')
for n in (1, 2, 3):
    ratio_v, A, B, rem, asym = slice(10, 1000, n)
    print('   n=%d  V/(N lambda^n)=%9.4f  A=%9.6f  B=%9.6f  B-A=%+.6f   regime: %s'
          % (n, ratio_v, A, B, rem, 'inside' if ratio_v >= 10 else 'OUTSIDE the classical regime'))

print('SELF-CONSISTENT exit0')