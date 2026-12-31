"""Numerical models for §14.13 Nanoparticles (Sixth Edition Vol. 2, pp. 497-505).

Separates the continuous spherical-shell geometric model from textbook material values
and Kubo's metallic quantum-size energy-level spacing formula (Eq. 14.39).
"""

from math import isfinite, pi

DELTA_DEFAULT = 0.30  # nm, representative single-atomic-layer shell thickness
R_LARGE = 30.0  # nm
R_SMALL = 15.0  # nm
R_LIMIT = 0.60  # nm, thick-shell breakdown example (delta / r = 0.5)

# Sixth Edition Vol. 2 p. 498 reference values
AG_MELT_BULK_K = 1234
AG_MELT_NANO_K = 373
TEXTBOOK_SURFACE_EXAMPLES = (
    # (diameter_nm, specific_area_m2_g, surface_atom_pct)
    (5.0, 180.0, 50.0),
    (2.0, 450.0, 82.0),
)

# Metallic silver parameters for Kubo formula (Eq. 14.39) worked example
AG_FERMI_EV = 5.49
AG_ATOM_DENSITY_NM3 = 4.0 / (0.4086 ** 3)  # fcc Ag, ~58.627 atoms / nm^3
KT_300K_MEV = 25.85


def _check_positive(name, value):
    if not isinstance(value, (int, float)) or not isfinite(value) or value <= 0:
        raise ValueError(f"{name} 须为正有限数")


def sphere_volume(r_nm):
    """Volume of a sphere of radius r_nm in nm^3."""
    _check_positive("半径", r_nm)
    return 4.0 * pi * (r_nm ** 3) / 3.0


def shell_volume(r_nm, delta_nm=DELTA_DEFAULT):
    """Exact spherical shell volume V_s = 4/3 * pi * (r^3 - (r - delta)^3) in nm^3."""
    _check_positive("半径", r_nm)
    _check_positive("壳厚", delta_nm)
    if delta_nm > r_nm:
        raise ValueError("连续球壳模型要求壳厚不超过颗粒半径")
    return 4.0 * pi * (r_nm ** 3 - (r_nm - delta_nm) ** 3) / 3.0


def shell_fraction(r_nm, delta_nm=DELTA_DEFAULT):
    """Exact volume fraction of outer shell: f_s = 1 - (1 - delta / r)^3."""
    _check_positive("半径", r_nm)
    _check_positive("壳厚", delta_nm)
    if delta_nm > r_nm:
        raise ValueError("连续球壳模型要求壳厚不超过颗粒半径")
    x = delta_nm / r_nm
    return 1.0 - (1.0 - x) ** 3


def thin_shell_approx(r_nm, delta_nm=DELTA_DEFAULT):
    """First-order flat-slab / thin-shell approximation: f_approx = 3 * delta / r."""
    _check_positive("半径", r_nm)
    _check_positive("壳厚", delta_nm)
    return 3.0 * delta_nm / r_nm


def curvature_deficit(r_nm, delta_nm=DELTA_DEFAULT):
    """Positive shortfall (thin_approx - exact) = 3x^2 - x^3 caused by inner-shell shrinkage."""
    return thin_shell_approx(r_nm, delta_nm) - shell_fraction(r_nm, delta_nm)


def specific_surface_area(r_nm, density_g_cm3=4.0):
    """Geometric specific surface area S_m = 3 / (rho * r) in m^2 / g for non-agglomerated spheres."""
    _check_positive("半径", r_nm)
    _check_positive("密度", density_g_cm3)
    return 3000.0 / (density_g_cm3 * r_nm)


def atom_count(r_nm, atom_density_nm3=AG_ATOM_DENSITY_NM3):
    """Estimated total atoms N in a spherical nanoparticle of radius r_nm."""
    _check_positive("原子数密度", atom_density_nm3)
    n = round(sphere_volume(r_nm) * atom_density_nm3)
    if n < 1:
        raise ValueError("原子数至少为 1")
    return n


def kubo_spacing_mev(r_nm, fermi_ev=AG_FERMI_EV, atom_density_nm3=AG_ATOM_DENSITY_NM3):
    """Kubo average electronic level spacing (Eq. 14.39): delta = 4 * E_i / (3 * N), in meV."""
    _check_positive("费米能", fermi_ev)
    n = atom_count(r_nm, atom_density_nm3)
    return 1000.0 * 4.0 * fermi_ev / (3.0 * n)


def practice_calc(r_nm, delta_nm=DELTA_DEFAULT, density_g_cm3=4.0):
    """Return (exact_pct, thin_pct, shortfall_pp, specific_area_m2_g) for practice sheet."""
    exact = 100.0 * shell_fraction(r_nm, delta_nm)
    thin = 100.0 * thin_shell_approx(r_nm, delta_nm)
    area = specific_surface_area(r_nm, density_g_cm3)
    return exact, thin, thin - exact, area


F_30 = shell_fraction(R_LARGE, DELTA_DEFAULT)
F_15 = shell_fraction(R_SMALL, DELTA_DEFAULT)
DOUBLE_30 = 2.0 * F_30
SHORTFALL_15_PP = 100.0 * (DOUBLE_30 - F_15)


def verify():
    assert abs(100.0 * F_30 - 2.9701) < 1e-6
    assert abs(100.0 * F_15 - 5.8808) < 1e-6
    assert abs(100.0 * DOUBLE_30 - 5.9402) < 1e-6
    assert abs(SHORTFALL_15_PP - 0.0594) < 1e-6
    assert abs(F_15 / F_30 - 1.9800006733780008) < 1e-9
    assert abs(100.0 * shell_fraction(R_LIMIT, DELTA_DEFAULT) - 87.5) < 1e-9
    assert abs(100.0 * thin_shell_approx(R_LIMIT, DELTA_DEFAULT) - 150.0) < 1e-9
    # Volume conservation when halving radius: 1 large sphere = 8 small spheres, total surface doubles
    assert abs(sphere_volume(R_LARGE) / sphere_volume(R_SMALL) - 8.0) < 1e-9
    assert abs(specific_surface_area(R_SMALL, 4.0) / specific_surface_area(R_LARGE, 4.0) - 2.0) < 1e-9
    # Kubo spacing rises sharply as particle shrinks from 20 nm to 2 nm diameter
    d20 = kubo_spacing_mev(10.0)
    d2 = kubo_spacing_mev(1.0)
    assert d20 < 0.1 < KT_300K_MEV < d2


def invalid():
    shell_fraction(0.20, 0.30)
