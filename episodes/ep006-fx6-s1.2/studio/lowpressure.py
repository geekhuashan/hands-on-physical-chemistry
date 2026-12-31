"""First-order low-pressure comparison, not measured properties.

Use kPa and L. Constants are converted from textbook table 1.3.
Both comparisons use the same scale for the low-pressure limit.
"""
import math

R = 8.31446261815324
PARAMETERS = {"CO₂": (361.0, .0429), "N₂": (135.2, .0387), "H₂": (24.20, .0265)}
TEMPERATURES = (333, 410, 530)


def low(gas, temperature, pressure):
    if not (math.isfinite(temperature) and temperature > 0 and 0 <= pressure <= 500):
        raise ValueError("只在示意图的低压范围内使用")
    a, b = PARAMETERS[gas]
    return R + (b - a / (R * temperature)) * pressure / temperature


def fit(data):
    """Ordinary least squares with an intercept."""
    mx = sum(x for x, _ in data)/len(data)
    my = sum(y for _, y in data)/len(data)
    slope = sum((x-mx)*(y-my) for x, y in data)/sum((x-mx)**2 for x, _ in data)
    return my-slope*mx, slope
