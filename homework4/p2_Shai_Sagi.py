"""Problem 2: functional programming with generators."""

from functools import reduce
from itertools import filterfalse, islice

from p1_Shai_Sagi import rnd_gen


def gen_rndtup(m):
    """Generate random tuples (a, b) with 0 <= a <= b < m, forever."""
    gen = rnd_gen(1, -1)
    while True:
        a, b = next(gen) % m, next(gen) % m
        yield (min(a, b), max(a, b))


def main():
    # b) first 8 tuples from gen_rndtup(10) with a + b >= 6
    big = filterfalse(lambda t: t[0] + t[1] < 6, gen_rndtup(10))
    print("b)", list(islice(big, 8)))

    # c) first 8 tuples with 0 <= a <= b <= 100
    print("c)")
    pairs = ((x % 101, y % 101) for x, y in zip(rnd_gen(1, -1), rnd_gen(2, -1)))
    ordered = (p for p in pairs if p[0] <= p[1])
    for _, p in zip(range(8), ordered):
        print("  ", p)

    # d) first 10 numbers from 0 to 100 that are divisible by 13
    nums = map(lambda x: x % 101, rnd_gen(1, -1))
    print("d)", list(islice(filter(lambda x: x % 13 == 0, nums), 10)))

    # e) component-wise sum of the first 10 tuples with a + b >= 5
    tups = islice(filter(lambda t: t[0] + t[1] >= 5, gen_rndtup(10)), 10)
    print("e)", reduce(lambda s, t: tuple(map(lambda u, v: u + v, s, t)), tups))


if __name__ == "__main__":
    main()
