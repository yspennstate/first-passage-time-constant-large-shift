"""Finite-state check for two-row optimization with symmetric +/-1 marks."""
from fractions import Fraction as F
from itertools import product

for t in (2, 4, 8, 16, 32, 64):
    levels = range(-t, t+1, 2)
    station = F(1, len(levels))
    mass = {x: F(0) for x in levels}
    growth = 0
    for old, (u, v) in product(levels, product((-1, 1), repeat=2)):
        first, second = old+u, v
        next_first = max(first, second-t)
        next_second = max(second, first-t)
        mass[next_first-next_second] += station/4
        growth += station*F(next_first+next_second-old, 8)
    assert all(x == station for x in mass.values())
    assert growth == F(1, 2*(t+1))
    print(t, growth, 't times growth', float(t*growth))
