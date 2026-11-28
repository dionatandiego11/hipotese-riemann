import numpy as np
from mpmath import mp
from collatz.cost_residues import cost_counts, generator_counts, project_counts
from collatz.wirsching_mellin import (
    discrete_scale_log_laplace,
    smooth_asymptotic_with_small_s,
    fourier_coefficient_zeta,
)


def test_discrete_cost_counts_sum_and_polynomial_identity():
    """Verify exact sum of discrete cost_counts and exact Laplace polynomial identity."""
    for L in range(1, 7):
        K_max = 3**L - 1 - L
        counts = cost_counts(L, K_max)
        assert len(counts) == K_max + 1
        assert sum(counts) == (2**L) * (3**(L * (L - 1) // 2))

    # Exact identity between discrete counts Laplace sum and finite product at L=5
    L = 5
    counts = cost_counts(L, 3**L - 1 - L)
    with mp.workdps(35):
        s = mp.mpf('0.05')
        pl_discrete = discrete_scale_log_laplace(counts, L, s, high_precision=True)
        pl_product = sum(mp.log(1 - mp.exp(-2 * (3**i) * s)) for i in range(L))
        assert abs(pl_discrete - pl_product) < mp.mpf('1e-30')


def test_discrete_crossover_locks_onto_riemann_zeta():
    """Verify crossover from finite truncation (L=6) to Riemann zeta lock-in (L=9)."""
    with mp.workdps(30):
        s_base = 0.002
        K_steps = 32
        u_vals = np.arange(K_steps) / K_steps
        s_vals = s_base * (3.0 ** u_vals)
        tau_1 = float(2 * mp.pi / mp.log(3))
        c1_theo = complex(fourier_coefficient_zeta(1) * (mp.mpf(s_base) ** mp.mpc(0, tau_1)))

        errors = {}
        for L in (6, 9):
            K_max = 3**L - 1 - L
            counts = cost_counts(L, K_max)
            counts_f = np.array([float(c) for c in counts], dtype=np.float64)
            rems = []
            for s in s_vals:
                pl = discrete_scale_log_laplace(counts_f, L, s, high_precision=False)
                smooth = float(smooth_asymptotic_with_small_s(s))
                rems.append(pl - smooth)
            rems = np.array(rems)
            c1_num = np.sum(rems * np.exp(-2j * np.pi * u_vals)) / K_steps
            errors[L] = abs(c1_num - c1_theo) / abs(c1_theo)

        # L=6 is below cutoff (2*3^6*0.002 = 2.916), so truncation error is huge
        assert errors[6] > 10.0
        # L=9 is well above cutoff (2*3^9*0.002 = 78.732), locking onto zeta c1
        assert errors[9] < 1e-8


def test_generator_counts_mod3_asymmetry_tanh():
    """Verify multiples of 3 have zero predecessors and mod-3 unit asymmetry equals tanh(s/2)."""
    L = 4
    K_max = 3**L - 1 - L
    gen = generator_counts(L, K_max)

    # Check multiples of 3 are strictly 0
    for counter in gen:
        proj = project_counts(counter, 1)
        assert proj.get(0, 0) == 0

    for s_val in (0.1, 0.02, 0.005):
        weights = np.zeros(3)
        for k, counter in enumerate(gen):
            w = np.exp(-k * s_val)
            proj = project_counts(counter, 1)
            for r, cnt in proj.items():
                weights[r] += cnt * w
        asymmetry = abs(weights[2] - weights[1]) / (weights[2] + weights[1])
        expected_tanh = np.tanh(s_val / 2.0)
        assert abs(asymmetry - expected_tanh) < 1e-12
