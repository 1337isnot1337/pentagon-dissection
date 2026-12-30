"""Reproduce the common-mirror turn counts in Odd.md."""
from argparse import ArgumentParser
from collections import Counter

from normals import turns
from strips import phi


def cost(p, q):
    """Apply to a reduced fraction returned by normals.turns."""
    if q == 5:
        return 19 if p == 1 else 28
    if q % 2:
        return q + phi(q) + 2
    return max(19, q//2 + 1)


def surviving(budget):
    return [(p, q) for p, q in turns(budget) if cost(p, q) <= budget]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("budget", type=int)
    parser.add_argument("--list", action="store_true", help="include every remaining turn")
    args = parser.parse_args()
    if args.budget < 0:
        parser.error("expected a nonnegative cut budget")
    pairs = surviving(args.budget)
    by_order = Counter(q for p, q in pairs)
    odd = sum(n for q, n in by_order.items() if q % 2)
    print(f"Up to {args.budget} cuts, {len(pairs)} angles "
          f"({odd} odd order and {len(pairs)-odd} even order).")
    print("Odd orders:", *sorted(q for q in by_order if q % 2))
    print("Even orders:", *sorted(q for q in by_order if q % 2 == 0))
    if args.list:
        for p, q in pairs:
            print(f"{p}/{q}  {cost(p, q)}")


if __name__ == "__main__":
    main()
