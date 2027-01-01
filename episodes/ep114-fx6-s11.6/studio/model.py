"""Detailed balance for EP114 (§11.6, 6th ed. vol. 2, pp. 205-206)."""


def balance(go, back, total):
    """Amounts of A and B at equilibrium, and the flux each way."""
    if back <= 0 or go < 0:
        raise ValueError("Rate constants must be positive")
    a = total * back / (go + back)
    return a, total - a, go * a


def loop_flux(rates, amounts):
    """Net flow through each of the three doors A-B, B-C, C-A."""
    (ab, ba), (bc, cb), (ca, ac) = rates
    a, b, c = amounts
    return ab * a - ba * b, bc * b - cb * c, ca * c - ac * a


def overall(steps, used):
    """Sum of species changes for the steps used (bromine scheme)."""
    total = {}
    for i in used:
        for k, v in steps[i].items():
            total[k] = total.get(k, 0) + v
    return {k: v for k, v in total.items() if v}


BROMINE = {1: {'Br2': -1, 'Br': 2}, 2: {'Br': -1, 'H2': -1, 'HBr': 1, 'H': 1}, 3: {'H': -1, 'Br2': -1, 'HBr': 1, 'Br': 1},
           4: {'H': -1, 'HBr': -1, 'H2': 1, 'Br': 1}, 5: {'Br': -2, 'Br2': 1}}


def practice_calc(go, back, total):
    """Amount of A, amount of B."""
    a, b, _ = balance(go, back, total)
    return round(a, 3), round(b, 3)


def verify():
    a, b, flux = balance(.02, .01, 300)
    assert abs(a - 100) < 1e-9 and abs(b - 200) < 1e-9 and abs(flux - 2) < 1e-9
    assert overall(BROMINE, (2, 3)) == {'H2': -1, 'Br2': -1, 'HBr': 2}
    assert overall(BROMINE, (1, 2, 3, 4, 5)) == BROMINE[3]


def invalid():
    return balance(.02, 0, 300)
