"""Exact finite-graph comparison against the directed-toll model."""
from heapq import heappop, heappush
from itertools import product
from random import Random


def key(x, y):
    return (x, y) if x < y else (y, x)


def nearest(x, shape):
    for i in range(len(shape)):
        for v in (x[i]-1, x[i]+1):
            if 0 <= v < shape[i]:
                yield x[:i]+(v,)+x[i+1:]


def dijkstra(start, end, shape, weights):
    heap, best = [(0, start)], {start: 0}
    while heap:
        dist, x = heappop(heap)
        if best[x] != dist:
            continue
        if x == end:
            return dist
        for y in nearest(x, shape):
            new = dist+weights[key(x, y)]
            if new < best.get(y, 10**15):
                best[y] = new
                heappush(heap, (new, y))


def directed(start, end, shape, weights, toll):
    rows = list(product(*(range(v) for v in shape[1:])))
    costs = {start[1:]: 0}
    for k in range(start[0], end[0]):
        update = {}
        for y in rows:
            best = min(c+toll*sum(abs(a-b) for a, b in zip(z, y)) for z, c in costs.items())
            update[y] = best+weights[key((k,)+y, (k+1,)+y)]
        costs = update
    return min(c+toll*sum(abs(a-b) for a, b in zip(end[1:], y)) for y, c in costs.items())


def main():
    for d in (2, 3):
        strict_low = strict_high = samples = 0
        for shift, seed in product((2, 5, 17), range(60)):
            rng = Random(70000*d+seed)
            shape = (13,)+(4,)*(d-1)
            start, end = (2,)+(1,)*(d-1), (10,)+(1,)*(d-1)
            weights = {}
            for x in product(*(range(v) for v in shape)):
                for y in nearest(x, shape):
                    if x < y:
                        weights[x, y] = shift + rng.choice((-1, -1, -1, 2, 5))
            actual = dijkstra(start, end, shape, weights)
            lower = directed(start, end, shape, weights, shift-1)
            upper = directed(start, end, shape, weights, shift+5)
            assert lower <= actual <= upper
            strict_low += lower < actual
            strict_high += actual < upper
            samples += 1
        print(d, samples, 'strict lower', strict_low, 'strict upper', strict_high)


if __name__ == '__main__':
    main()
