"""Independent checks of the moving coordinates and small graph census."""
from unittest import TestCase, main
from test_support144 import (ONE,O,T,K,F,TWO,h,u,C,s2,add,sub,scale,
                             real,rotate,mirror,turn,invert,center)
from test_nine import delta
import switch144 as s
import axial


def z(v):
    return K(v[0])/K(10)+K(v[1])*T/K(10)


def tangent(p,j):
    return (real(rotate(sub(p,C),-j))+h*scale_a+real(C))/delta


def pos(t,j,k):
    return add(C,rotate(add((t*delta-h*scale_a-real(C),O),
                   scale(((K(3)-F)*k-ONE)/TWO,u)),j))


scale_a=K(6)


class Switches(TestCase):
    def test_labels(self):
        phi2=F*F
        for t in (O,ONE,F):
            J=pos(t,2,O)
            H=pos(t+T,-2,O)
            E=pos(t+T/TWO,0,phi2)
            P=pos(t+T/TWO,1,phi2)
            Q=pos(t+T/TWO,-1,phi2)
            x=-h*scale_a+delta*t
            self.assertEqual(invert(J),(x,O))
            self.assertEqual(turn(H),(x+delta*T,O))
            self.assertEqual(turn(mirror(J)),E)
            self.assertEqual(invert(mirror(H)),E)
            self.assertEqual(invert(mirror(J)),P)
            self.assertEqual(turn(mirror(H)),Q)
            self.assertEqual(turn(Q),P)
            self.assertEqual(mirror(turn(mirror(P))),pos(t+ONE+T/TWO,-1,phi2))
            self.assertEqual(rotate(J,-2),sub((x,O),u))
            self.assertEqual(E,add((x+s2,O),scale(ONE+h,u)))
            self.assertEqual(rotate(P,-1),add((x+delta/TWO,O),scale(phi2/TWO,u)))
            self.assertEqual(rotate(Q,1),add((x,O),scale(F,u)))
        self.assertEqual(s2+(ONE+h)*s2/h,delta)
        self.assertEqual(phi2/TWO*s2/h,delta/TWO)
        self.assertGreater(K(22)-K(26)/(TWO*delta),K(9)+T)

    def test_intersections(self):
        W=(60,60)
        a,b=s.contacts(W)
        self.assertEqual(z(a),tangent((-h,O),0))
        self.assertEqual(z(b),tangent((ONE,O),0))
        self.assertEqual(z(a),tangent((-h,O),1)-T/TWO)
        self.assertEqual(z(a),tangent((ONE,O),2))
        self.assertEqual(z(a)+ONE,tangent((-h,O),-2)-T)
        self.assertEqual(z(a)+ONE,tangent((ONE,O),-1)-T/TWO)
        for _,g in s.candidates(14):
            for kind,x,y in g:
                j=[0,2,1][kind]
                t=z(s.sidepos(W,(kind,x,y)))
                p=(-h*scale_a+delta*t,O)
                level=(-h*scale_a-real(C)-real(rotate(sub(p,C),-j)))/s2
                self.assertEqual(level,K(x)+K(y)*F)

    def test_axial(self):
        self.assertEqual(set(axial.configurations(11)),{
            (9,axial.base),(11,axial.base|{(axial.D,0,1)})})
        # Directed angles of the four upper rays in units of 18 degrees.
        # At -h they come from H-, P+, reflected P-, reflected H+.
        # At  1 they come from reflected J-, reflected Q+, Q-, J+.
        for row in (((-2,1,1),(1,0,1),(1,1,-1),(-2,0,-1)),
                    ((2,1,-1),(-1,0,-1),(-1,1,1),(2,0,1))):
            self.assertEqual([(4*j+10*rev)*sign%20 for j,rev,sign in row],[2,4,6,8])

    def test_full(self):
        _,counts=s.check()
        self.assertEqual(counts,[1,18])


if __name__=='__main__':
    main()
