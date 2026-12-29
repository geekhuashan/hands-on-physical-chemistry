"""EP003. Only ambient, start and the first timed reading enter each fit.
Temperatures in degrees Celsius, differences in kelvins, time in minutes.
The separate check is an exercise value, never a claim of real measurement.
"""
from dataclasses import dataclass
from math import exp, isfinite, log


@dataclass(frozen=True)
class Cooling:
    room: float
    start: float
    first: float
    step: float = 5.0

    def __post_init__(self):
        if not all(isfinite(v) for v in (self.room, self.start, self.first, self.step)):
            raise ValueError("温度和时间须为有限数")
        if self.step <= 0 or not self.room < self.first < self.start:
            raise ValueError("请用等时间隔的降温读数，起温大于中间读数，中间读数高于室温")

    @property
    def ratio(self):
        return (self.first - self.room) / (self.start - self.room)

    @property
    def rate(self):
        return -log(self.ratio) / self.step

    def tea(self, minute):
        if not isfinite(minute) or minute < 0:
            raise ValueError("从计时起点往后核对")
        return self.room + (self.start - self.room) * exp(-self.rate * minute)

    def slope(self, minute):
        return -self.rate * (self.tea(minute) - self.room)

    def straight(self, minute):
        if not isfinite(minute) or minute < 0:
            raise ValueError("请输入非负时间")
        return self.start - (self.start-self.first)*minute/self.step

    @property
    def prediction(self):
        return self.room + (self.first - self.room)*self.ratio

    def residuals(self, check):
        """Check minus extrapolation. Signs distinguish low and high forecasts."""
        if not isfinite(check):
            raise ValueError("需单独填写核对读数")
        return check-self.straight(2*self.step), check-self.prediction


A = Cooling(20, 80, 62)
B = Cooling(20, 80, 56)
EXAMPLE = 50.0  # Fixed illustrative holdout, not fitted or labelled as an observation.


def switch(minute, a=A, b=B, *, at=None):
    """Assume no jump on switching and the new effective H/C is transferable."""
    if a.room != b.room:
        raise ValueError("换盖演示需保持室温一致")
    change = a.step if at is None else at
    if not isfinite(change) or change < 0 or not isfinite(minute):
        raise ValueError("换盖时刻须为非负有限数，计时须为有限数")
    if minute <= change:
        return a.tea(minute)
    return a.room + (a.tea(change) - a.room) * exp(-b.rate * (minute-change))
