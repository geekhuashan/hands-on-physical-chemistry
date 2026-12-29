"""EP004. Short internal equilibration of tea and an inner wall.

Temperatures are in Celsius. Temperature differences in K and degrees Celsius
have the same magnitude. Capacities in J/K, energies in J, mass in g.
An energy fraction is a position along the transfer, not a clock.
"""
from dataclasses import dataclass
from math import isfinite
from typing import NamedTuple


class State(NamedTuple):
    tea: float
    liner: float
    to_liner: float


@dataclass(frozen=True)
class Flask:
    liner: float
    tea: float = 70.0
    mass: float = 200.0
    capacity: float = 60.0
    specific_heat: float = 4.2

    def __post_init__(self):
        if not all(isfinite(v) for v in (self.tea, self.liner, self.mass, self.capacity,
                                          self.specific_heat)):
            raise ValueError("参数必须有限")
        if self.mass <= 0 or self.capacity <= 0 or self.specific_heat <= 0:
            raise ValueError("真实模型中的质量、热容和比热容都需要大于零")

    @property
    def tea_capacity(self):
        return self.mass * self.specific_heat

    @property
    def total(self):
        return self.tea_capacity + self.capacity

    @property
    def drop(self):
        """Positive for cooling. A hotter liner produces a negative drop."""
        return (self.tea - self.liner) * self.capacity / self.total

    @property
    def common(self):
        return self.tea - self.drop

    @property
    def heat(self):
        """Signed energy entering the wall, positive when the wall gains heat."""
        return self.tea_capacity * self.drop

    def at(self, fraction):
        if not isfinite(fraction) or not 0 <= fraction <= 1:
            raise ValueError("换热进度应在零到一之间")
        if fraction == 1:
            return State(self.common, self.common, self.heat)
        q = fraction * self.heat
        return State(self.tea - q / self.tea_capacity, self.liner + q / self.capacity, q)


COLD, WARM, EVEN, HOT = (Flask(x) for x in (25, 55, 70, 85))
CASES = (COLD, WARM, EVEN, HOT)
PREHEAT = COLD.capacity * (WARM.liner - COLD.liner)
GAIN = WARM.common - COLD.common


def thin(capacity):
    """Keep all other properties of case A. Zero stands for a one-sided limit."""
    if not isfinite(capacity) or capacity < 0:
        raise ValueError("热容不能为负数")
    return COLD.tea if capacity == 0 else Flask(COLD.liner, capacity=capacity).common
