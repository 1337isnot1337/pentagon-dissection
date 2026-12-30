"""Check the 33-run side bound for the ten-direction drawing.

Assume there is no axis cut of nonzero label. Run after returns.py and
grow.py. No SAT solver or knowledge of an actual drawing is needed.
"""

from collections import Counter
from pathlib import Path
import sys

from gaps import ordered_gaps
from hints import replay
from rays import S, orbit
from returns import insertions, side_sample
from verify import require


def instance():
    six = side_sample(6)[0].sites
    seven = side_sample(7)[0].sites
    p = side_sample(8)[0]
    p.build(orbit(p.sites, 1))
    require(set(six) <= set(seven) <= set(p.sites), "missing earlier sample")
    require(set(map(S, p.sites)) == set(p.sites), "missing mirror")

    # Depth seven already forces 32 runs, so inserting the other rays
    # anywhere in the order cannot create a new run if 32 cuts suffice.
    ordered_gaps(p, seven)
    full = p.sites

    # Use the existing ray variables on the smaller sample. Depth six
    # forces 29 runs, so the next sample can add at most three.
    p.sites = seven
    extra = insertions(p, six)
    score, factor = p.weights()
    require(factor == 1, "unexpected scale")
    total = Counter(score)
    total.update(extra)
    p.limit(extra, 3)
    p.limit(total, 32)
    p.sites = full
    require((len(six), len(seven), len(full)) == (5380, 6776, 10516),
            "unexpected sample sizes")
    require((len(p.names), len(p.clauses)) == (56852, 346560),
            "unexpected formula size")
    return p


def main():
    require(sys.argv[1:] in ([], ["--cnf"]), "usage: side33.py [--cnf]")
    p = instance()
    if sys.argv[1:]:
        print("p cnf", len(p.names), len(p.clauses))
        for clause in p.clauses:
            print(*clause, 0)
        return
    path = Path(__file__).resolve().parent / "Proofs" / "side33.lrat.gz"
    steps = replay(p, path)
    require(steps == 71713, "unexpected proof length")
    print(f"PASS side33 with {len(p.sites)} rays, {len(p.clauses)} clauses and {steps} steps.")


if __name__ == "__main__":
    main()
