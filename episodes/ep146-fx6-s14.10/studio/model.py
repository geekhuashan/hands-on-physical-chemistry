"""Macromolecular solution molar-mass averages, colligative/viscometric models for EP146 (§14.10).

Fu Xiancai, Physical Chemistry (6th ed., Vol. 2), §14.10, pp. 480-488:
- Table 14.10 (p. 481): Comparison of lyophobic sols, macromolecular solutions, and small-molecule solutions.
- Eq. (14.23): M_n = sum(N_i M_i) / sum(N_i) = sum(x_i M_i)
- Eq. (14.24): M_m = sum(N_i M_i^2) / sum(N_i M_i) = sum(m_i M_i) / sum(m_i) = sum(w_i M_i)
- Eq. (14.25): M_Z = sum(N_i M_i^3) / sum(N_i M_i^2) = sum(m_i M_i^2) / sum(m_i M_i)
- Eq. (14.26): M_eta = [sum(N_i M_i^(alpha+1)) / sum(N_i M_i)]^(1/alpha) = [sum(w_i M_i^alpha)]^(1/alpha)
- Table 14.11 & Example 14.2 (pp. 484-485):
    Base polymer: m_1 = 0.100 kg (100.0 g), M_1 = 100.0 kg/mol (n_1 = 0.00100 mol).
    (1) Add m_2 = 0.001 kg (1.0 g, 0.99% mass) of M_2 = 1.0 kg/mol (n_2 = 0.00100 mol):
        M_n = 50.50 kg/mol, M_m = 99.02 kg/mol, M_Z = 99.99 kg/mol, M_m / M_n = 1.961.
    (2) Add m_2 = 0.001 kg (1.0 g, 0.99% mass) of M_2 = 10000.0 kg/mol (n_2 = 1e-7 mol):
        M_n = 100.99 kg/mol, M_m = 198.02 kg/mol, M_Z = 5050.0 kg/mol, M_m / M_n = 1.961.
- Eq. (14.27): M_n = m / (n_i / x)  (end-group analysis, e.g. polycaprolactam)
- Eq. (14.28): Π / ρ = R T / M_n + A_2 ρ  (dilute macromolecular osmotic pressure extrapolation ρ -> 0)
- Table 14.12 (p. 487): η_r = η / η_0, η_sp = η_r - 1, η_sp / c, [η] = lim_{c->0}(η_sp / c) = lim_{c->0}(ln η_r / c),
  with [η] = K M^alpha.
"""

from math import log

R_GAS = 8.314462618  # J / (mol * K)
TEMP_K = 298.15  # 25.0 °C
RT_J_PER_MOL = R_GAS * TEMP_K  # 2478.957 J/mol

BASE_M1_G = 100.0  # 0.100 kg base polymer in Example 14.2
BASE_MM1_KG_MOL = 100.0  # 100.0 kg/mol base polymer
DEFAULT_ALPHA = 0.70  # typical good-solvent Mark-Houwink exponent (0.5 <= alpha <= 1.0)
DEFAULT_A2_SLOPE = 1.20  # Pa * m^6 / kg^2 linear slope in textbook Eq. (14.28) Π/ρ = RT/M_n + A_2 ρ

# Textbook p. 486 colligative order-of-magnitude comparison (M_r = 5e4, w = 0.01)
COLLIGATIVE_P486 = {
    "delta_p_pa": 0.04,
    "delta_tb_k": 5.0e-4,
    "delta_tf_k": 1.0e-3,
    "pi_pa": 98.0,
}


def _validate_fractions(masses_kg: list[float], molar_masses_kg_mol: list[float]):
    if len(masses_kg) != len(molar_masses_kg_mol) or not masses_kg:
        raise ValueError("Mass and molar-mass lists must be non-empty and of equal length")
    total_m = 0.0
    for m_i, mm_i in zip(masses_kg, molar_masses_kg_mol):
        if m_i < 0:
            raise ValueError("Component mass must be non-negative")
        if mm_i <= 0:
            raise ValueError("Component molar mass must be strictly positive")
        total_m += m_i
    if total_m <= 0:
        raise ValueError("Total polymer mass must be strictly positive")


def molar_mass_averages(
    masses_kg: list[float],
    molar_masses_kg_mol: list[float],
    alpha: float = DEFAULT_ALPHA,
) -> dict:
    """Compute Eqs. (14.23)-(14.26): M_n, M_m, M_Z, M_eta (in kg/mol) and polydispersity M_m / M_n."""
    _validate_fractions(masses_kg, molar_masses_kg_mol)
    if alpha <= 0 or alpha > 2.0:
        raise ValueError("Mark-Houwink exponent alpha must be in (0, 2]")

    moles = [m_i / mm_i for m_i, mm_i in zip(masses_kg, molar_masses_kg_mol)]
    sum_n = sum(moles)
    sum_m = sum(masses_kg)  # equals sum(n_i * M_i)
    sum_m_M = sum(m_i * mm_i for m_i, mm_i in zip(masses_kg, molar_masses_kg_mol))
    sum_m_M2 = sum(m_i * (mm_i ** 2) for m_i, mm_i in zip(masses_kg, molar_masses_kg_mol))
    sum_w_Ma = sum((m_i / sum_m) * (mm_i ** alpha) for m_i, mm_i in zip(masses_kg, molar_masses_kg_mol))

    mn = sum_m / sum_n
    mm = sum_m_M / sum_m
    mz = sum_m_M2 / sum_m_M
    meta = sum_w_Ma ** (1.0 / alpha)
    return {
        "total_mass_kg": sum_m,
        "total_moles": sum_n,
        "moles": moles,
        "mole_fractions": [n_i / sum_n for n_i in moles],
        "mass_fractions": [m_i / sum_m for m_i in masses_kg],
        "mn": mn,
        "mm": mm,
        "mz": mz,
        "meta": meta,
        "pdi": mm / mn,
    }


def binary_blend_state(
    m2_g: float,
    mm2_kg_mol: float,
    alpha: float = DEFAULT_ALPHA,
    m1_g: float = BASE_M1_G,
    mm1_kg_mol: float = BASE_MM1_KG_MOL,
    temp_k: float = TEMP_K,
) -> dict:
    """Example 14.2 binary blend of base polymer (m1_g, mm1_kg_mol) + additive (m2_g, mm2_kg_mol)."""
    if temp_k <= 0:
        raise ValueError("Absolute temperature must be positive")
    if m1_g <= 0 or m2_g < 0 or mm1_kg_mol <= 0 or mm2_kg_mol <= 0:
        raise ValueError("Invalid binary blend masses or molar masses")
    masses_kg = [m1_g / 1000.0, m2_g / 1000.0] if m2_g > 0 else [m1_g / 1000.0]
    mms = [mm1_kg_mol, mm2_kg_mol] if m2_g > 0 else [mm1_kg_mol]
    avg = molar_mass_averages(masses_kg, mms, alpha=alpha)
    intercept_j_kg = (R_GAS * temp_k) / avg["mn"]
    avg["intercept_j_kg"] = intercept_j_kg
    return avg


def chain_mixing_entropy_per_seg_kb(phi_p: float, m_seg: int) -> float:
    """pcx-766 lattice chain-head mixing entropy per segment in units of k_B: -(1 / m) ln(phi_p)."""
    if not (0.0 < phi_p <= 1.0):
        raise ValueError("Polymer volume fraction phi_p must satisfy 0 < phi_p <= 1")
    if m_seg <= 0:
        raise ValueError("Segments per chain m_seg must be positive")
    if phi_p == 1.0:
        return 0.0
    return -log(phi_p) / float(m_seg)


def end_group_mn_kg_mol(sample_mass_g: float, end_group_mol: float, end_groups_per_chain: int = 1) -> float:
    """Eq. (14.27): M_n (kg/mol) from sample mass m (g -> kg) and titrated end-group moles n_i."""
    if sample_mass_g <= 0 or end_group_mol <= 0 or end_groups_per_chain <= 0:
        raise ValueError("Sample mass, titrated moles, and end-group count x must be positive")
    chain_mol = end_group_mol / float(end_groups_per_chain)
    return (sample_mass_g / 1000.0) / chain_mol


def reduced_osmotic_pi_over_rho(
    rho_kg_m3: float,
    mn_kg_mol: float,
    a2_slope: float = DEFAULT_A2_SLOPE,
    temp_k: float = TEMP_K,
) -> float:
    """Eq. (14.28): Π / ρ = R T / M_n + A_2 ρ in J/kg (= Pa * m^3 / kg), with ρ in kg/m^3 (= g/L)."""
    if rho_kg_m3 < 0 or mn_kg_mol <= 0 or temp_k <= 0:
        raise ValueError("Invalid osmotic concentration, molar mass, or temperature")
    return (R_GAS * temp_k) / mn_kg_mol + a2_slope * rho_kg_m3


def osmotic_pressure_pa(
    rho_kg_m3: float,
    mn_kg_mol: float,
    a2_slope: float = DEFAULT_A2_SLOPE,
    temp_k: float = TEMP_K,
) -> float:
    """Osmotic pressure Π (Pa) corresponding to Eq. (14.28)."""
    return rho_kg_m3 * reduced_osmotic_pi_over_rho(rho_kg_m3, mn_kg_mol, a2_slope, temp_k)


def viscosity_table_quantities(eta: float, eta0: float, c_g_100cm3: float) -> dict:
    """Table 14.12 (p. 487): relative, specific, reduced, and inherent viscosity quantities."""
    if eta <= 0 or eta0 <= 0 or eta < eta0 or c_g_100cm3 <= 0:
        raise ValueError("Solution viscosity eta >= eta0 > 0 and concentration c > 0 required")
    eta_r = eta / eta0
    eta_sp = eta_r - 1.0
    return {
        "eta_r": eta_r,
        "eta_sp": eta_sp,
        "eta_red": eta_sp / c_g_100cm3,
        "eta_inh": log(eta_r) / c_g_100cm3,
    }


def practice_calc(m2_g: float, mm2_kg_mol: float, alpha: float):
    """Worksheet calculator: returns (M_n, M_m, M_Z, M_eta, M_m/M_n, RT/M_n intercept at 25 °C)."""
    st = binary_blend_state(m2_g, mm2_kg_mol, alpha=alpha)
    return (
        round(st["mn"], 2),
        round(st["mm"], 2),
        round(st["mz"], 2),
        round(st["meta"], 2),
        round(st["pdi"], 2),
        round(st["intercept_j_kg"], 2),
    )


def verify():
    """Verify textbook Example 14.2(1)-(2), pcx-766 entropy ratio, and Eqs. (14.27)-(14.28)."""
    # Monodisperse baseline (100 g of 100 kg/mol): all four averages equal 100.00 kg/mol, PDI = 1.00
    assert practice_calc(0.0, 100.0, 0.70) == (100.0, 100.0, 100.0, 100.0, 1.0, 24.79)
    # Textbook Example 14.2(1): +1.0 g (0.001 kg) of 1.0 kg/mol -> M_n=50.5, M_m=99.02, M_Z=99.99
    c1 = practice_calc(1.0, 1.0, 0.70)
    assert c1 == (50.5, 99.02, 99.99, 98.64, 1.96, 49.09)
    # Textbook Example 14.2(2): +1.0 g (0.001 kg) of 10^4 kg/mol -> M_n=100.99, M_m=198.02, M_Z=5050.0
    c2 = practice_calc(1.0, 10000.0, 0.70)
    assert c2 == (100.99, 198.02, 5050.0, 135.79, 1.96, 24.55)
    # Strictly ordered averages M_Z > M_m > M_eta > M_n for polydisperse systems with 0 < alpha < 1
    assert c1[2] > c1[1] > c1[3] > c1[0]
    assert c2[2] > c2[1] > c2[3] > c2[0]
    # pcx-766 chain-head mixing entropy per segment at phi_p = 0.10: m=10 is 10x higher than m=100
    s10 = chain_mixing_entropy_per_seg_kb(0.10, 10)
    s100 = chain_mixing_entropy_per_seg_kb(0.10, 100)
    assert round(s10, 4) == 0.2303 and round(s100, 5) == 0.02303
    # Eq. (14.27) end-group titration: 2.50 g polycaprolactam (x=1 -COOH) using 1.00e-4 mol NaOH -> 25.0 kg/mol
    assert round(end_group_mn_kg_mol(2.50, 1.0e-4, 1), 2) == 25.0
    # Eq. (14.28) zero-concentration extrapolation recovers exact M_n
    assert round(RT_J_PER_MOL / reduced_osmotic_pi_over_rho(0.0, 50.5), 2) == 50.5


def invalid():
    """Trigger domain ValueError for non-positive component molar mass."""
    return binary_blend_state(1.0, -5.0, 0.70)
