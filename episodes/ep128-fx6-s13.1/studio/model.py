"""Pull and work of a soap film for EP128 (§13.1, 6th ed. vol. 2, pp. 335-340)."""


def pull(gamma_mn, rod_cm):
    """Force (mN) on the sliding rod; the film has two faces."""
    if gamma_mn <= 0 or rod_cm <= 0:
        raise ValueError("Tension and length must be positive")
    return 2 * gamma_mn * rod_cm / 100


def work(gamma_mn, rod_cm, move_cm):
    """Work (microjoule) to slide the rod slowly."""
    return pull(gamma_mn, rod_cm) * move_cm * 10


def practice_calc(gamma_mn, rod_cm, move_cm):
    """Force (mN), new surface (cm2, both faces), work (microjoule)."""
    return round(pull(gamma_mn, rod_cm), 2), round(2 * rod_cm * move_cm, 1), round(work(gamma_mn, rod_cm, move_cm), 1)


def verify():
    assert practice_calc(25, 4, 2) == (2, 16, 40)
    assert practice_calc(25, 8, 1) == (4, 16, 40)
    assert round(pull(25, 4) / (20e-3 * 9.81)) == 10  # grains of rice, 20 mg each


def invalid():
    return pull(25, 0)
