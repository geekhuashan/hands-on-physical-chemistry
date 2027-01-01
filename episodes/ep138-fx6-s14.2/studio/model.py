"""Making and cleaning sols for EP138 (§14.2, 6th ed. vol. 2, pp. 433-441)."""
from math import exp, log, pi

RT = 8.314 * 298.15


def crack(radius_nm, surface_energy=1.0):
    """Energy in J to split one sphere through the middle (two new faces)."""
    return 2 * pi * (radius_nm * 1e-9) ** 2 * surface_energy


def touch(radius_nm, hamaker=1e-19, gap_nm=1.0):
    """Energy in J holding two equal touching spheres (text eq. 14.19)."""
    return hamaker * radius_nm / (12 * gap_nm)


def solubility_ratio(gamma_mj, molar_volume_cm3, radius_nm):
    """Kelvin equation against a bulk solid (text eq. 14.2)."""
    if radius_nm <= 0:
        raise ValueError("Radius must be positive")
    return exp(2 * gamma_mj * 1e-3 * molar_volume_cm3 * 1e-6 / (RT * radius_nm * 1e-9))


def practice_calc(gamma_mj, molar_volume_cm3, radius_nm):
    """Solubility ratio, extra percent, and the radius in nm at which solubility doubles."""
    s = solubility_ratio(gamma_mj, molar_volume_cm3, radius_nm)
    double = 2 * gamma_mj * 1e-3 * molar_volume_cm3 * 1e-6 / (RT * log(2)) * 1e9
    return round(s, 2), round(100 * (s - 1)), round(double, 1)


def verify():
    assert practice_calc(100, 50, 10) == (1.5, 50, 5.8)
    assert practice_calc(100, 50, 100) == (1.04, 4, 5.8)
    assert 1e4 < crack(100) / touch(100) < 1e5


def invalid():
    return solubility_ratio(100, 50, 0)
