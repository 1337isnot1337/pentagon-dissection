// Reconstruct four colors from a two-color key. By default the frame is
// the top right quarter of the bounding box. With --window the input
// contains the frame first, then its dark subset. Both are seed tables.
// With --corner, construct the 13-mark key directly from the pentagon.
// No part of the finished template is supplied.
// Build as a C++17 program with the same requirements as construct.cpp.
#define SEED_FUNCTIONS_ONLY
#include "seed.cpp"

Shape box_window() {
  Point top{{DEN}, {}}, shoulder = top.rotate(), foot = top.rotate(2);
  Point M = (foot + foot.mirror()) / K{2};
  Point Y = (M + top) / K{2};
  Point side = Line(Y, Y + dir[5]).intersect(Line(shoulder, foot));
  return shape({top, shoulder, side, Y});
}
// Construct the key on 14 lines. The gap MR splits one line into two marks.
// The two outer rays bound the frame. Each variable names a point in the diagram.
pair<Shape, Shape> corner_key() {
  Point T{{DEN}, {}}, U = T.rotate(), V = U.rotate(), L = V.rotate(), W = L.rotate();
  auto parallel = [](Point a, Point direction) { return Line(a, a + direction); };
  Point A = T / K{2}, C = (T + U) / K{2}, B = (T + C) / K{2}, D = (C + U) / K{2};
  // Four rays from A, then three parallels to UV.
  Line outer(A, B), across(A, C), middle = parallel(A, W), lower = parallel(A, V);
  Line left = parallel(B, V - U), rail = parallel(C, V - U), right = parallel(D, V - U);
  Point E = lower.intersect(Line(U, V)), F = lower.intersect(right);
  Point K0 = lower.intersect(left), M = middle.intersect(left);
  Point G = lower.intersect(rail), N = middle.intersect(rail);
  Point P = G / K{2};
  test(P == pivot && outer.d == indexof(L) && across.d == indexof(U), "unexpected frame");
  // Two oblique lines through K, then the vertical through J.
  Line ck(C, K0), kj = parallel(K0, U - T);
  Point R = ck.intersect(middle), J = kj.intersect(rail);
  Line vertical = parallel(J, T);
  Point Q = vertical.intersect(middle), S = vertical.intersect(ck);
  // One perpendicular, then carry JG horizontally to the right.
  Line qh = parallel(Q, B - A);
  Point H = qh.intersect(lower), I = qh.intersect(kj);
  Point Y = J + (J - G).rotate();
  Point X = parallel(N, U - T).intersect(parallel(Y, V - U));
  test((qh.d + 5) % 10 == kj.d && Line(J, Y).d == 5 && J.y < Y.y, "invalid final lines");
  // Redundant incidences and equalities verify the two drafting methods.
  test(G == (T + V) / K{2} && K0 == A + P.rotate() && H == G - P.rotate(), "wrong frame marks");
  test(Q == A - (H - A).rotate(2) && R == Q + P.rotate(3) && S == Q + P.rotate(4), "wrong triangle");
  test(I == parallel(B, T).intersect(qh) && X == parallel(C, T).intersect(Line(W, U)) &&
           Y == Line(B, N).intersect(Line(J, Y)),
       "wrong quadrilaterals");
  Shape frame = shape({E, A, B, U}), dark;
  for (auto &v : vector<Loop>{{A, B, C}, {K0, A, M}, {Q, R, S}, {E, F, D, U}, {G, H, I, J}, {N, X, Y, J}})
    dark = juxtapose(dark, shape(v));
  test(area2(dark) == area2(clean(dark)), "overlapping marks");
  test(strokes(juxtapose(dark, subtract(frame, dark))) == 15, "unexpected line count");
  return {frame, clean(dark)};
}
// On a cycle of five sites, the occupied sites must be a disjoint union
// of adjacent pairs: zero, two consecutive sites, or all but one site.
bool allowed(int w) {
  for (int i = 0; i < 5; i++) {
    if (w == 0 || w == 3 || w == 15)
      return true;
    w = (w >> 1) | ((w & 1) << 4);
  }
  return false;
}
using Ring = array<Shape, 5>;
Ring rotations(const Shape &s) {
  Ring r;
  r[0] = s;
  for (int i = 1; i < 5; i++)
    r[i] = lift(r[i - 1], -1);
  return r;
}
int classify(int one, int free) {
  int possible = 0;
  for (int w = 0; w < 32; w++)
    if (allowed(w) && (w & ~free) == one)
      possible |= 1 << (w & 1);
  return possible;
}
Shape forced_mask(const Shape &yes, const Shape &unknown) {
  auto hit = rotations(yes), gap = rotations(unknown);
  vector<const Shape *> layers;
  for (auto &q : hit)
    layers.push_back(&q);
  for (auto &q : gap)
    layers.push_back(&q);
  auto must = [&](int flag) {
    return overlay(layers, [&](const auto &v) {
      int one = 0, free = 0;
      for (int j = 0; j < 5; ++j) {
        one |= v[j] << j;
        free |= v[j + 5] << j;
      }
      int p = classify(one, free);
      test(p > 0, "inconsistent five-point orbit");
      return bool(v[5]) && p == flag;
    });
  };
  Shape on = must(2), off = must(1);
  return clean(juxtapose(on, lift(off, 1)));
}
Shape first_members(const Shape &yes) {
  auto r = rotations(yes);
  // If t is the first color and b the mask, b_j = t_j + t_(j-1).
  // On the 5-cycle the alternating sum below equals 2 t_0.
  return overlay({&r[0], &r[1], &r[2], &r[3], &r[4]}, [](const auto &v) {
    int w = 0;
    for (int i = 0; i < 5; i++)
      w += v[i] << i;
    test(allowed(w), "final orbit cannot be paired");
    int z = v[0] - v[4] + v[3] - v[2] + v[1];
    test(z == 0 || z == 2, "pairing failed");
    return z == 2;
  });
}
int main(int argc, char **argv) {
  try {
    bool frames = false, custom = false, corner = false;
    for (int i = 1; i < argc; ++i) {
      if (string(argv[i]) == "--frames")
        frames = true;
      else if (string(argv[i]) == "--window")
        custom = true;
      else if (string(argv[i]) == "--corner")
        corner = true;
      else
        throw runtime_error("expected --frames, --window or --corner");
    }
    setup_angles();
    test(!corner || !custom, "select only one frame");
    Shape box, green;
    if (corner)
      tie(box, green) = corner_key();
    else {
      box = custom ? read_patch(true) : box_window();
      green = read_patch();
    }
    test(subtract(box, pentagon()).empty(), "the window leaves the pentagon");
    test(intersect(box, lift(box, 1)).empty(), "the window overlaps its reflection");
    test(subtract(green, box).empty(), "the key leaves its window");
    Shape light = subtract(box, green);
    Shape yes = clean(juxtapose(green, lift(light, 1)));
    int passes = 0;
    for (;;) {
      Shape both = clean(juxtapose(yes, lift(yes, 1)));
      test(area2(yes) * K{2} == area2(both), "incompatible mirror constraints");
      Shape unknown = subtract(pentagon(), both);
      if (frames)
        printshape(cerr, yes);
      if (unknown.empty())
        break;
      test(passes < 60, "too many passes");
      Shape add = forced_mask(yes, unknown);
      test(!add.empty(), "the key leaves a choice");
      yes = clean(juxtapose(yes, add));
      ++passes;
    }
    auto t = first_members(yes);
    test(area2(t) * K{4} == area2(pentagon()) && same(clean(allfour(t)), pentagon()), "coverage failed");
    if (frames)
      cerr << "0\n";
    else
      cerr << "Interior marks " << strokes(juxtapose(green, light)) - strokes(box)
           << ", guides " << strokes(box) << ", forced passes " << passes << "\n";
    cout << turn << " " << pivot << "\n";
    printshape(cout, t);
    test(bool(cout), "could not write result");
    return 0;
  } catch (const exception &err) {
    cerr << "Error. " << err.what() << "\n";
    return 1;
  }
}
