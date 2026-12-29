#!/usr/bin/env python3
"""Enumerate the turn angles allowed by the directional length test in Normals.md.

Fractions p/q denote turns of 2 pi p/q. Inverse turns are identified.
The default includes the 144-degree corner bound.
This is a necessary test. It does not assert a tiling for each surviving angle.
"""
from argparse import ArgumentParser
from math import gcd


def lower(q):
    if q <= 0 or q % 5 or q % 4 == 2:
        return None
    # The normal orbit forces all but the five exterior directions.
    # For odd q the mirror contributes one further cut.
    return q-4 if q % 2 else q//2-5


def turns(budget, *, corners=True):
    for q in range(5, 2*(budget+5)+1, 5):
        cost = lower(q)
        if cost is None or cost > budget:
            continue
        last = 2*q//5 if corners else q//2
        for p in range(1, last+1):
            if gcd(p, q) == 1:
                yield p, q


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("budget", type=int)
    parser.add_argument("--list", action="store_true", help="print all reduced fractions")
    parser.add_argument("--orders-only", action="store_true", help="omit the corner restriction")
    args = parser.parse_args()
    if args.budget < 0:
        parser.error("expected a nonnegative budget")
    orders = set()
    counts = [0, 0]
    for p, q in turns(args.budget, corners=not args.orders_only):
        if args.list:
            print(f"{p}/{q}")
        counts[q % 2] += 1
        orders.add(q)
    if not args.list:
        print(f"At most {args.budget} cuts, up to inversion")
        print(f"{len(orders)} orders, {sum(counts)} turns ({counts[1]} odd order,"
              f" {counts[0]} even order).")
        print("Orders", *sorted(orders))


if __name__ == "__main__":
    main()
