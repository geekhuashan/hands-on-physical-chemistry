"""Rate equations for EP111 (§11.3, 6th ed. vol. 2, pp. 174-177)."""


def speed_up(h2, x2, a, b):
    """Factor by which the rate grows when both amounts are multiplied."""
    if min(h2, x2) <= 0:
        raise ValueError("Amounts must be positive")
    return h2 ** a * x2 ** b


def bromine(h2, br2, hbr, k=1., kk=.1):
    """r = k[H2][Br2]^(1/2) / (1 + k'[HBr]/[Br2]) (eq. 11.11)."""
    return k * h2 * br2 ** .5 / (1 + kk * hbr / br2)


def pairs(a, b):
    return a * b


def practice_calc(h2, x2, a, b):
    """Times faster."""
    return round(speed_up(h2, x2, a, b), 4)


def verify():
    assert practice_calc(1, 2, 1, .5) == 1.4142
    assert practice_calc(2, 1, 1, .5) == 2 and practice_calc(1, 4, 1, .5) == 2
    assert pairs(3, 4) == 12 and pairs(6, 4) == 24
    assert 1 + 1.5 == 2.5
    assert bromine(1, 1, 5) < bromine(1, 1, 0)


def invalid():
    return speed_up(0, 1, 1, .5)
