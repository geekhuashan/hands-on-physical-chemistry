"""Chain reactions for EP117 (§11.9, 6th ed. vol. 2, pp. 217-223)."""


def carriers(branch, loss, rounds):
    """Radicals after some rounds when each makes `branch` new ones and a fraction is lost."""
    if branch < 0 or not 0 <= loss <= 1 or rounds < 0:
        raise ValueError("Need a non-negative branching number and a loss between 0 and 1")
    return (branch * (1 - loss)) ** rounds


def chain_barrier(start, pass_on, end=0):
    """Apparent activation energy of H2 + Cl2 by the chain, E2 + (E1 - E4)/2."""
    return pass_on + (start - end) / 2


def direct_barrier(bond_1, bond_2):
    """The 30 % rule for swapping two bonds in one step."""
    return .3 * (bond_1 + bond_2)


def practice_calc(branch, loss, rounds):
    """Net factor per round, radicals left."""
    return round(branch * (1 - loss), 4), float(f"{carriers(branch, loss, rounds):.5g}")


def verify():
    assert carriers(2, 0, 30) == 1073741824
    assert carriers(2, .5, 30) == 1
    assert chain_barrier(242, 24) == 145
    assert round(direct_barrier(436, 242)) == 203


def invalid():
    return carriers(2, 2, 3)
