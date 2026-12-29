"""Bounds for four orientation-preserving placements in Moments.md."""
from argparse import ArgumentParser
from math import lcm


def bounds(cuts):
    if cuts < 1:
        raise ValueError("need a positive cut budget")
    # Moment classes need two supports. A nonzero signed-length class
    # needs at least five. Both counts include exterior sides.
    moment = (cuts+5-3)//2
    length = (cuts+5)//5
    # Repetition forces full support on the group of tenth powers.
    # For a proper expansion, if the limit on |AS| is n, then
    # K=|S| <= n-d+1 and the cycle graph has at most n-1 edges.
    # The product bound below also allows the case m<=n.
    def order(d, n):
        r = d-1
        return max(n, (2*(n-1))**r//(d*r**r))
    return [1, moment, moment, order(4, length)]


def split_ok(turns):
    """Reject a two-two split at the highest power of two.

    Entries are rational turns, including the identity placement.
    """
    if len(turns) != 4 or turns[0] != 0:
        raise ValueError("need four turns starting with zero")
    q = lcm(*(a.denominator for a in turns))
    return q % 2 != 0 or sum(int(q*a) % 2 for a in turns) != 2


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("budget", type=int)
    args = parser.parse_args()
    if args.budget < 1:
        parser.error("need a positive cut budget")
    rows = bounds(args.budget)
    print("Distinct tenth powers, maximum order after taking tenth powers")
    for d, limit in enumerate(rows, 1):
        print(d, limit)
    print("Upper bound on the common rotation order:", 10*max(rows))


if __name__ == "__main__":
    main()
