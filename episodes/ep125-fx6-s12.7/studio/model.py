"""One photon at a time for EP125 (§12.7, 6th ed. vol. 2, pp. 287-300)."""


def energy(wavelength_nm):
    """Energy of one photon in eV."""
    if wavelength_nm <= 0:
        raise ValueError("Wavelength must be positive")
    return 1239.84 / wavelength_nm


def changed(wavelength_nm, step_ev, absorbed, quantum_yield=.01):
    """Molecules changed; photons below the step do nothing however many there are."""
    if absorbed < 0 or step_ev <= 0:
        raise ValueError("Need a positive step and a non-negative number of photons")
    return absorbed * quantum_yield if energy(wavelength_nm) >= step_ev else 0.


def practice_calc(wavelength_nm, step_ev, absorbed):
    """Energy of one photon (eV), 1 if it clears the step, molecules changed."""
    e = energy(wavelength_nm)
    return round(e, 2), int(e >= step_ev), round(changed(wavelength_nm, step_ev, absorbed), 2)


def verify():
    assert practice_calc(650, 2.4, 10000) == (1.91, 0, 0)
    assert practice_calc(450, 2.4, 10000) == (2.76, 1, 100)
    assert round(energy(300), 1) == 4.1


def invalid():
    return energy(0)
