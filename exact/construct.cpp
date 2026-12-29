// Four congruent polygon sets in a regular pentagon.
// Build with a C++17 compiler that supports __int128. No input geometry files.
// Coordinates use the basis (1,z), where z is a fifth root of unity.
// stdout is a list of oriented template edges for the independent Python check.
// --frames sends construction details to stderr. --passes includes each
// intermediate forced source shape in addition to the summary per round.
//
// By default the first viable patch in order of decreasing area wins.
// --compact gives priority to a shape with a single horizontal side,
// a side parallel to the tilted guide, and no vertical side. The same
// rule is applied in every round. Neither version reads an answer file.
// --guides replaces the search for individual cuts with fixed lines:
// two through a single point, and two horizontal lines in compact mode.

// Directed polygon edges in the positively oriented basis 1, z = exp(2 pi i/5).
// Coordinates are in Z[t]/DEN, t = z + 1/z and t^2 = 1 - t.
// Directions are unscaled vectors in Z[t]. All comparisons and intersections are exact.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>
using namespace std;
// The denominators in this particular construction divide 200. Division
// checks the remainder of both coefficients before returning a value.
using Z = int64_t;
constexpr Z DEN = 200;
void test(bool ok, const string &s) {
  if (!ok)
    throw runtime_error(s);
}

// Exact arithmetic for the real subfield of the fifth roots of unity.
struct K {
  Z a = 0, b = 0;
  K operator+(K w) const { return {a + w.a, b + w.b}; }
  K operator-(K w) const { return {a - w.a, b - w.b}; }
  K operator-() const { return {-a, -b}; }
  K operator*(K w) const { return {a * w.a + b * w.b, a * w.b + b * w.a - b * w.b}; }
  K operator/(K w) const {
    Z den = w.a * w.a - w.a * w.b - w.b * w.b;
    K num = (*this) * K{w.a - w.b, -w.b};
    if (!den || num.a % den || num.b % den)
      throw runtime_error("intersection outside coefficient lattice");
    return {num.a / den, num.b / den};
  }
  int sign() const {
    Z u = a + a - b;
    if (!b)
      return (u > 0) - (u < 0);
    if (!u || ((u < 0) == (b < 0)))
      return b < 0 ? -1 : 1;
    return (__int128(u) * u > 5 * __int128(b) * b) == (u > 0) ? 1 : -1;
  }
  bool operator<(K u) const { return (*this - u).sign() < 0; }
  bool operator==(K u) const { return a == u.a && b == u.b; }
  bool operator!=(K u) const { return !(*this == u); }
};
constexpr K tau{0, 1};

// A point is (x + y*z) / DEN. Reflection in the main axis conjugates z.
struct Point {
  K x{}, y{};
  Point operator+(Point u) const { return {x + u.x, y + u.y}; }
  Point operator-(Point u) const { return {x - u.x, y - u.y}; }
  Point operator-() const { return {-x, -y}; }
  Point operator*(K v) const { return {x * v, y * v}; }
  Point operator/(K v) const { return {x / v, y / v}; }
  bool operator==(Point u) const { return x == u.x && y == u.y; }
  bool operator!=(Point u) const { return !(*this == u); }
  bool operator<(Point u) const { return x == u.x ? y < u.y : x < u.x; }
  Point rotate(int k = 1) const {
    auto v = *this;
    for (int i = 0; i < k; i++)
      v = {-v.y, v.x + tau * v.y};
    return v;
  }
  Point mirror() const { return {x + tau * y, -y}; }
};
K cross(Point a, Point b) { return a.x * b.y - a.y * b.x; }
ostream &operator<<(ostream &out, Point v) {
  return out << v.x.a << ' ' << v.x.b << ' ' << v.y.a << ' ' << v.y.b;
}
Point dir[20];
void setup_angles() {
  for (int k = 0; k < 5; k++) {
    Point d = Point{{1, 0}, {}}.rotate(k), e = Point{{0, -1}, {2, 0}}.rotate(k);
    dir[4 * k] = d;
    dir[(4 * k + 10) % 20] = -d;
    dir[(4 * k + 5) % 20] = e;
    dir[(4 * k + 15) % 20] = -e;
  }
}
int indexof(Point d) {
  for (int i = 0; i < 10; i++)
    if (!cross(dir[i], d).sign())
      return i;
  throw runtime_error("unrecognized direction");
}
constexpr int turn = 2;
constexpr Point pivot{{0, 0}, {0, DEN / 4}};
Point movept(Point x, int mov) {
  if (mov < 0)
    return (x - pivot).rotate(5 - turn) + pivot;
  if (mov & 2)
    x = (x - pivot).rotate(turn) + pivot;
  return (mov & 1) ? x.mirror() : x;
}
// A supporting line has one of ten directions, in steps of 18 degrees.
struct Line {
  int d = 0;
  K h;
  Line() = default;
  Line(Point a, Point b) {
    d = indexof(b - a);
    h = cross(dir[d], a);
  }
  bool operator<(const Line &u) const { return d == u.d ? h < u.h : d < u.d; }
  bool operator==(const Line &u) const { return d == u.d && h == u.h; }
  K val(Point v) const { return cross(dir[d], v) - h; }
  K pos(Point v) const { return d ? v.y : v.x; }
  Point intersect(const Line &u) const { return (dir[u.d] * h - dir[d] * u.h) / cross(dir[d], dir[u.d]); }
};
struct Edge {
  Point a, b;
  Line l;
  Edge(Point x, Point y) : a(x), b(y), l(x, y) {
    if (a == b)
      throw runtime_error("empty side");
  }
  int orient() const { return l.pos(a) < l.pos(b) ? l.d : l.d + 10; }
  Edge moved(int j) const {
    auto x = movept(a, j), y = movept(b, j);
    if (j >= 0 && (j & 1))
      swap(x, y);
    return Edge(x, y);
  }
};
using Shape = vector<Edge>;
using Loop = vector<Point>;
using Parts = vector<Shape>;
Shape shape(const Loop &p) {
  Shape s;
  for (int i = 0; i < p.size(); i++)
    s.emplace_back(p[i], p[(i + 1) % p.size()]);
  return s;
}
Shape pentagon() {
  Loop p;
  for (int i = 0; i < 5; i++)
    p.push_back(Point{{DEN, 0}, {0, 0}}.rotate(i));
  return shape(p);
}
Shape lift(const Shape &p, int j) {
  Shape s;
  s.reserve(p.size());
  for (auto &e : p)
    s.push_back(e.moved(j));
  return s;
}
K area2(const Shape &s) {
  K ar;
  for (auto &e : s)
    ar = ar + cross(e.a, e.b);
  return ar;
}
Shape juxtapose(const Shape &a, const Shape &b) {
  Shape s = a;
  s.insert(s.end(), b.begin(), b.end());
  return s;
}
struct Hit {
  Point p;
  K z;
  int l, r, g;
  bool operator<(const Hit &b) const { return z < b.z; }
};
// Sweep an infinitesimal distance to each side of every populated line.
// On each interval the change in the indicator determines the output edge.
template <class F> Shape overlay(const vector<const Shape *> &ints, F fn) {
  static constexpr int maxgroups = 15;
  test(ints.size() <= maxgroups, "too many polygon sets");
  set<Line> ls;
  int size = 0;
  for (auto *t : ints) {
    for (auto &e : *t)
      ls.insert(e.l);
    size += t->size();
  }
  vector<Hit> events;
  events.reserve(size);
  Shape out;
  for (auto &l : ls) {
    events.clear();
    for (int i = 0; i < ints.size(); i++)
      for (auto &e : *ints[i]) {
        if (l.d == e.l.d)
          continue;
        int a = l.val(e.a).sign(), b = l.val(e.b).sign();
        if (a == b)
          continue;
        int dl = (a > 0) - (b > 0), dr = (b < 0) - (a < 0);
        Point p = !a ? e.a : !b ? e.b : l.intersect(e.l);
        events.push_back({p, l.pos(p), dl, dr, i});
      }
    sort(events.begin(), events.end());
    array<int, maxgroups> L{}, R{};
    int old = 0;
    Point prev;
    for (int i = 0; i < events.size();) {
      int j = i;
      Point p = events[i].p;
      while (j < events.size() && events[j].p == p) {
        const auto &ev = events[j++];
        L[ev.g] += ev.l;
        R[ev.g] += ev.r;
      }
      int v = int(fn(L)) - int(fn(R));
      if (v != old) {
        if (old > 0)
          out.emplace_back(prev, p);
        if (old < 0)
          out.emplace_back(p, prev);
        prev = p;
        old = v;
      }
      i = j;
    }
    test(!old, "unbalanced sweep");
  }
  return out;
}
Shape clean(const Shape &s) {
  return overlay({&s}, [](const auto &n) { return n[0] > 0; });
}
Shape intersect(const Shape &a, const Shape &b) {
  if (a.empty() || b.empty())
    return {};
  return overlay({&a, &b}, [](const auto &n) { return n[0] > 0 && n[1] > 0; });
}
Shape subtract(const Shape &a, const Shape &b) {
  if (b.empty() || a.empty())
    return a;
  return overlay({&a, &b}, [](const auto &n) { return n[0] > 0 && !n[1]; });
}
bool same(const Shape &a, const Shape &b) { return area2(a) == area2(b) && subtract(a, b).empty(); }
bool between(K a, K b, K v) { return !(v < min(a, b)) && !(max(a, b) < v); }
bool has(const Edge &e, Point v) {
  return e.l.val(v).sign() == 0 && between(e.l.pos(e.a), e.l.pos(e.b), e.l.pos(v));
}
Shape split(const Shape &edges) {
  vector<vector<Point>> pts(edges.size());
  for (int i = 0; i < edges.size(); i++) {
    auto &a = edges[i];
    pts[i].push_back(a.a);
    pts[i].push_back(a.b);
    for (int j = 0; j < i; j++) {
      auto &b = edges[j];
      if (a.l.d == b.l.d)
        continue;
      if (a.l.val(b.a).sign() * a.l.val(b.b).sign() > 0 || b.l.val(a.a).sign() * b.l.val(a.b).sign() > 0)
        continue;
      auto q = a.l.intersect(b.l);
      pts[i].push_back(q);
      pts[j].push_back(q);
    }
  }
  Shape out;
  for (int i = 0; i < edges.size(); i++) {
    auto v = pts[i];
    auto &e = edges[i];
    sort(v.begin(), v.end(), [&](auto x, auto y) { return e.l.pos(x) < e.l.pos(y); });
    v.erase(unique(v.begin(), v.end()), v.end());
    if (e.orient() >= 10)
      reverse(v.begin(), v.end());
    for (int j = 1; j < v.size(); j++)
      out.emplace_back(v[j - 1], v[j]);
  }
  return out;
}
Parts rings(const Shape &s) {
  auto e = split(s);
  multimap<Point, int> st;
  for (int i = 0; i < e.size(); i++)
    st.emplace(e[i].a, i);
  vector<bool> used(e.size());
  Parts loops;
  for (int i = 0; i < e.size(); i++)
    if (!used[i]) {
      int j = i;
      Shape p;
      do {
        test(j >= 0 && j < e.size() && !used[j], "corners do not balance");
        used[j] = true;
        const auto &x = e[j];
        p.push_back(x);
        int bd = 30, d = (x.orient() + 10) % 20;
        j = -1;
        auto r = st.equal_range(x.b);
        for (auto u = r.first; u != r.second; u++) {
          int k = u->second;
          int delta = (d - e[k].orient() + 20) % 20;
          if (delta && delta < bd) {
            bd = delta;
            j = k;
          }
        }
      } while (j != i);
      test(area2(p).sign() != 0, "zero-area component");
      loops.push_back(std::move(p));
    }
  return loops;
}
void printshape(ostream &o, const Shape &s) {
  o << s.size() << "\n";
  for (auto &e : s)
    o << e.a << " " << e.b << "\n";
}
Shape two_axes() {
  Point apex{{DEN, 0}, {}}, bottom{{-DEN / 2, -DEN / 2}, {}};
  Edge axis(apex, bottom);
  return {axis, axis.moved(-1)};
}
Shape allfour(const Shape &a) {
  auto b = juxtapose(a, lift(a, 2));
  return juxtapose(b, lift(b, 1));
}
struct Plan {
  Shape available; // the unused portion of the pentagon
  Shape domain;    // all legal template positions before selecting a component
  Plan() {
    available = pentagon();
    domain = intersect(available, lift(available, -1));
  }
  void place(const Shape &k, bool check = false) {
    auto y = allfour(k);
    if (check) {
      test(!k.empty() && area2(k).sign() > 0, "empty choice");
      test(subtract(k, domain).empty(), "the choice leaves the domain");
      test(area2(clean(y)) == area2(y), "the four images overlap");
    }
    available = subtract(available, y);
    domain = intersect(available, lift(available, -1));
  }
  // A source is forced if it is the only way to cover either x or R(x).
  Shape forced() const {
    if (domain.empty())
      return {};
    auto s = lift(domain, 1), r = lift(domain, 2), sr = lift(domain, 3);
    // T is forced at x if either x or R(x) has no alternative inverse image.
    auto ir = lift(domain, -1), irs = lift(s, -1), irsr = lift(sr, -1);
    return overlay({&domain, &s, &r, &sr, &ir, &irs, &irsr}, [](const auto &x) {
      return x[0] && (!(x[1] || x[2] || x[3]) || !(x[4] || x[5] || x[6]));
    });
  }
};
// Clip one undirected mark to the interior. It is inactive on the boundary.
Shape clipmark(const Shape &d, const Edge &cut) {
  vector<Hit> events;
  auto &l = cut.l;
  for (auto &e : d) {
    if (e.l.d == l.d)
      continue;
    int a = l.val(e.a).sign(), b = l.val(e.b).sign();
    if (a == b)
      continue;
    Point p = !a ? e.a : !b ? e.b : l.intersect(e.l);
    events.push_back({p, l.pos(p), (a > 0) - (b > 0), (b < 0) - (a < 0), 0});
  }
  events.push_back({cut.a, l.pos(cut.a), 0, 0, 1});
  events.push_back({cut.b, l.pos(cut.b), 0, 0, 1});
  sort(events.begin(), events.end());
  int left = 0, right = 0;
  bool stroke = false;
  Shape h;
  Point a;
  for (int i = 0; i < events.size();) {
    auto p = events[i].p;
    bool was = stroke && left && right;
    while (i < events.size() && events[i].p == p) {
      auto &v = events[i++];
      left += v.l;
      right += v.r;
      stroke ^= v.g;
    }
    bool now = stroke && left && right;
    if (now && !was)
      a = p;
    if (!now && was)
      h.emplace_back(a, p);
  }
  return h;
}
Shape reverse_side(const Shape &v) {
  Shape s;
  for (auto &e : v)
    s.emplace_back(e.b, e.a);
  return s;
}
Parts components(const Shape &d, const Shape &marks) {
  Shape edges = d;
  for (auto &c : marks)
    for (auto &a : clipmark(d, c)) {
      edges.push_back(a);
      edges.emplace_back(a.b, a.a);
    }
  edges = split(edges);
  multimap<Point, int> st;
  for (int i = 0; i < edges.size(); i++)
    st.emplace(edges[i].a, i);
  vector<bool> used(edges.size());
  Parts ins, ex;
  for (int i = 0; i < edges.size(); i++)
    if (!used[i]) {
      int j = i;
      Shape p;
      do {
        test(j >= 0 && j < edges.size() && !used[j], "marks do not form a planar graph");
        used[j] = true;
        const auto &x = edges[j];
        p.push_back(x);
        int bd = 30, w = (x.orient() + 10) % 20;
        j = -1;
        auto r = st.equal_range(x.b);
        for (auto u = r.first; u != r.second; u++) {
          int k = u->second;
          int delta = (w - edges[k].orient() + 20) % 20;
          if (!delta)
            delta = 20;
          if (delta < bd) {
            bd = delta;
            j = k;
          }
        }
      } while (j != i);
      int sg = area2(p).sign();
      if (sg > 0)
        ins.push_back(clean(p));
      if (sg < 0)
        ex.push_back(clean(reverse_side(p)));
    }
  // Inner cycles bound holes in the smallest surrounding outer cycle.
  sort(ins.begin(), ins.end(), [](auto &a, auto &b) { return area2(a) < area2(b); });
  sort(ex.begin(), ex.end(), [](auto &a, auto &b) { return area2(a) < area2(b); });
  vector<vector<int>> holes(ins.size());
  for (int i = 0; i < ex.size(); i++) {
    int target = -1;
    for (int j = 0; j < ins.size(); j++)
      if (area2(ex[i]) < area2(ins[j]) && subtract(ex[i], ins[j]).empty()) {
        target = j;
        break;
      }
    test(target >= 0, "no surrounding face for hole");
    holes[target].push_back(i);
  }
  K a;
  for (int i = 0; i < ins.size(); i++) {
    for (int k : holes[i])
      ins[i] = subtract(ins[i], ex[k]);
    a = a + area2(ins[i]);
  }
  test(a == area2(d), "component area check");
  return ins;
}
bool canplace(const Shape &k) {
  auto b = allfour(k);
  return area2(clean(b)) == area2(b);
}
bool valid(const Plan &a) {
  return !(area2(a.domain) * K{4} < area2(a.available)) &&
         area2(clean(allfour(a.domain))) == area2(a.available);
}
// In the upright picture, imaginary components point right and 1 points up.
// V is the lower right corner and U is the upper right corner. F, M and Q
// quarter the base. H is halfway from the pentagon center to M. W is a
// quarter of the way from V to U. All three vertices use straight lines.
Shape starter() {
  Point T{{DEN}, {}}, U = T.rotate(), V = U.rotate();
  Point M = (V + V.mirror()) / K{2};
  Point Q = (M + V) / K{2}, F = Q.mirror(), H = M / K{2};
  Point W = V + (U - V) / K{4};
  Line horizontal(W, W + Q - M), slope(H, Q);
  Point A = slope.intersect(horizontal);
  Point B = Line(M, M + H - F).intersect(horizontal);
  Point C = slope.intersect(Line(B, B + U - V));
  test(Line(F, H) == two_axes()[1].l, "tilted axis");
  // Cross-check the equivalent three reflections shown in the viewer.
  auto reflect = [](Point p, Point o) { return o - (p - o).mirror().rotate(4); };
  test(A == reflect(Q, M) && B == A.mirror() + (Q - M) && C == reflect(A, B),
       "the two ways of constructing the triangle disagree");
  auto norm = [](Point w) { return w.x * w.x + w.y * w.y + tau * w.x * w.y; };
  auto on = [&](Point p) {
    return !cross(Q - H, p - H).sign() && norm(p - H) < norm(Q - H) && norm(p - Q) < norm(Q - H);
  };
  test(on(A) && on(C) && norm(A - M) == norm(Q - M) && norm(A - B) == norm(C - B),
       "bad starter construction");
  auto start = shape({A, B, C});
  test(area2(start).sign() > 0, "starter orientation");
  return start;
}
// Split a component by continuing an edge, or dropping a perpendicular
// from an inward corner onto a visible, nonincident side. An extension
// must lie on a line with at least one more corner. The perpendicular
// must be as long as the distance of the pivot from the center.
Edge across(const Edge &e) {
  Point v = dir[e.l.d] * K{4 * DEN, 0};
  return Edge(e.a - v, e.a + v);
}
Parts sections(const Shape &k) {
  Parts slices;
  set<Line> lines;
  auto cut = [&](const Edge &e) {
    if (!lines.insert(e.l).second)
      return;
    auto bar = across(e);
    auto b = clipmark(k, bar);
    if (b.empty())
      return;
    auto parts = components(k, {bar});
    if (parts.size() < 2)
      return;
    for (auto &q : parts) {
      bool dup = false;
      for (auto &s : slices)
        if (same(s, q)) {
          dup = true;
          break;
        }
      if (!dup)
        slices.push_back(std::move(q));
    }
  };
  for (auto &e : k) {
    bool hits_corner = false;
    for (auto &h : k)
      if (h.a != e.a && h.a != e.b && !e.l.val(h.a).sign())
        hits_corner = true;
    if (hits_corner)
      cut(e);
  }
  for (const auto &v : rings(k)) {
    for (int i = 0; i < v.size(); i++) {
      Point p = v[i].a;
      if (cross(p - v[(i + v.size() - 1) % v.size()].a, v[i].b - p).sign() >= 0)
        continue;
      for (auto &e : k) {
        if (!e.l.val(p).sign())
          continue;
        Line m(p, p + dir[(e.l.d + 5) % 10]);
        if (lines.count(m))
          continue;
        if (m.val(e.a).sign() * m.val(e.b).sign() >= 0)
          continue;
        auto length2 = [](Point w) { return w.x * w.x + w.y * w.y + tau * w.x * w.y; };
        K distance = e.l.val(p);
        K L = distance * distance * (K{4} - tau * tau);
        K d = K{4} * length2(dir[e.l.d]);
        if (L != d * length2(pivot))
          continue;
        Point h = m.intersect(e.l);
        Edge axis(p, h);
        auto z = clipmark(k, axis);
        if (z.size() == 1 && has(z[0], p) && has(z[0], h))
          cut(axis);
      }
    }
  }
  return slices;
}

// Compare by area, then the farthest point to the right in the display.
// If needed, break further ties at the lexicographically least vertex.
K rightmost(const Shape &q) {
  K y = q.front().a.y;
  for (const auto &e : q)
    y = max(y, e.a.y);
  return y;
}
bool larger(const Shape &p, const Shape &q) {
  K x = area2(p), y = area2(q);
  if (x != y)
    return y < x;
  x = rightmost(p);
  y = rightmost(q);
  if (x != y)
    return y < x;
  auto low = [](const Shape &s) {
    Point v = s.front().a;
    for (const auto &e : s)
      v = min(v, e.a);
    return v;
  };
  return low(p) < low(q);
}
// Grow a trial in a separate copy of the empty region. Keep it only
// when every forced pass succeeds and all remaining points are reachable.
struct Round {
  Plan space;
  Shape chosen, automatic;
  Parts layers;
  int passes = 0;
  bool try_patch(const Plan &a, const Shape &p) {
    space = a;
    chosen = p;
    automatic.clear();
    layers.clear();
    passes = 0;
    Shape patch = p;
    while (!patch.empty()) {
      if (area2(space.available) < area2(patch) * K{4} || !canplace(patch))
        return false;
      space.place(patch);
      if (passes > 0) {
        layers.push_back(patch);
        automatic = juxtapose(automatic, patch);
      }
      ++passes;
      if (space.available.empty())
        break;
      if (!valid(space))
        return false;
      patch = space.forced();
      test(passes <= 75, "forced pass limit exceeded");
    }
    --passes;
    automatic = clean(automatic);
    return true;
  }
};
// Directions are unoriented. The vertical axis is 0, the inverse
// rotation of that axis is 2 (36 degrees modulo 180), and the base is 5.
bool preferred(const Shape &patch) {
  int horizontal = 0;
  bool slanted = false;
  for (auto &e : patch) {
    if (e.l.d == 0)
      return false;
    if (e.l.d == 2)
      slanted = true;
    if (e.l.d == 5)
      ++horizontal;
  }
  return slanted && horizontal == 1;
}

// Let V and U be the top and upper right corners. Move the pivot by
// half the vector from U to V. The two extra lines through this point
// are parallel to the radii to the two upper shoulders.
Shape guides(bool compact) {
  Point V{{DEN, 0}, {}}, U = V.rotate(), L = U.mirror();
  Point X = pivot + (V - U) / K{2};
  Point E = (V + U) / K{2};
  test(X == Line(E, E + U).intersect(Line(pivot, pivot + V - U)), "guide crossing");
  auto bars = two_axes();
  for (auto W : {U, L})
    bars.push_back(across(Edge(X, X + W)));
  if (compact) {
    Point B = V.rotate(2), M = (B + B.mirror()) / K{2};
    Point mid = (V + U) / K{2};
    for (auto Y : {(M + mid) / K{2}, (U + B) / K{2}})
      bars.push_back(across(Edge(Y, Y + (B - M))));
  }
  return bars;
}

// A fixed-guide patch with n sides receives weight area/(n-1).
// Compare by cross multiplication, resolving ties as for the original rule.
bool efficient(const Shape &a, const Shape &b) {
  auto x = area2(a) * K{Z(b.size()) - 1};
  auto y = area2(b) * K{Z(a.size()) - 1};
  return x == y ? larger(a, b) : y < x;
}

Round choose(const Plan &space, K min_area, Parts &rejected, bool compact, bool fixed_guides) {
  auto choices = components(space.domain, fixed_guides ? guides(compact) : two_axes());
  if (fixed_guides)
    stable_sort(choices.begin(), choices.end(), efficient);
  else {
    // Allow a single cut to remove a piece at least as large as the
    // starting triangle. Always include every uncut component.
    const auto original = choices.size();
    for (size_t j = 0; j < original; j++)
      if (min_area < area2(choices[j])) {
        for (auto &part : sections(choices[j]))
          if (!(area2(part) < min_area))
            choices.push_back(std::move(part));
      }
    stable_sort(choices.begin(), choices.end(), larger);
  }
  if (compact)
    stable_partition(choices.begin(), choices.end(), preferred);
  Round trial;
  for (const auto &candidate : choices) {
    if (trial.try_patch(space, candidate))
      return trial;
    // These earlier candidates survived the first forced pass and failed later.
    if (trial.passes >= 2)
      rejected.push_back(candidate);
  }
  throw runtime_error("no admissible patch");
}
int main(int argc, char **argv) {
  try {
    bool frames = false, detail = false, compact = false, fixed_guides = false;
    for (int i = 1; i < argc; i++) {
      string arg = argv[i];
      if (arg == "--frames")
        frames = true;
      else if (arg == "--passes")
        frames = detail = true;
      else if (arg == "--compact")
        compact = true;
      else if (arg == "--guides")
        fixed_guides = true;
      else
        throw runtime_error("expected --frames, --passes, --guides or --compact");
    }
    setup_angles();
    const Shape triangle = starter();
    Plan space;
    Shape t;
    int round = 0;
    while (!space.available.empty()) {
      test(++round <= 50, "round limit exceeded");
      Round result;
      Parts rejected;
      if (round == 1)
        test(result.try_patch(space, triangle), "opening failed");
      else
        result = choose(space, area2(triangle), rejected, compact, fixed_guides);
      if (frames) {
        cerr << round << " " << rejected.size() << "\n";
        for (auto &v : rejected)
          printshape(cerr, v);
        printshape(cerr, space.available);
        printshape(cerr, space.domain);
        printshape(cerr, result.chosen);
        cerr << result.passes << "\n";
        printshape(cerr, result.automatic);
        printshape(cerr, result.space.available);
        if (detail) {
          test(result.layers.size() == size_t(result.passes), "inconsistent forced pass count");
          for (auto &layer : result.layers)
            printshape(cerr, layer);
        }
      }
      t = juxtapose(t, juxtapose(result.chosen, result.automatic));
      space = std::move(result.space);
    }
    t = clean(t);
    test(area2(t) * K{4} == area2(pentagon()) && same(clean(allfour(t)), pentagon()),
         "failed final coverage check");
    if (frames)
      cerr << "0 0\n";
    cout << turn << " " << pivot << "\n";
    printshape(cout, t);
    test(bool(cout), "failed to write the result");
    return 0;
  } catch (const exception &e) {
    cerr << "Error. " << e.what() << "\n";
    return 1;
  }
}
