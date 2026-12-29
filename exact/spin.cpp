// Reconstruct four colors from a two-color key. By default the frame is
// the top right quarter of the bounding box. With --window the input
// contains the frame first, then its dark subset. Both are seed tables.
// With --corner, construct the 13-mark key directly from the pentagon.
// With --labels, specify a list of allowed colors in marked areas.
// With --six, construct the six lines and nine hints from the pentagon.
// With --seven, construct seven segments and their labels from the pentagon.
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
// A mask of first members and the mask of second members must be disjoint.
// Disallowing a particular placement rules out some first members.
int classify(int one, int free, int blocked) {
  int possible = 0;
  for (int first = 0; first < 32; first++) {
    int second = ((first << 1) & 31) | (first >> 4);
    int w = first | second;
    if (!(first & (blocked | second)) && (w & ~free) == one)
      possible |= 1 << (w & 1);
  }
  return possible;
}
Shape forced_mask(const Shape &yes, const Shape &unknown, const Ring &blocked) {
  auto hit = rotations(yes), gap = rotations(unknown);
  vector<const Shape *> layers;
  for (auto &q : hit)
    layers.push_back(&q);
  for (auto &q : gap)
    layers.push_back(&q);
  for (auto &q : blocked)
    layers.push_back(&q);
  auto must = [&](int flag) {
    return overlay(layers, [&](const auto &v) {
      if (!v[5])
        return false;
      int one = 0, free = 0, no = 0;
      for (int j = 0; j < 5; ++j) {
        one |= v[j] << j;
        free |= v[j + 5] << j;
        no |= v[j + 10] << j;
      }
      int p = classify(one, free, no);
      test(p > 0, "inconsistent five-point orbit");
      return p == flag;
    });
  };
  Shape on = must(2), off = must(1);
  return clean(juxtapose(on, lift(off, 1)));
}
using Labels = vector<pair<string, Shape>>;

Labels checked_hints(const Shape &pen, const set<Line> &borders,
                     const vector<pair<string, Loop>> &hints) {
  Labels rows;
  for (auto &[digits, vertices] : hints) {
    auto p = shape(vertices);
    test(area2(p).sign() > 0, "wrong hint orientation");
    for (auto &e : p) {
      if (borders.count(e.l))
        continue;
      bool covered = false;
      for (auto &d : pen)
        if (d.l == e.l) {
          auto lo = d.l.pos(d.a), hi = d.l.pos(d.b);
          if (hi < lo)
            swap(lo, hi);
          auto inside = [&](Point x) { return !(d.l.pos(x) < lo || hi < d.l.pos(x)); };
          covered |= inside(e.a) && inside(e.b);
        }
      test(covered, "a hint needs another line");
    }
    rows.emplace_back(digits, p);
  }
  return rows;
}

// Six lines on the right of the mirror. The vertical has a gap QN.
Labels six_key() {
  Point T{{DEN}, {}}, U = T.rotate(), V = U.rotate(), L = V.rotate(), W = L.rotate();
  Point D = (L + V) / K{2}, A = T / K{2}, C = (T + U) / K{2};
  Line mirror(T, D), top(T, U), base(L, V);
  Line ac(A, C), hc(C, C + W - T), aq(A, A + W);
  Point H = hc.intersect(mirror), R = hc.intersect(aq);
  Point F = D / K{2}, M = (D + V) / K{2}, G = (D + H) / K{2};
  Line gb(G, G + U - T);
  Point B = gb.intersect(Line(U, V));
  // X is halfway from U to the reflection of M.
  Point X = (U + (D + L) / K{2}) / K{2};
  Line ie(X, X + T);
  Point I = ie.intersect(top), E = ie.intersect(base), J = ie.intersect(ac);
  Point S = ie.intersect(hc), Q = ie.intersect(aq), N = ie.intersect(gb);
  Shape pen{{A,C}, {H,C}, {A,Q}, {F,M}, {G,B}, {I,E}};
  test(strokes(pen) == 6 && N.x < Q.x, "unexpected six-line construction");
  return checked_hints(pen, {mirror, top, base, Line(U, V)}, {
      {"134", {T, I, J, A}},
      {"13", {I, C, J}},
      {"24", {R, A, J, S}},
      {"4", {J, C, S}},
      {"34", {A, R, H}},
      {"3", {Q, R, S}},
      {"134", {N, B, V, E}},
      {"124", {M, F, G, N, E}},
      {"24", {F, M, D}}
  });
}

// Draw seven segments on the right of the mirror. The short interval
// IX of HN crosses a face marked 3. It can be erased after drawing.
Labels seven_key() {
  Point T{{DEN}, {}}, U = T.rotate(), V = U.rotate(), W = T.rotate(4);
  Point A = T / K{2}, C = (T + U) / K{2}, B = (T + C) / K{2};
  Line ab(A, B), ac(A, C), bz(B, B + (V - U)), an(A, A + W);
  Point Z = bz.intersect(Line(A, T)), M = bz.intersect(an), F = bz.intersect(ac);
  Line hn(F, F + (U - T));
  Point H = hn.intersect(Line(A, T)), E = hn.intersect(ab), N = hn.intersect(an);
  Point K0 = B + Z - F, J = A + C - F;
  Line ck(C, K0), jq(J, J + T);
  Point R = ck.intersect(an), I = ck.intersect(hn);
  Point Q = jq.intersect(an), S = jq.intersect(ck), X = jq.intersect(hn);
  test(Line(K0, N).d == 5 && S == Line(B, N).intersect(ck), "wrong guide intersections");
  Shape pen{{A,B}, {A,C}, {B,Z}, {A,N}, {H,N}, {C,K0}, {J,Q}};
  test(strokes(pen) == 7, "wrong guide count");
  return checked_hints(pen, {Line(T, U), Line(T, A)}, {
      {"34", {A, M, Z}},
      {"24", {I, F, J, S}},
      {"14", {E, H, T, B}},
      {"4", {H, E, A}},
      {"4", {M, R, K0}},
      {"4", {M, A, F}},
      {"4", {J, C, S}},
      {"13", {B, C, F}},
      {"3", {E, F, A}},
      {"3", {Q, R, S}},
      {"2", {X, N, Q}},
      {"2", {F, I, R, M}},
      {"1", {F, E, B}}
  });
}
// 1, 2, 3 and 4 stand for the identity, reflection, turn and reflected turn.
// Each input row is a nonempty subset of the four digits and a seed table.
Labels read_labels() {
  Labels rows;
  int n = number(1, 14);
  for (int i = 0; i < n; ++i) {
    string label;
    test(bool(cin >> label) && label.size() < 4, "expected a color restriction");
    rows.emplace_back(label, read_patch(i + 1 < n));
  }
  return rows;
}
// Pull disallowed placements back to forbidden positions of T.
Shape exclusions(const Labels &rows, Shape &lines) {
  Shape blocked, marked;
  for (auto &[label, p] : rows) {
    int colors = 0;
    for (char a : label) {
      test(a >= '1' && a <= '4', "expected digits 1 to 4");
      int bit = 1 << (a - '1');
      test(!(colors & bit), "duplicate color");
      colors |= bit;
    }
    test(subtract(p, pentagon()).empty(), "label lies outside the pentagon");
    for (auto &e : p)
      test(e.a.y.sign() >= 0, "label lies left of the mirror");
    test(intersect(marked, p).empty(), "labels overlap");
    marked = clean(juxtapose(marked, p));
    for (auto &e : p)
      if (e.a.y.sign() != 0 || e.b.y.sign() != 0)
        lines.push_back(e);
    for (int j = 0; j < 4; ++j)
      if (!(colors & (1 << j))) {
        auto q = j & 1 ? lift(p, 1) : p;
        blocked = juxtapose(blocked, j >= 2 ? lift(q, -1) : q);
      }
  }
  return clean(blocked);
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
    bool frames = false, custom = false, corner = false, labels = false, seven = false, six = false;
    for (int i = 1; i < argc; ++i) {
      if (string(argv[i]) == "--frames")
        frames = true;
      else if (string(argv[i]) == "--window")
        custom = true;
      else if (string(argv[i]) == "--corner")
        corner = true;
      else if (string(argv[i]) == "--labels")
        labels = true;
      else if (string(argv[i]) == "--seven")
        seven = true;
      else if (string(argv[i]) == "--six")
        six = true;
      else
        throw runtime_error("expected --frames, --window, --labels, --six, --seven or --corner");
    }
    setup_angles();
    test(int(corner) + int(custom) + int(labels) + int(seven) + int(six) <= 1, "select one key type");
    Shape box, green, lines, blocked;
    if (six) {
      blocked = exclusions(six_key(), lines);
      test(strokes(lines) == 7, "expected seven visible marks");
    } else if (labels || seven)
      blocked = exclusions(seven ? seven_key() : read_labels(), lines);
    else if (corner)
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
    Ring forbidden = rotations(blocked);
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
      Shape add = forced_mask(yes, unknown, forbidden);
      test(!add.empty(), "the key leaves a choice");
      yes = clean(juxtapose(yes, add));
      ++passes;
    }
    auto t = first_members(yes);
    test(intersect(t, blocked).empty(), "color restrictions violated");
    test(area2(t) * K{4} == area2(pentagon()) && same(clean(allfour(t)), pentagon()), "coverage failed");
    if (frames)
      cerr << "0\n";
    else if (six)
      cerr << "Six lines, seven marks, nine hints and the mirror axis, forced passes " << passes << "\n";
    else if (seven)
      cerr << "Seven segments, 13 labels and the mirror axis, forced passes " << passes << "\n";
    else if (labels)
      cerr << "Interior marks " << strokes(lines) << ", plus the mirror axis, forced passes "
           << passes << "\n";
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
