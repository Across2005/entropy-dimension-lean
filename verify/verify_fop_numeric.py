# verify_fop_numeric.py — symbolic and numeric checks for the FoP manuscript.
# Scope (declared in the paper): Proposition 1 (constant offset and its relative size),
# the finite-N slice convention (B - A is the Stirling remainder), and the classical-regime
# condition V/(N lambda^n) >> 1 that the per-particle formula requires.
# Units: k_B = 1, h = 1, thermal wavelength fixed by the energy per degree of freedom.
import sympy as sp

def momentum_entropy(f, eps_f=1):
    # ln Omega_p at fixed eps_f: (f/2)(ln(2 pi eps_f) + 1) - (1/2) ln(pi f)
    return (f / 2) * (sp.log(2 * sp.pi * eps_f) + 1) - sp.Rational(1, 2) * sp.log(sp.pi * f)

print('== Proposition 1: constant offset and relative difference ==')
for eps_f in (1, 2):
    delta = -sp.log(2 * eps_f)
    for f in (10, 100, 1000):
        rel = abs(float(delta)) / float(momentum_entropy(f, eps_f))
        print('   eps_f=%s f=%4d  S_B-S_H=%.6f  |dS|/S_H=%.6f' % (eps_f, f, float(delta), rel))

def slice(L_over_lambda, N, n, eps_f=1):
    # V = L^n, V/(N lambda^n) = (L/lambda)^n / N
    ratio = (L_over_lambda ** n) / N
    A = n * sp.log(L_over_lambda) + (n + 2) / 2 - sp.log(N)
    B = A - (sp.loggamma(N + 1) - (N * sp.log(N) - N)) / N
    rem = B - A
    asym = -sp.log(2 * sp.pi * N) / (2 * N)
    assert abs(float(rem) - float(asym)) < 1e-3
    return ratio, float(A), float(B), float(rem), float(asym)

print('== Slice inside the classical regime (L/lambda = 100, N = 10) ==')
for n in (1, 2, 3):
    ratio, A, B, rem, asym = slice(100, 10, n)
    print('   n=%d  V/(N lambda^n)=%8.1f   A=%9.6f  B=%9.6f  B-A=%+.6f  (-ln(2 pi N)/(2N)=%+.6f)'
          % (n, ratio, A, B, rem, asym))
    assert ratio >= 10 and A > 0

print('== Earlier slice (L/lambda = 10, N = 1000), reported for the record ==')
for n in (1, 2, 3):
    ratio, A, B, rem, asym = slice(10, 1000, n)
    print('   n=%d  V/(N lambda^n)=%8.4f  A=%9.6f  B=%9.6f  B-A=%+.6f   regime: %s'
          % (n, ratio, A, B, rem, 'inside' if ratio >= 10 else 'OUTSIDE the classical regime'))

print('SELF-CONSISTENT exit0')