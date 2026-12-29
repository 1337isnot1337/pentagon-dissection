"""Count cuts and turn angles using the strip argument in Strips.md."""
from argparse import ArgumentParser
from collections import Counter
from functools import cache

from normals import lower, turns


@cache
def phi(q):
    n, f = q, q
    i = 2
    while i*i <= n:
        if n % i == 0:
            f -= f//i
            while n % i == 0:
                n //= i
        i += 1
    return f if n == 1 else f-f//n


def doubled(q):
    """Normal indices that must each occur on at least two parallel lines."""
    if q < 5 or q % 5 or q % 2 == 0:
        raise ValueError("expected an odd order divisible by five")
    m = q//2
    return range(m-phi(q)//2+1, m+phi(q)//2+1)


def bound(q):
    before = lower(q)
    if before is None:
        return None
    return before+len(doubled(q)) if q % 2 else before


def candidates(budget):
    return [(p, q) for p, q in turns(budget) if bound(q) <= budget]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("budget", type=int)
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()
    if args.budget < 0:
        parser.error("expected a nonnegative cut budget")
    result = candidates(args.budget)
    counts = Counter(q for p, q in result)
    odd = sum(n for q, n in counts.items() if q % 2)
    print(f"Up to {args.budget} cuts, {len(result)} angles "
          f"({odd} odd order and {len(result)-odd} even order).")
    print("Odd orders:", *sorted(q for q in counts if q % 2))
    if args.list:
        for p, q in result:
            print(f"{p}/{q}  at least {bound(q)} cuts")


if __name__ == "__main__":
    main()
