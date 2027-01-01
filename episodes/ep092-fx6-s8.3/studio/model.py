"""Resistance, conductivity and what each ion contributes, EP092 (§8.3, 6th ed. vol. 2, pp. 16-31)."""
TAP, PURE = .05, 5.5e-6
LIMIT = {'HCl': .042595, 'NaAc': .0091, 'NaCl': .012639, 'HAc': .03907}
ION = {'H': 349.65, 'Na': 50.08, 'Cl': 76.31, 'OH': 198.0, 'Ac': 40.9}


def resistance(gap_cm, area_cm2, conductivity=TAP):
    """Ohms between two plates."""
    if gap_cm < 0 or area_cm2 <= 0 or conductivity <= 0:
        raise ValueError("Gap, area or conductivity outside the range")
    return (gap_cm / 100) / (area_cm2 * 1e-4) / conductivity


def conductivity(ohms, gap_cm, area_cm2):
    return (gap_cm / 100) / (area_cm2 * 1e-4) / ohms


def acetic_limit():
    return LIMIT['HCl'] + LIMIT['NaAc'] - LIMIT['NaCl']


def split_share(constant=13.7, ohms=655., amount=15.81):
    """Degree of dissociation in example 8.8."""
    return constant / ohms / amount / ((ION['H'] + ION['Ac']) * 1e-4)


def titration(x):
    """Relative conductance of HCl with x parts of NaOH added, volume change ignored."""
    return ION['Cl'] + ION['Na'] * x + (ION['H'] * (1 - x) if x < 1 else ION['OH'] * (x - 1))


def practice_calc(gap_cm, area_cm2):
    return round(resistance(gap_cm, area_cm2), 4)


def verify():
    assert practice_calc(1, 1) == 2000 and practice_calc(2, 1) == 4000 and practice_calc(2, 2) == 2000
    assert abs(acetic_limit() - LIMIT['HAc']) < 2e-5
    assert .033 < split_share() < .035
    assert round(ION['H'] / ION['Na']) == 7
    assert 9000 < TAP / PURE < 10000
    assert min((titration(k / 20), k) for k in range(41))[1] == 20


def invalid():
    return resistance(1, 0)
