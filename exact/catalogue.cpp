// Enumerate the colourings on prescribed supporting lines. Invoke via family.py.
// Reuse only the exact point, line and motion primitives from the construction.
#define main build_triangle
#include "construct.cpp"
#include "pathcalc.hpp"
#undef main
using Row = array<int, 4>;
using Adj = pair<int, int>;

bool crosses(const Loop &p, const Line &l) {
  bool neg = false, pos = false;
  for (auto v : p) {
    int d = l.val(v).sign();
    neg |= d < 0;
    pos |= d > 0;
  }
  return neg && pos;
}

// Intersect a convex face with each side of l, retaining vertices on l.
Loop divide_face(Loop &p, const Line &l) {
  Loop lo, hi;
  Point a = p.back();
  int old = l.val(a).sign();
  for (auto b : p) {
    int d = l.val(b).sign();
    if (old * d < 0) {
      Point v = l.intersect(Line(a, b));
      lo.push_back(v);
      hi.push_back(v);
    }
    if (d <= 0)
      lo.push_back(b);
    if (d >= 0)
      hi.push_back(b);
    old = d;
    a = b;
  }
  p.swap(lo);
  return hi;
}

struct Grid {
  set<Line> border, allowed;
  vector<Line> source;
  map<string, int> labels;
  vector<Row> rows;
  vector<vector<Adj>> runs;
  Covers masks;
  vector<Edge> outside;
  vector<Loop> faces;

  // v/n is the mean of a cell's vertices. Measure signs without division.
  int variable(Point v, K n) {
    for (auto p : {v, (v - pivot * n).rotate(turn) + pivot * n}) {
      for (const auto &e : pentagon()) {
        int sign = cross(e.b - e.a, p - e.a * n).sign();
        if (sign < 0)
          return 0;
        test(sign != 0, "face straddles the source domain");
      }
    }
    string code;
    for (const auto &l : source) {
      int d = (cross(dir[l.d], v) - l.h * n).sign();
      test(d != 0, "ambiguous source face");
      code.push_back(d > 0 ? '+' : '-');
    }
    return labels.emplace(code, int(labels.size()) + 1).first->second;
  }
  Grid() {
    setup_angles();
    Loop p;
    map<Line, Edge> support;
    auto insert = [&](Edge e) {
      support.emplace(e.l, e);
      allowed.insert(e.l);
    };
    for (auto e : pentagon()) {
      p.push_back(e.a);
      insert(e);
      border.insert(e.l);
    }
    int n = 0;
    cin >> n;
    auto read = [] {
      Point v;
      cin >> v.x.a >> v.x.b >> v.y.a >> v.y.b;
      test(bool(cin), "missing stroke coordinates");
      return v;
    };
    for (int j = 0; j < n; ++j) {
      auto a = read(), b = read();
      Edge e(a, b);
      for (int k = 0; k < 4; ++k)
        insert(e.moved(k));
    }
    // Each edge of T must lie on an allowed line and still do so after R.
    for (auto &[l, e] : support) {
      if (allowed.count(e.moved(2).l))
        source.push_back(l);
      test(allowed.count(e.moved(1).l), "missing reflected supporting line");
    }
    for (auto e : pentagon())
      for (int j : {-1, 2})
        test(!crosses(p, e.moved(j).l) || allowed.count(e.moved(j).l),
             "the supporting lines must include the active overlap boundaries");
    faces = {p};
    for (auto &l : allowed) {
      size_t m = faces.size();
      for (size_t j = 0; j < m; ++j)
        if (crosses(faces[j], l))
          faces.push_back(divide_face(faces[j], l));
    }

    // Consecutive elementary intervals of every interior line.
    map<Line, map<pair<K, K>, vector<int>>> adj;
    map<Line, map<K, Point>> endpoints;
    for (const auto &face : faces) {
      auto ring = shape(face);
      test(area2(ring).sign() > 0, "zero area");
      Point sum;
      for (auto e : ring) {
        sum = sum + e.a;
        auto l = e.l;
        if (border.count(l))
          outside.push_back(e);
        else {
          K i = l.pos(e.a), j = l.pos(e.b);
          endpoints[l][i] = e.a;
          endpoints[l][j] = e.b;
          adj[l][minmax(i, j)].push_back(rows.size());
        }
      }
      K size{Z(face.size())};
      Row row;
      for (int k = 0; k < 4; k++) {
        auto v = (k & 1) ? sum.mirror() : sum;
        if (k >= 2)
          v = (v - pivot * size).rotate(5 - turn) + pivot * size;
        row[k] = variable(v, size);
      }
      rows.push_back(row);
    }
    for (auto &[l, parts] : adj) {
      auto &v = runs.emplace_back();
      K last;
      for (auto &[ab, ids] : parts) {
        test(ids.size() == 2 && (v.empty() || last == ab.first), "broken subdivision");
        v.emplace_back(ids[0], ids[1]);
        masks.add(Edge(endpoints[l].at(ab.first), endpoints[l].at(ab.second)));
        last = ab.second;
      }
    }
    sort(outside.begin(), outside.end(), [](const auto &a, const auto &b) {
      if (!(a.l == b.l))
        return a.l < b.l;
      auto low = [](const Edge &e) { return min(e.l.pos(e.a), e.l.pos(e.b)); };
      return low(a) < low(b);
    });
    for (const auto &e : outside)
      masks.add(e);
    masks.prepare();
    test(runs.size() + 5 == allowed.size(), "support outside the pentagon");
  }
  void emit() {
    cout << rows.size() << ' ' << labels.size() << ' ' << runs.size() << '\n';
    for (auto r : rows)
      cout << r[0] << ' ' << r[1] << ' ' << r[2] << ' ' << r[3] << '\n';
    cout << flush;
  }

  array<int, 5> score(const string &s) const {
    test(s.size() == labels.size() + 1 && s[0] == '0', "bad assignment");
    vector<int> colour(rows.size(), -1), parent(rows.size());
    iota(parent.begin(), parent.end(), 0);
    int count = 0, components = rows.size();
    auto root = [&](int j) {
      while (j != parent[j]) {
        parent[j] = parent[parent[j]];
        j = parent[j];
      }
      return j;
    };
    for (size_t i = 0; i < rows.size(); ++i) {
      for (int k = 0; k < 4; k++)
        if (s[rows[i][k]] == '1') {
          test(colour[i] == -1, "two colours");
          colour[i] = k;
        }
      test(colour[i] != -1, "no colour");
    }
    vector<char> cuts;
    for (const auto &run : runs) {
      bool was = false;
      for (auto [i, j] : run) {
        bool cut = colour[i] != colour[j];
        cuts.push_back(cut);
        if (cut && !was)
          ++count;
        if (!cut) {
          int a = root(i), b = root(j);
          if (a != b) {
            parent[a] = b;
            --components;
          }
        }
        was = cut;
      }
    }
    test(components % 4 == 0, "component count");
    int a = masks.paths(cuts, false), b = masks.paths(cuts, true);
    int s0 = masks.minimum(cuts);
    return {count, components / 4, s0, a, b};
  }
};
int main() {
  try {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    Grid g;
    g.emit();
    map<array<int, 5>, int> result;
    string s;
    while (cin >> s)
      ++result[g.score(s)];
    for (auto &[counts, n] : result)
      cout << counts[0] << ' ' << counts[1] << ' ' << counts[2] << ' ' << counts[3] << ' '
           << counts[4] << ' ' << n << '\n';
    return 0;
  } catch (const exception &e) {
    cerr << e.what() << '\n';
    return 1;
  }
}
