"""Closing speed and collision energy for EP122 (§12.4, 6th ed. vol. 2, pp. 270-276)."""
from math import cos, radians, sqrt


def closing_speed(a, b, degrees):
    """Relative speed of two beams whose directions of flight differ by an angle."""
    if a < 0 or b < 0 or not 0 <= degrees <= 180:
        raise ValueError("Need non-negative speeds and an angle from 0 to 180 degrees")
    return sqrt(max(0., a * a + b * b - 2 * a * b * cos(radians(degrees))))


def relative_energy(a, b, degrees):
    """Collision energy in units of half the reduced mass."""
    return closing_speed(a, b, degrees) ** 2


def practice_calc(a, b, degrees):
    """Closing speed, its square, ratio to a collision from behind."""
    u = closing_speed(a, b, degrees)
    behind = abs(a - b)
    return round(u, 3), round(u * u, 3), round((u / behind) ** 2, 3) if behind else 0


def verify():
    assert practice_calc(3, 2, 0) == (1, 1, 1)
    assert practice_calc(3, 2, 180) == (5, 25, 25)
    assert round(relative_energy(3, 2, 90)) == 13


def invalid():
    return closing_speed(-1, 2, 0)
