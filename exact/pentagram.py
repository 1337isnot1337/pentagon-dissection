"""Apply the two 144-degree plank bounds to the earlier center list."""
from argparse import ArgumentParser

from centers import rows


def positive(x, y):
    """Is x + y*phi positive? Only integers are needed."""
    u = 2*x + y
    if not y:
        return u > 0
    if y > 0:
        return u >= 0 or u*u < 5*y*y
    return u > 0 and u*u > 5*y*y


def ordinary(A, B, M):
    n = (M-2)//2
    return not positive(A-1+5*n, B-5*n)


def star(A, B, M):
    n = (M-2)//2
    # 2*a' = 2*(A+B) - 2*B*phi. Test both ends of the interval.
    return (not positive(2*A+2*B-4-4*n, -2*B-9-4*n)
            and not positive(-2*A-2*B-6-4*n, 2*B-7-4*n))


def counts(M):
    total = physical = conjugate = both = 0
    for B, low, high in rows(M):
        for A in range(low, high+1, 2):
            a = ordinary(A, B, M)
            b = star(A, B, M)
            total += 1
            physical += a
            conjugate += b
            both += a and b
    return total, physical, conjugate, both


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('cuts', nargs='*', type=int, default=[52, 167])
    print('cuts   earlier   ordinary   star   both')
    for m in parser.parse_args().cuts:
        print(m, *counts(m))
