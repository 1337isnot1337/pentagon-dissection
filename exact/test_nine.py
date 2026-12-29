"""Cross-check the axial support transport and mirror switch table."""
from unittest import TestCase, main

from nine import ROWS, verify
from test_support144 import (ONE, O, T, K, F, TWO, h, u, C, s2, add, sub, U, rotate,
                             mirror, scale, real, center, invert, turn, D, V, H)


delta = F - ONE/TWO
axial = [(j,k) for j in (-2,2) for k in (O,F*F)]
axial += [(j,k) for j in (-1,1) for k in (-F,F*F)]


def tangent(p,j):
    return real(rotate(sub(p,C),-j))/delta


def number(pair):
    return K(sum(pair))+T*K(pair[1])


class Nine(TestCase):
    def test_shifts(self):
        for j,k in axial:
            x = add(C,rotate(add(U,scale(((K(3)-F)*k-ONE)/TWO,u)),j))
            self.assertEqual(center(x,j),k)
            self.assertEqual(tangent(turn(x),j+2), tangent(x,j))
            self.assertEqual(tangent(mirror(x),-j)-tangent(x,j),
                             [O,ONE,T,-T,-ONE][j]/TWO)
            self.assertEqual(sum(center((t,O),j)==k for t in (-h,ONE)),1)
        self.assertEqual(ONE+h,F*delta)
        self.assertEqual(real(rotate(invert(invert(U)),-1)),ONE+T*s2)

    def test_table(self):
        for A,t,x,labels in ROWS:
            a,b,c=(number(v)/TWO for v in (A,t,x))
            self.assertEqual(c,-h*a+delta*b)
            self.assertNotIn(c,(-h,ONE))
            for kind,i,j in labels:
                n={D:0,V:1,H:2}[kind]
                label=(-h*a-real(C)-real(rotate(sub((c,O),C),-n)))/s2
                self.assertEqual(label,number((i,j)))

    def test_census(self):
        verify()


if __name__ == '__main__':
    main()
