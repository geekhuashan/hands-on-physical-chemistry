"""Temperature and rate for EP115 (§11.7, 6th ed. vol. 2, pp. 206-213)."""
from math import exp, sqrt
R = 8.314462618


def ratio(ea, cold, hot):
    """k(hot)/k(cold), ea in kJ/mol, temperatures in kelvin."""
    if min(cold, hot) <= 0:
        raise ValueError("Temperature must be above absolute zero")
    return exp(ea * 1000 / R * (1 / cold - 1 / hot))


def vant_hoff(minutes, drop, factor=2):
    """Minutes needed after cooling by `drop` degrees."""
    return minutes * factor ** (drop / 10)


def speed_gain(cold, hot):
    """Relative gain of the mean molecular speed."""
    return sqrt(hot / cold) - 1


def shelf(days, ea, celsius, start=8.):
    """Days to lose the same share at another temperature."""
    return days * ratio(ea, celsius + 273.15, start + 273.15)


def practice_calc(days, ea, celsius):
    """Days at the new temperature, days gained."""
    d = shelf(days, ea, celsius)
    return round(d, 3), round(d - days, 3)


def verify():
    assert round(vant_hoff(10, 100) / 1440, 1) == 7.1
    assert speed_gain(293.15, 303.15) < .02
    assert abs(ratio(51, 293.15, 303.15) - 2) < .02
    assert round(shelf(5, 80, 4), 1) == 8.2 and round(shelf(5, 80, 6), 1) == 6.4
    assert abs(shelf(5, 80, 2.4) - 10) < .1


def invalid():
    return ratio(80, 0, 300)
