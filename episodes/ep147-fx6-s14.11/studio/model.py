"""Donnan equilibrium and polyelectrolyte osmotic pressure model for EP147 (§14.11).

Fu Xiancai, Physical Chemistry (6th ed., Vol. 2), §14.11, pp. 488-490:
- Eq. (14.29): Π_1 = c_2 R T  (uncharged macromolecule / protein at isoelectric point)
- Eq. (14.30): Π_2 = (z + 1) c_2 R T  (salt-free polyelectrolyte Na_z P -> z Na^+ + P^{z-})
- Fig. 14.29 equal-volume Donnan transfer:
      (x + z c_2) x = (c_1 - x)^2  =>  x = c_1^2 / (z c_2 + 2 c_1)
- Eq. (14.31): Π_3 = [(z c_2^2 + 2 c_1 c_2 + z^2 c_2^2) / (z c_2 + 2 c_1)] R T
- Eq. (14.32): c_1 << z c_2  =>  Π_3 ≈ (z + 1) c_2 R T
- Eq. (14.33): c_1 >> z c_2  =>  Π_3 ≈ c_2 R T

Units convention in main example (25.0 °C = 298.15 K, equal locked chamber volumes V_L = V_R):
- Concentrations in mmol/L (= mol/m^3), so Π = Δc * R * T / 1000 in kPa.
- Baseline protein: c_2 = 1.00 mmol/L (mass conc ρ = 20.0 g/L, true M = 20.0 kg/mol), z = 15.
- Baseline right-chamber initial NaCl: c_1 = 15.0 mmol/L -> x = 5.00 mmol/L:
  Left: [P^{15-}] = 1.00, [Na^+] = 20.0, [Cl^-] = 5.00 mmol/L;
  Right: [Na^+] = 10.0, [Cl^-] = 10.0 mmol/L;
  Net Δc = 6.00 mmol/L -> Π_3 = 14.87 kPa.
"""

from math import log, sqrt

R_GAS = 8.314462618  # J / (mol * K)
F_FARADAY = 96485.33212  # C / mol
TEMP_K = 298.15  # 25.0 °C
RT_J_PER_MOL = R_GAS * TEMP_K  # 2478.957 J/mol (~2.479 kPa per mmol/L)

C2_MM = 1.00  # mmol/L (= mol/m^3) protein concentration
RHO_G_L = 20.0  # g/L (= kg/m^3), so true molar mass M = 20.0 kg/mol
Z_VALENCE = 15  # Na_15 P -> 15 Na^+ + P^{15-}, fixed charge z*c_2 = 15.0 mmol/L
C1_BASE_MM = 15.0  # mmol/L initial NaCl in right chamber (equal volumes V_L = V_R)


def _check_temp(temp_k: float):
    if temp_k <= 0:
        raise ValueError("Absolute temperature must be positive")


def pi1_neutral_kpa(c2_mm: float = C2_MM, temp_k: float = TEMP_K) -> float:
    """Eq. (14.29): Osmotic pressure (kPa) of uncharged macromolecule P vs pure water."""
    _check_temp(temp_k)
    if c2_mm < 0:
        raise ValueError("Macromolecule concentration must be non-negative")
    return c2_mm * R_GAS * temp_k / 1000.0


def pi2_saltfree_kpa(c2_mm: float = C2_MM, z: int = Z_VALENCE, temp_k: float = TEMP_K) -> float:
    """Eq. (14.30): Osmotic pressure (kPa) of salt-free polyelectrolyte Na_z P vs pure water."""
    _check_temp(temp_k)
    if c2_mm < 0 or z < 0:
        raise ValueError("Concentration and valence magnitude must be non-negative")
    return (z + 1.0) * c2_mm * R_GAS * temp_k / 1000.0


def donnan_transfer_x(c1_mm: float, c2_mm: float = C2_MM, z: float = Z_VALENCE) -> float:
    """Equal-volume salt transfer x (mmol/L) from right to left chamber (Fig. 14.29b, p. 490)."""
    if c1_mm < 0 or c2_mm < 0 or z < 0:
        raise ValueError("Concentrations and valence must be non-negative")
    denom = z * c2_mm + 2.0 * c1_mm
    if denom == 0.0:
        return 0.0
    return (c1_mm * c1_mm) / denom


def equal_volume_state(c1_mm: float = C1_BASE_MM, c2_mm: float = C2_MM, z: float = Z_VALENCE, temp_k: float = TEMP_K) -> dict:
    """Complete equilibrium state for Fig. 14.29(b) & Eq. (14.31) with V_L = V_R."""
    _check_temp(temp_k)
    x = donnan_transfer_x(c1_mm, c2_mm, z)
    na_left = z * c2_mm + x
    cl_left = x
    na_right = c1_mm - x
    cl_right = c1_mm - x
    # Effective particle excess Δc from Eq. (14.31)
    denom = z * c2_mm + 2.0 * c1_mm
    if denom == 0.0:
        delta_c = c2_mm
    else:
        delta_c = (z * (c2_mm ** 2) + 2.0 * c1_mm * c2_mm + (z ** 2) * (c2_mm ** 2)) / denom
    pi3_kpa = delta_c * R_GAS * temp_k / 1000.0
    rho_g_l = c2_mm * RHO_G_L
    m_app = (rho_g_l * R_GAS * temp_k / 1000.0) / pi3_kpa if pi3_kpa > 0 else 0.0
    psi_mv = 0.0
    if cl_left > 0 and cl_right > 0:
        # Donnan membrane potential ψ_left - ψ_right = -(RT/F) ln([Na+]_L / [Na+]_R) in mV
        psi_mv = -1000.0 * (R_GAS * temp_k / F_FARADAY) * log(na_left / na_right)
    return {
        "x": x,
        "p_left": c2_mm,
        "na_left": na_left,
        "cl_left": cl_left,
        "na_right": na_right,
        "cl_right": cl_right,
        "prod_left": na_left * cl_left,
        "prod_right": na_right * cl_right,
        "delta_c": delta_c,
        "ratio_to_pi1": delta_c / c2_mm if c2_mm > 0 else 1.0,
        "pi3_kpa": pi3_kpa,
        "m_app_kg_mol": m_app,
        "psi_mv": psi_mv,
    }


def constant_bath_ions(cs_mm: float, cf_mm: float) -> tuple[float, float]:
    """Large-bath Donnan ion distribution (pcx-775): c_+ - c_- = C_f and c_+ c_- = c_s^2."""
    if cs_mm < 0 or cf_mm < 0:
        raise ValueError("Bath salt and fixed charge concentrations must be non-negative")
    disc = sqrt(cf_mm * cf_mm + 4.0 * cs_mm * cs_mm)
    return ((disc + cf_mm) / 2.0, (disc - cf_mm) / 2.0)


def practice_calc(c1_mm: float, c2_mm: float, z_val: float):
    """Worksheet calculator: returns (x_mm, cl_left, cl_right, na_left, pi3_kpa, m_app_kg_mol)."""
    if c2_mm <= 0 or z_val < 0 or c1_mm < 0:
        raise ValueError("Invalid worksheet inputs")
    st = equal_volume_state(c1_mm, c2_mm, z_val, TEMP_K)
    return (
        round(st["x"], 2),
        round(st["cl_left"], 2),
        round(st["cl_right"], 2),
        round(st["na_left"], 2),
        round(st["pi3_kpa"], 2),
        round(st["m_app_kg_mol"], 2),
    )


def verify():
    """Verify neutral case, salt-free case, baseline Fig. 14.29, and high-salt swamping limit."""
    # Neutral protein (z=0, c1=15 mM): NaCl splits 7.5 : 7.5 mM, Π = c2 RT = 2.48 kPa, M = 20.0 kg/mol
    assert practice_calc(15.0, 1.0, 0.0) == (7.5, 7.5, 7.5, 7.5, 2.48, 20.0)
    # Baseline charged protein (z=15, c2=1.0 mM, c1=15.0 mM): x=5.0, Cl 5 vs 10, Na 20 vs 10, Π3=14.87 kPa
    assert practice_calc(15.0, 1.0, 15.0) == (5.0, 5.0, 10.0, 20.0, 14.87, 3.33)
    # Salt-free charged protein (Eq. 14.30): Π2 = 16 * 2.47896 = 39.66 kPa, M_app = 1.25 kg/mol
    assert practice_calc(0.0, 1.0, 15.0) == (0.0, 0.0, 0.0, 15.0, 39.66, 1.25)
    # High-salt swamping (Eq. 14.33, c1=500 mM): Δc = 1240/1015 = 1.2217 mM -> Π3 = 3.03 kPa
    assert practice_calc(500.0, 1.0, 15.0)[4] == 3.03
    # Reconcile equal-volume (c1=15 -> right eq 10) with constant-bath (cs=10, Cf=15): identical (20.0, 5.0)!
    assert constant_bath_ions(10.0, 15.0) == (20.0, 5.0)


def invalid():
    """Trigger domain ValueError for negative salt concentration."""
    return donnan_transfer_x(-1.0, 1.0, 15.0)
