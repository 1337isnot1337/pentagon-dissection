"""Cross-check the support graph directly in the geometric coordinates."""
from unittest import TestCase, main

from support144 import D, H, V, neighbors, candidates
from verify import ONE, O, T, K, add, sub, rotate, mirror


F = ONE+T
TWO = K(2)
h = F/TWO
a = K(2)
U = ONE, O


def scale(k,p):
    return tuple(x*k for x in p)


def real(p):
    return p[0]+T*p[1]/TWO


C = scale(ONE/TWO,add(U,rotate(U,2)))
u = sub(C,mirror(C))
s2 = ONE-h*h
ext = [O,T,O,-ONE,-ONE]
mid = [O,ONE,TWO,F,T*T]


def turn(p):
    return rotate(sub(p,u),2)


def invert(p):
    return add(rotate(p,-2),u)


def side(p,j):
    v = rotate(sub(p,C),-j)
    return (-h*a-real(C)-real(v))/s2, ONE+TWO*v[1]*F


def center(p,j):
    v = rotate(sub(p,C),-j)
    return (ONE+TWO*F*v[1])/(K(3)-F)


def inside(p):
    return all(real(rotate(p,j)) >= -h*a for j in range(5))


def key(j,x,y):
    return [(D,x,y),(V,x,y),(H,x,y),(H,x+1,y),(V,x,y+1)][j%5]


class Support(TestCase):
    def test_coordinates(self):
        for j in range(5):
            for eps in (ONE,-ONE):
                w = rotate(add((-a*h,O),scale(a*eps,u)),j)
                self.assertEqual(side(w,j), (ext[j],mid[j]+TWO*a*eps))
            for w in (U, (O,O), rotate(U,1)):
                b,q = side(w,j)
                self.assertEqual(side(turn(w),j+2),(b,q))
                change = [O,F,ONE,-ONE,-F][j]
                base = [O,K(3)-F,TWO+F,TWO+F,K(3)-F][j]
                self.assertEqual(side(mirror(w),-j),(b-change,base-q))
                k = center(w,j)
                self.assertEqual(center(turn(w),j+2),k)
                self.assertEqual(center(mirror(w),-j), [O,ONE,F*F,F*F,ONE][j]-k)

    def test_links(self):
        adjacent = {}
        for x in range(-7,5):
            for y in range(-7,5):
                b = K(x+y)+T*K(y)
                for j in range(5):
                    if b > min(ext[j],ext[j-3]):
                        continue
                    p,q = key(j,x,y),key(j+2,x,y)
                    adjacent.setdefault(p,set()).add(q)
                    adjacent.setdefault(q,set()).add(p)
        for p,group in adjacent.items():
            if max(abs(p[1]),abs(p[2])) <= 4:
                self.assertEqual(neighbors(p), group)
        choices = list(candidates(12))
        self.assertEqual(sorted(n for n,_ in choices),[11,12,12,12,12,12])

    def test_transport(self):
        root = TWO*F-ONE
        c = -ONE-F
        for q in (-F,O,ONE,F):
            offset = add((-h*a-real(C)+s2,O),scale((q-ONE)/TWO,u))
            p = add(C,rotate(offset,1))
            self.assertEqual(side(p,1),(-ONE,q))
            p = invert(mirror(p))
            self.assertEqual(side(p,2),(c,K(3)-F-q))
            p = turn(mirror(p))
            self.assertEqual(side(p,0),(c-ONE,q+root))
            p = add(C,rotate(offset,2))
            self.assertEqual(side(p,2),(-ONE,q))
            p = invert(mirror(p))
            self.assertEqual(side(p,1),(-TWO,TWO+F-q))
            p = invert(mirror(p))
            self.assertEqual(side(p,2),(c-ONE,q-root))
            self.assertEqual(side(invert(p),0),(c-ONE,q-root))
        self.assertEqual(T*T+root,F*F)
        self.assertLess(T/F, ONE/TWO)

    def test_corner(self):
        p = scale(a,rotate(U,2))
        images = turn(p),mirror(turn(mirror(p))),invert(p),mirror(invert(mirror(p)))
        self.assertEqual(list(map(inside,images)), [True,False,False,False])
        self.assertEqual(side(p,-1),( -ONE,T*T-TWO*a))
        self.assertFalse(inside(invert((-h*a,O))))
        self.assertFalse(inside(turn((a,O))))
        end = invert(mirror(invert((a,O))))
        self.assertEqual(end, add((a-s2,O),scale(ONE+h,u)))
        self.assertEqual(center(end,0), F*F)
        self.assertFalse(inside(end))
        self.assertEqual(real(end)-a+s2*(ONE+h)/h, TWO*T*s2)


if __name__ == '__main__':
    main()
