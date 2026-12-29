"""Check the short closed walks in Directions.md by exact composition."""
from itertools import product
from fold import CENTER, ORIGIN, PENTAGON, follow
from verify import O, add, cross, require, sub, mirror, rotate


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

    count = 0
    for a, b, c, d in product(range(1, 5), repeat=4):
        if (a-b+c-d) % 5:
            continue
        shift = sub(add(linear(-a, v), linear(-d, v)), add(v, linear(b-a, v)))
        translation((a, b, c, d), shift)
        count += 1
    print(f"PASS. Four two-step walks and {count} four-step walks give nonzero translations.")


if __name__ == "__main__":
    check()
