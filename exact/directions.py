"""Check the short closed walks in Directions.md by exact composition."""
from itertools import product
from fold import CENTER, ORIGIN, PENTAGON, follow
from verify import O, add, cross, require, sub, mirror, rotate
from rays import R, S, U, cross as determinant


def long(k):
    return k in (2, 3)


def walk(steps):
    """Apply each turn followed by reflection to the origin and a ray."""
    ray = (0, 0, 0, 0), 0
    for k in steps:
        for _ in range(k):
            ray = R(ray)
        ray = S(ray)
    return ray


def check():
    domain = (ORIGIN, PENTAGON[0], PENTAGON[1])
    v = sub(CENTER, mirror(CENTER))

    def linear(k, x):
        return rotate(x, 2*k)

    def translation(steps, shift):
        # Apply R^a, then S, and repeat with each subsequent exponent.
        word = "".join("a"*(k-1) + "c" for k in steps)
        require(shift != ORIGIN, "zero displacement")
        for p in domain:
            require(follow(p, word) == add(p, shift), "wrong translation")

    for a in range(1, 5):
        shift = sub(linear(-a, v), v)
        translation((a, a), shift)
        require(cross(shift, rotate(PENTAGON[0], -a)) == O, "unexpected direction")

    count = off = 0
    for a, b, c, d in product(range(1, 5), repeat=4):
        if (a-b+c-d) % 5:
            continue
        shift = sub(add(linear(-a, v), linear(-d, v)), add(v, linear(b-a, v)))
        translation((a, b, c, d), shift)
        t, k = walk((a, b, c, d))
        require(k == 0 and any(t), "wrong four-step motion")
        if all(determinant(t, U[i]) != (0, 0) for i in range(10)):
            require(long(a) != long(c) and long(b) != long(d), "opposite steps")
            off += 1
        count += 1
    require((count, off) == (52, 16), "unexpected four-step counts")
    print(f"PASS. Four two-step walks and {count} four-step walks give nonzero translations.")
    print(f"PASS. All {off} off-grid four-step translations have opposite step types.")

    zero = 0
    for steps in product(range(1, 5), repeat=6):
        t, k = walk(steps)
        if k or any(t):
            continue
        types = tuple(map(long, steps))
        require(any(types) and types[:3] == types[3:], "unexpected six-cycle")
        zero += 1
    require(zero == 12, "unexpected six-step count")
    print(f"PASS. All {zero} six-step identities have an opposite pair of long steps.")


if __name__ == "__main__":
    check()
