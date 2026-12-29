"""Test the direction labels without a solver."""
from gaps import between, junctions
from nib import candidates, direction, mirror
from rays import R, cross, sign, status, sub, turn
from verify import require


def main():
    points = junctions()
    found = {}
    count = 0
    preimages = set()
    for x in points:
        for k in range(20):
            u = x, k
            require(mirror(mirror(u)) == u, "mirror index")
            require(set(candidates(u)) == set(candidates(mirror(u))), "preimage sets")
            for v in candidates(u):
                preimages.add(v[0])
                for p in (v, R(v)):
                    require(all(status((p[0], j)) == 3 for j in range(20)),
                            "incomplete sector at a boundary")
        for q in points:
            v = sub(x, q)
            for k in range(0, 10, 2):
                if not between(v, k):
                    continue
                tag = direction(v, k)
                rep = turn(v, -3*(k//2))
                require(sign(cross(rep, found.setdefault(tag, rep))) == 0, "false match")
                for j in range(5):
                    w = turn(v, j)
                    d = (k+4*j) % 10
                    require(direction(w, d) == direction(sub(q, x), k) == tag,
                            "changed label after turning or reversing")
                count += 1
    rays = list(found.values())
    for j, v in enumerate(rays):
        require(all(sign(cross(v, w)) for w in rays[:j]), "split label")
    print(f"PASS {count} tests, {len(found)} labels, {len(preimages)} preimage points.")


if __name__ == "__main__":
    main()
