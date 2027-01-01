"""Escape from a solvent cage and diffusion control for EP123 (§12.5, 6th ed. vol. 2, pp. 276-283)."""


def escape(out, back):
    """Share of fresh pairs that leave the cage."""
    if out <= 0 or back < 0:
        raise ValueError("Need out > 0 and back >= 0")
    return out / (out + back)


def diffusion(viscosity, kelvin=298.15):
    """Diffusion-controlled rate constant 8RT/3eta in dm3/mol/s (Eq. 12.75)."""
    return 8 * 8.314 * kelvin / (3 * viscosity) * 1000


def practice_calc(out, back):
    """Pairs out of 100 that escape, pairs that rejoin, mean time in the cage (ns)."""
    share = escape(out, back)
    return round(100 * share, 1), round(100 * (1 - share), 1), round(1 / (out + back), 4)


def verify():
    assert practice_calc(2, 3)[:2] == (40, 60)
    assert practice_calc(1, 3) == (25, 75, .25)
    assert 7e9 < diffusion(.89e-3) < 8e9
    assert 1e4 < diffusion(.89e-3) / diffusion(10) < 1.2e4


def invalid():
    return escape(0, 3)
