"""Deterministic rheological calculations for EP148 (*§14.12 流变学简介, Sixth Ed. Vol. 2 pp. 491–496).

Covers:
- Parallel-plate shear kinematics: D = v / h (Fig. 14.30)
- Newton viscosity law: F = η A (dv/dy), τ = η · D (Eqs. 14.34–14.35)
- Bingham plastic fluid: τ - τ_y = η_pl · D for τ > τ_y (Eq. 14.36)
- Power-law pseudoplastic (0 < n < 1, Eq. 14.37) and dilatant (n > 1, Eq. 14.38) fluids: τ = K · D^n
- Apparent viscosity: η_a = τ / D (= cot θ on textbook D-vertical vs τ-horizontal Fig. 14.31)
- Thixotropic hysteresis loop (Fig. 14.32) and viscoelastic creep / Weissenberg normal stress profile (Fig. 14.33)
"""

from math import exp

# Opening parallel-plate experiment constants (25 °C isothermal, laminar, no-slip)
GAP_MM = 0.50          # h = 0.50 mm = 5.0e-4 m
THIN_GAP_MM = 0.25     # thin spacer comparison = 0.25 mm
AREA_CM2 = 100.0       # A = 100 cm^2 = 0.010 m^2
AREA_M2 = AREA_CM2 * 1e-4

V_SLOW_MMS = 2.0       # v1 = 2.0 mm/s -> D1 = 4.0 s^-1
V_FAST_MMS = 8.0       # v2 = 8.0 mm/s (4x) -> D2 = 16.0 s^-1

# Fluid parameters at 25 °C
HONEY_ETA = 5.00       # Pa·s (Newtonian liquid honey)
LOTION_K = 10.0        # Pa·s^0.5 (Sunscreen emulsion power-law consistency)
LOTION_N = 0.50        # dimensionless flow behavior index (0 < n < 1, pseudoplastic)

# Comparison archetypes on Fig. 14.31 (D vertical vs τ horizontal)
PASTE_TAU_Y = 30.0     # Pa (Bingham yield stress τ_y, Eq. 14.36)
PASTE_ETA_PL = 2.50    # Pa·s (plastic viscosity η_pl)
SLURRY_K = 1.25        # Pa·s^1.5 (Dilatant >40% powder slurry, Eq. 14.38)
SLURRY_N = 1.50        # n > 1


def shear_rate(v_mms: float, gap_mm: float = GAP_MM) -> float:
    """Compute shear rate D = v / h in s^-1 (mm/s divided by mm)."""
    if v_mms < 0:
        raise ValueError("Plate velocity must be non-negative")
    if gap_mm <= 0:
        raise ValueError("Plate gap must be positive")
    return v_mms / gap_mm


def power_law_stress(d_rate: float, k_cons: float, n_idx: float) -> float:
    """Compute shear stress τ = K * D^n in Pa (Eqs. 14.35, 14.37, 14.38)."""
    if d_rate < 0:
        raise ValueError("Shear rate D must be non-negative")
    if k_cons <= 0 or n_idx <= 0:
        raise ValueError("Consistency K and flow index n must be positive")
    if d_rate == 0.0:
        return 0.0
    return k_cons * (d_rate ** n_idx)


def apparent_viscosity(tau_pa: float, d_rate: float) -> float:
    """Compute apparent viscosity η_a = τ / D in Pa·s (cotangent on textbook D–τ plot)."""
    if d_rate <= 0 or tau_pa < 0:
        raise ValueError("Positive shear rate and non-negative stress required")
    return tau_pa / d_rate


def pull_force_n(tau_pa: float, area_cm2: float = AREA_CM2) -> float:
    """Compute tangential pull force F = τ * A in N."""
    if tau_pa < 0 or area_cm2 <= 0:
        raise ValueError("Invalid stress or area")
    return tau_pa * (area_cm2 * 1e-4)


def bingham_rate(tau_pa: float, tau_y: float = PASTE_TAU_Y, eta_pl: float = PASTE_ETA_PL) -> float:
    """Compute shear rate D for Bingham plastic fluid: τ - τ_y = η_pl * D (Eq. 14.36)."""
    if tau_pa < 0 or tau_y < 0 or eta_pl <= 0:
        raise ValueError("Invalid Bingham parameters")
    if tau_pa <= tau_y:
        return 0.0
    return (tau_pa - tau_y) / eta_pl


def thixotropy_loop(d_max: float = 20.0, steps: int = 40):
    """Return (up_curve, down_curve) of (tau_pa, d_rate) points for textbook Fig. 14.32.

    On textbook axes (horizontal τ, vertical D), ramping D up requires larger τ (intact gel network),
    while ramping D down immediately gives smaller τ at the same D (broken structure before Brownian recovery),
    forming a counter-clockwise loop on the (τ, D) plane.
    """
    if d_max <= 0 or steps < 4:
        raise ValueError("Invalid loop bounds")
    up = []
    down = []
    for i in range(steps + 1):
        d = d_max * i / steps
        # Up-ramp: structure progressively breaks down
        tau_up = 12.0 * (d ** 0.72) if d > 0 else 0.0
        # Down-ramp: broken sol state has lower effective viscosity linear/weakly curved back to origin
        tau_max = 12.0 * (d_max ** 0.72)
        tau_down = tau_max * ((d / d_max) ** 0.96) if d > 0 else 0.0
        up.append((tau_up, d))
        down.append((tau_down, d))
    return up, list(reversed(down))


def creep_strain(t_sec: float, gamma_el: float = 0.35, gamma_delayed: float = 0.55, tau_ret: float = 2.2, eta_flow: float = 0.06) -> float:
    """Viscoelastic creep strain γ(t) under constant step shear stress for t >= 0 (p. 496)."""
    if t_sec < 0:
        raise ValueError("Time must be non-negative")
    return gamma_el + gamma_delayed * (1.0 - exp(-t_sec / tau_ret)) + eta_flow * t_sec


def practice_calc(v_mms: float, gap_mm: float, n_idx: float):
    """Worksheet calculator used by thermotest.py: returns (D_s1, tau_pa, force_n, eta_a_pas)
    using K matched so slow state D=4.0 s^-1 has τ=20.0 Pa when n=0.50 (K=10.0) or n=1.00 (η=5.00).
    Here we fix reference τ_ref = 20.0 Pa at D_ref = 4.0 s^-1 -> K(n) = 20.0 / (4.0 ** n_idx).
    """
    d = shear_rate(v_mms, gap_mm)
    if d <= 0:
        raise ValueError("Practice calculator requires positive plate speed")
    k_eff = 20.0 / (4.0 ** n_idx)
    tau = power_law_stress(d, k_eff, n_idx)
    force = pull_force_n(tau, AREA_CM2)
    eta_a = apparent_viscosity(tau, d)
    return (round(d, 2), round(tau, 2), round(force, 3), round(eta_a, 2))


def verify():
    """Self-test baseline examples, midpoints, endpoints, and counterexamples."""
    assert practice_calc(2.0, 0.50, 1.0) == (4.0, 20.0, 0.2, 5.0)
    assert practice_calc(8.0, 0.50, 1.0) == (16.0, 80.0, 0.8, 5.0)
    assert practice_calc(8.0, 0.50, 0.5) == (16.0, 40.0, 0.4, 2.5)
    assert practice_calc(2.0, 0.25, 1.0) == (8.0, 40.0, 0.4, 5.0)
    assert bingham_rate(25.0, 30.0, 2.5) == 0.0
    assert abs(bingham_rate(70.0, 30.0, 2.5) - 16.0) < 1e-9
    assert creep_strain(2.0) > creep_strain(0.0)


def invalid():
    """Trigger domain ValueError for zero plate gap."""
    return shear_rate(2.0, 0.0)

