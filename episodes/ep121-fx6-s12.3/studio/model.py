"""Lindemann scheme for EP121 (§12.3, 6th ed. vol. 2, pp. 267-270)."""


def share(x):
    """Rate per molecule over its high-pressure limit; x = k-1[A]/k2 grows with pressure."""
    if x <= 0:
        raise ValueError("The ratio must be positive")
    return x / (1 + x)


def gain(x, times):
    """How many times faster each molecule falls apart when gas is added."""
    if times < 1:
        raise ValueError("Gas is added, not removed")
    return share(x * times) / share(x)


def practice_calc(x, times):
    """Share before, share after, factor."""
    return round(share(x), 4), round(share(x * times), 4), round(gain(x, times), 4)


def verify():
    assert practice_calc(10, 2) == (.9091, .9524, 1.0476)
    assert practice_calc(.1, 2) == (.0909, .1667, 1.8333)
    assert share(1) == .5
    assert round(603 - 273.15) == 330


def invalid():
    return share(-1)
