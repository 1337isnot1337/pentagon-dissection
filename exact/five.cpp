// Convex subdivisions of a pentagon with at most five cuts. See Five.md.
// Compile as C++17 with overflow checking. Assertions are part of the checks.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using namespace std;
using Mask = unsigned;
using V = vector<int>;
int pop(Mask b) {
  return __builtin_popcount(b);
}
int fst(Mask b) {
  assert(b);
  return __builtin_ctz(b);
}
#define EACH(i, b) for (Mask h##i = (b), i; h##i && ((i = fst(h##i)), true); h##i &= h##i - 1)
// x and e are subsets of cut names, stored as bit sets.
// pairs records every unordered pair of cuts meeting at this event.
struct Event {
  int x, e;
  Mask pairs;
};
constexpr int K = 5, VX = 28;
int M, F;
vector<Event> choices, ev;
vector<array<int, 32>> perms;
int dests[VX][2 * K], after[VX][2 * K], comp[VX];
int n, L; // Interior points, leaf count. Vertices n..n+L-1 are leaves.
V w[K];
int leaves[2 * K]; // dart at leaf i
int leftCnt;
long long systems = 0, orders = 0, graphs = 0, borders = 0, stars = 0, surv = 0;
int edgeMask(int s) {
  int m = 0;
  for (int i = 0; i < M; i++)
    if (s >> i & 1)
      for (int j = 0; j < i; j++)
        if (s >> j & 1)
          m |= 1 << (i * (i - 1) / 2 + j);
  return m;
}
Mask blocked;
using Edge = array<int, 3>; // u,v,signed line
using Face = vector<Edge>;
Face paths[17];
int O[2 * K];  // leaf ordering
int gf[2 * K]; // face taking gap after ith leaf
int base[17], sizes[17], gaps[2 * K], cluster[2 * K], extras[2 * K],
    cidx[2 * K]; // first gap of group, number of tips, vertex label
int G;
int corner[VX];
Face walk[17];  // seam arcs or gap (label 0, u=gap index)
int gid[2 * K]; // leaf to its group
Face boundary[2 * K];

using LL = long long;
using Row = array<LL, K + 1>;
// Constants in column M are taken modulo ten. All the direction
// variables themselves are real. Keep integral pivots and use the
// Euclidean algorithm so we never divide a congruence by its pivot.
struct Basis {
  array<Row, K> row;
  bool add(Row x) {
    for (int j = 0; j < M; j++) {
      if (!x[j])
        continue;
      Row &y = row[j];
      if (y[j] == 0) {
        if (x[j] < 0)
          for (int l = j; l <= M; l++)
            x[l] = -x[l];
        x[M] %= 10;
        y = x;
        return true;
      }
      while (x[j]) {
        LL d = x[j] / y[j];
        for (int l = j; l <= M; l++)
          x[l] -= d * y[l];
        x[M] %= 10;
        if (x[j])
          swap(x, y);
      }
    }
    return x[M] % 10 == 0;
  }
};
LL nrpart = 0, nrcover = 0, nrposs = 0;
int nc;
int sides[16][18], contact[16][16];
Mask vertices[16], outer[16];
using Tile = array<int, 3>;
Tile tile[4];

int orientation(int t) {
  return (t < 0 ? 5 : 0) + (abs(t) > M ? (abs(t) - M - 1) * 2 : 0);
}
Row delta(int i, int j, int s) {
  Row x{};
  if (abs(j) <= M)
    x[abs(j) - 1] = 1;
  if (abs(i) <= M)
    x[abs(i) - 1] -= s;
  x[M] = orientation(j) - s * orientation(i);
  return x;
}
bool place_tile(int r, const Basis &base);
// Try every cyclic identification of the sides. The handedness and
// placement angle must be the same across all cells in this tile.
bool place_cell(int r, int c, int s, Row angle, const Basis &base) {
  if (c == nc)
    return place_tile(r + 1, base);
  assert(c >= 0 && c < 3);
  int a = tile[0][c], b = tile[r][c], L = sizes[a];
  assert(L == sizes[b]);
  for (int k = 0; k < L; k++) {
    bool ok = true;
    Basis trial = base;
    for (int i = 0; i < L; i++) {
      int j = (L + k + s * i - int(s < 0)) % L;
      Row e = delta(sides[a][i], s * sides[b][j], s);
      if (!c && !i) {
        angle = e;
        continue;
      }
      for (int u = 0; u <= M; u++)
        e[u] -= angle[u];
      if (!trial.add(e)) {
        ok = false;
        break;
      }
    }
    if (!ok)
      continue;
    if (place_cell(r, c + 1, s, angle, trial))
      return true;
  }
  return false;
}
bool place_tile(int r, const Basis &base) {
  if (r == 4) {
    return true;
  }
  for (int s : {1, -1}) {
    if (place_cell(r, 0, s, {}, base))
      return true;
  }
  return false;
}
bool tried = false;
bool coverParts(int r, Mask unassigned);
int requiredSize[3];
Mask candidates[3];
bool diameterFree[32];
// Use the cell counts to fix a common list of side counts, largest
// first. Fix the reference order among equal-size cells just once.
// On the other three tiles try every order compatible with contacts.
bool extendTile(int r, int h, Mask mask, Mask outside, int anchor, Mask all) {
  if (h == nc) {
    if (!(mask >> anchor & 1))
      return false;
    return coverParts(r + 1, all ^ mask);
  }
  assert(h >= 0 && h < 3);
  Mask options = candidates[h] & all & ~mask;
  if (r == 0 && h > 0 && requiredSize[h - 1] == requiredSize[h]) {
    options &= ~((2u << tile[0][h - 1]) - 1);
  }
  // The selected tile must contain a specific as yet unused cell.
  if (h == nc - 1 && !(mask >> anchor & 1))
    options &= 1u << anchor;
  EACH(j, options) {
    Mask f = outside | outer[j];
    if (!diameterFree[f])
      continue;

    bool ok = true;
    for (int p = 0; p < h; p++) {
      int u = tile[r][p], co = contact[j][u];
      if (co > 1) {
        ok = false;
        break;
      }
      if (r) {
        int x = tile[0][h], y = tile[0][p];
        if (co != contact[x][y]) {
          ok = false;
          break;
        }
      }
    }
    if (!ok)
      continue;
    tile[r][h] = j;
    if (extendTile(r, h + 1, mask | (1u << j), f, anchor, all))
      return true;
  }
  return false;
}
bool coverParts(int r, Mask unassigned) {
  if (r == 4) {
    assert(!unassigned);
    ++nrpart;
    tried = true;
    return place_tile(1, Basis{});
  }
  int anchor = fst(unassigned & candidates[0]);
  return extendTile(r, 0, 0, 0, anchor, unassigned);
}
bool match() {
  nc = F / 4;
  assert(nc >= 1 && nc <= 3);
  int perm[16];
  iota(perm, perm + F, 0);
  sort(perm, perm + F, [](int i, int j) { return sizes[i] > sizes[j]; });
  for (int j = 0; j < nc; j++) {
    int k = sizes[perm[4 * j]];
    requiredSize[j] = k;
    Mask b = 0;
    for (int t = 0; t < F; t++)
      if (sizes[t] == k)
        b |= 1u << t;
    candidates[j] = b;
  }
  for (int f = 0; f < F; f++) {
    auto &path = paths[f];
    int side = -1, prev = path.back()[2];
    Mask v = 0, c = 0;
    for (auto [a, b, d] : path) {
      v |= 1u << a;
      if (corner[a] >= 0)
        c |= 1u << corner[a];
      if (d != prev) {
        sides[f][++side] = d;
        prev = d;
      }
    }
    assert(side + 1 == sizes[f]);
    vertices[f] = v;
    outer[f] = c;
    if (!diameterFree[c])
      return false;

    for (int p = 0; p < f; p++) {
      Mask t = v & vertices[p];
      contact[f][p] = contact[p][f] = pop(t);
    }
  }
  ++nrposs;
  tried = false;
  bool ans = coverParts(0, (1u << F) - 1);
  if (tried)
    ++nrcover;
  return ans;
}
void initD() {
  for (int b = 0; b < 32; b++) {
    diameterFree[b] = true;
    for (int j = 0; j < 5; j++)
      if ((b >> j & 1) && (b >> ((j + 2) % 5) & 1))
        diameterFree[b] = false;
  }
}

// Restore the corners of the pentagon and close each zero-length
// boundary gap. A directed edge stores (source, destination, label).
// Cut labels are signed. The outer pentagon uses labels M+1 to M+5.
void embed() {
  fill(corner, corner + VX, -1);
  int t = 0;
  for (int j = 0; j < G; j++) {
    int u = n + j, v = n + (j + 1) % G;
    if (cidx[j])
      corner[u] = t++;
    boundary[j].clear();
    for (int k = 0; k < extras[j]; k++) {
      int w = n + G + t;
      boundary[j].push_back({u, w, M + 1 + (t + 4) % 5});
      corner[w] = t++;
      u = w;
    }
    boundary[j].push_back({u, v, M + 1 + (t + 4) % 5});
  }
  assert(t == 5);

  for (int i = 0; i < F; i++) {
    Mask seen = 0;
    auto &f = paths[i];
    f.clear();
    for (auto [u, v, d] : walk[i]) {
      if (!d) {
        int j = cluster[u];
        if (gaps[j] == u)
          f.insert(f.end(), boundary[j].begin(), boundary[j].end());
      } else
        f.push_back({u < n ? u : n + gid[u - n], v < n ? v : n + gid[v - n], d});
    }
    int a = 0, m = int(f.size());
    while (a < m && f[a][2] == f[(a + m - 1) % m][2])
      ++a;
    if (a == m)
      return;
    rotate(f.begin(), f.begin() + a, f.end());
    int corners = 0, b = 0;
    for (int j = 0; j < m; j++) {
      auto [u, v, d] = f[j];
      assert(v == f[(j + 1) % m][0]);
      if (u == v || (seen >> u & 1))
        return;
      seen |= 1u << u;
      corners += d != f[(j + m - 1) % m][2];
      if (corner[u] >= 0) {
        if (++b > 2)
          return;
      }
    }
    assert(corners == sizes[i]);
  }
  ++surv;
  if (match()) {
    cerr << "A direction system survived.\n";
    exit(2);
  }
}
void markCorners(int j, int count) {
  if (count < 0 || count > G - j)
    return;
  if (j == G) {
    ++stars;
    embed();
    return;
  }
  cidx[j] = 0;
  markCorners(j + 1, count);
  cidx[j] = 1;
  markCorners(j + 1, count - 1);
}
void addVertices(int j, int remain, int needed) {
  if (remain < 0 || remain > 2 * (G - j))
    return;
  if (j == G) {
    int counts[18] = {};
    for (int f = 0; f < F; f++) {
      if (sizes[f] < 3 || sizes[f] > needed - 3 * (F / 4 - 1))
        return;
      counts[sizes[f]]++;
    }
    for (int a : counts)
      if (a % 4)
        return;
    ++borders;
    markCorners(0, 5 - accumulate(extras, extras + G, 0));
    return;
  }
  int &b = sizes[gf[gaps[j]]];
  for (int a = 0; a <= min(2, remain); a++) {
    extras[j] = a;
    b += a;
    if (b <= needed - 3 * (F / 4 - 1))
      addVertices(j + 1, remain - a, needed);
    b -= a;
  }
}
// A set bit marks a positive boundary gap after that tip. Cluster
// the other tips at shared sites. Reject repeated pair meetings.
void distribute() {
  for (int mask = 7; mask < 1 << L; mask++) {
    G = pop(mask);
    if (G < 3)
      continue;
    int t = 0;
    EACH(j, mask) gaps[t++] = j;
    int taken = blocked;
    bool good = true;
    for (int i = 0; i < G; i++) {
      int last = gaps[(i + G - 1) % G];
      if (last > gaps[i])
        last -= L;
      int lines = 0;
      for (int q = last + 1; q <= gaps[i]; q++) {
        int j = (q + L) % L, k = O[j], d = leaves[k] / 2;
        cluster[j] = gid[k] = i;
        if (lines >> d & 1)
          good = false;
        lines |= 1 << d;
      }
      int v = edgeMask(lines);
      if (v & taken)
        good = false;
      taken |= v;
      if (!good)
        break;
    }
    if (!good)
      continue;
    copy(base, base + F, sizes);
    for (int i = 0; i < G; i++)
      sizes[gf[gaps[i]]]++;
    int minsum = accumulate(sizes, sizes + F, 0);
    for (int extra = max(2, 5 - G); extra <= 5; extra++) {
      if ((minsum + extra) % 4 || minsum + extra < 3 * F)
        continue;
      int maxs = (minsum + extra) / 4;
      addVertices(0, extra, maxs);
    }
  }
}
int seq[2 * K]; // map a leaf index to its position
void closeFaces(const V &order) {
  ++orders;
  for (int i = 0; i < L; i++) {
    O[i] = order[i];
    seq[O[i]] = i;
  }
  bool used[VX][2 * K] = {};
  int count = 0;
  for (int a = 0; a < n + L; a++)
    for (int t = 0; t < 2 * M; t++) {
      if (dests[a][t] < 0 || used[a][t])
        continue;
      if (count == F)
        return;
      int u = a, d = t;
      Face &vs = walk[count];
      vs.clear();
      int b = 0;
      do {
        assert(!used[u][d]);
        used[u][d] = true;
        int v = dests[u][d];
        vs.push_back({u, v, (d & 1 ? -1 : 1) * (1 + d / 2)});
        if (v < n) {
          u = v;
          int e = after[v][d];
          if (e != d)
            ++b;
          d = e;
        } else {
          ++b;
          int i = seq[v - n];
          gf[i] = count;
          vs.push_back({i, i, 0});
          int j = O[(i + 1) % L];
          d = leaves[j];
          u = n + j;
        }
      } while (u != a || d != t);
      base[count++] = b;
    }
  if (count != F)
    return;
  distribute();
}
// All leaves in one component must be on its outer face. Insert
// other components in the gaps of the resulting circular order.
void enclose() {
  bool used[VX][2 * K] = {};
  int faces = 0, edges = 0;
  vector<V> ext;
  for (int i = 0; i < n + L; i++)
    for (int t = 0; t < 2 * M; t++) {
      if (dests[i][t] < 0 || used[i][t])
        continue;
      ++faces;
      V arc;
      int u = i, d = t;
      do {
        ++edges;
        used[u][d] = true;
        if (u >= n)
          arc.push_back(u - n);
        u = dests[u][d];
        d = after[u][d];
      } while (u != i || d != t);
      if (!arc.empty()) {
        reverse(arc.begin(), arc.end());
        ext.push_back(arc);
      }
    }
  if (int(ext.size()) != leftCnt || n + L - edges / 2 + faces != 2 * leftCnt)
    return;
  ++systems;
  auto fix = [](V a) {
    rotate(a.begin(), min_element(a.begin(), a.end()), a.end());
    return a;
  };
  if (ext.size() == 1) {
    closeFaces(fix(ext[0]));
    return;
  }
  set<V> all;
  function<void(const V &, int)> add = [&](const V &p, int rem) {
    if (!rem) {
      all.insert(fix(p));
      return;
    }
    EACH(i, rem) {
      V a = ext[i];
      for (int j = 0; j < int(a.size()); j++) {
        for (int k = 0; k < int(p.size()); k++) {
          V v = p;
          v.insert(v.begin() + k, a.begin(), a.end());
          add(v, rem ^ (1 << i));
        }
        rotate(a.begin(), a.begin() + 1, a.end());
      }
    }
  };
  add(ext[0], (1 << leftCnt) - 2);
  for (const V &p : all)
    closeFaces(p);
}
// Compare signs in every triangle of cuts. The positions of the three
// contacts determine the relative signs of all three determinants.
int meet[K][K], loc[K][VX];
struct Check {
  int pivot, i, j;
};
vector<Check> triples;
constexpr int NN = K * (K - 1) / 2;
int pairidx(int i, int j) {
  if (i > j)
    swap(i, j);
  return j * (j - 1) / 2 + i;
}
struct Pattern {
  V rays;
  int flag, val;
};
vector<Pattern> patterns[VX];
int firstAt[K];
// Dart 2*i follows cut i in its chosen direction. Dart 2*i+1 is
// its reverse. At a crossing the opposing rays must alternate.
void initRot() {
  for (int i = 0; i < M; ++i)
    fill_n(meet[i], M, -1);
  for (int i = 0; i < M; i++) {
    firstAt[i] = -1;
    for (int t = 0; t < n; t++) {
      if ((ev[t].e >> i) & 1) {
        firstAt[i] = t;
        break;
      }
    }
  }
  for (int t = 0; t < n; t++) {
    V a;
    int inc = ev[t].x | ev[t].e;
    for (int i = 0; i < M; i++)
      if (inc >> i & 1) {
        for (int j = 0; j < M; j++)
          if (j != i && (inc >> j & 1))
            meet[i][j] = t;
        if (ev[t].x >> i & 1) {
          a.push_back(2 * i);
          a.push_back(2 * i + 1);
        } else
          a.push_back(2 * i + int(firstAt[i] != t));
      }
    patterns[t].clear();
    do {
      V q;
      for (int d : a)
        if (ev[t].x >> (d / 2) & 1)
          q.push_back(d);
      int p = pop(ev[t].x);
      bool ok = true;
      for (int j = 0; j < p; j++)
        if (q[j] != (q[j + p] ^ 1))
          ok = false;
      if (!ok)
        continue;
      Pattern z{a, 0, 0};
      for (int i = 0; i < M; i++)
        if (ev[t].x >> i & 1) {
          int ofs = int(find(a.begin(), a.end(), 2 * i) - a.begin());
          bool ccw = true;
          for (int h = 1; h < (int)a.size(); h++) {
            int d = a[(h + ofs) % a.size()], j = d / 2;
            if (j == i) {
              ccw = false;
              continue;
            }
            int bit = 1 << pairidx(i, j);
            bool pos = ccw ^ bool(d & 1) ^ (j < i);
            if (z.flag & bit)
              assert(bool(z.val & bit) == pos);
            z.flag |= bit;
            if (pos)
              z.val |= bit;
          }
        }
      patterns[t].push_back(z);
    } while (next_permutation(a.begin() + 1, a.end()));
  }
  triples.clear();
  for (int i = 0; i < M; i++)
    for (int j = 0; j < M; j++)
      if (j != i && meet[i][j] >= 0)
        for (int k = j + 1; k < M; k++) {
          if (k == i || meet[i][k] < 0 || meet[j][k] < 0 || meet[i][k] == meet[i][j])
            continue;
          triples.push_back({i, j, k});
        }
}
int root[NN], sgn[NN];
// root and sgn describe equalities between signs of determinants.
// root[i] names the common sign variable, sgn[i] says to invert it.
bool linkPair(int u, int v, int inv) {
  inv ^= sgn[u] ^ sgn[v];
  u = root[u];
  v = root[v];
  if (u == v)
    return !inv;
  for (int t = 0; t < NN; t++)
    if (root[t] == v) {
      root[t] = u;
      sgn[t] ^= inv;
    }
  return true;
}
bool prepareSigns() {
  for (int k = 0; k < NN; k++) {
    root[k] = k;
    sgn[k] = 0;
  }
  // The eight-cell run is small enough to skip triangle pruning.
  if (F == 8)
    return true;
  for (auto [i, j, k] : triples) {
    int e = meet[j][k];
    int inv =
        (loc[j][e] < loc[j][meet[i][j]]) ^ (loc[k][e] < loc[k][meet[i][k]]) ^ (i > j) ^ (i > k);
    if (!linkPair(pairidx(i, j), pairidx(i, k), inv))
      return false;
  }
  return true;
}
long long ordersTried = 0, consistent = 0, locrot = 0;
void rot(int t, int flag = 0, int val = 0) {
  if (t == n) {
    ++locrot;
    enclose();
    return;
  }
  for (const auto &z : patterns[t]) {
    int f = flag, v = val;
    bool ok = true;
    EACH(q, z.flag) {
      int bit = 1 << root[q];
      bool above = bool(z.val >> q & 1) ^ sgn[q];
      if ((f & bit) && bool(v & bit) != above) {
        ok = false;
        break;
      }
      f |= bit;
      if (above)
        v |= bit;
    }
    if (!ok)
      continue;
    int last = z.rays.back();
    for (int d : z.rays) {
      after[t][d ^ 1] = last;
      last = d;
    }
    rot(t + 1, f, v);
  }
}
void systemsForOrder() {
  ++ordersTried;
  if (!prepareSigns())
    return;
  ++consistent;
  for (int i = 0; i < n + L; i++)
    fill(dests[i], dests[i] + 2 * M, -1);
  int idx = 0;
  for (int i = 0; i < M; i++) {
    auto &a = w[i];
    int u = a[0];
    if (u == -1)
      u = n + idx++;
    for (int j = 1; j < int(a.size()); j++) {
      int v = a[j];
      if (v == -1)
        v = n + idx++;
      dests[u][2 * i] = v;
      dests[v][2 * i + 1] = u;
      u = v;
    }
  }
  assert(idx == L);
  for (int i = 0; i < n + L; i++)
    comp[i] = -1;
  leftCnt = 0;
  function<void(int)> label = [&](int i) {
    comp[i] = leftCnt;
    for (int j = 0; j < 2 * M; j++)
      if (dests[i][j] >= 0 && comp[dests[i][j]] < 0)
        label(dests[i][j]);
  };
  for (int i = n; i < n + L; i++) {
    if (comp[i] < 0) {
      label(i);
      ++leftCnt;
    }
    for (int j = 0; j < 2 * M; j++)
      if (dests[i][j] >= 0) {
        after[i][j ^ 1] = j;
        leaves[i - n] = j;
      }
  }
  for (int i = 0; i < n; i++) {
    if (comp[i] < 0)
      return;
  }
  rot(0);
}
void ordered(int k) {
  if (k == M) {
    systemsForOrder();
    return;
  }
  assert(k >= 0 && k < K);
  V inside, tips;
  for (int i = 0; i < n; i++) {
    if ((ev[i].x >> k) & 1)
      inside.push_back(i);
    if ((ev[i].e >> k) & 1)
      tips.push_back(i);
  }
  while (tips.size() < 2)
    tips.push_back(-1);
  do {
    if (tips[0] < 0 &&
        lexicographical_compare(inside.rbegin(), inside.rend(), inside.begin(), inside.end()))
      continue;
    w[k] = inside;
    w[k].insert(w[k].begin(), tips[0]);
    w[k].push_back(tips[1]);
    for (int j = 0; j < (int)w[k].size(); j++)
      if (w[k][j] >= 0)
        loc[k][w[k][j]] = j;
    ordered(k + 1);
  } while (next_permutation(inside.begin(), inside.end()));
}
// At an interior vertex with k cuts going through, add k-1 to
// F-1-M. Each negative unit uses at least three pairs. Reaching
// the target is not a stopping condition. More events may fit.
void enumeration(int st, Mask used, Mask a, Mask b, int rem) {
  int free = M * (M - 1) / 2 - pop(used);
  if (rem > free || -3 * rem > free)
    return;
  if (rem == 0 && !ev.empty()) {
    n = int(ev.size());
    int best[20], cur[20];
    assert(n <= 10);
    for (int j = 0; j < n; j++)
      best[j] = (ev[j].x << M) | ev[j].e;
    bool canonical = true;
    for (const auto &perm : perms) {
      for (int j = 0; j < n; j++)
        cur[j] = (perm[ev[j].x] << M) | perm[ev[j].e];
      sort(cur, cur + n);
      if (lexicographical_compare(cur, cur + n, best, best + n)) {
        canonical = false;
        break;
      }
    }
    if (canonical) {
      ++graphs;
      blocked = used;
      L = 2 * M - pop(a) - pop(b);
      initRot();
      ordered(0);
    }
  } else if (rem == 0 && ev.empty()) {
    n = 0;
    L = 2 * M;
    blocked = 0;
    graphs++;
    initRot();
    ordered(0);
  }
  if (!free)
    return;
  for (int i = st; i < int(choices.size()); i++) {
    Event t = choices[i];
    if ((t.pairs & used) || (t.e & b))
      continue;
    Mask aa = a | t.e, bb = b | (a & t.e);
    if (pop(aa) + pop(bb) > 2 * M - 3)
      continue;
    ev.push_back(t);
    enumeration(i + 1, used | t.pairs, aa, bb, rem - pop(t.x) + 1);
    ev.pop_back();
  }
}
// Positive controls: choose four of five tiles between concentric pentagons.
// The side numbers here encode directions only. Inner pentagon edges are
// parallel to outside edges, so they can use the same direction constants.
void controls() {
  M = 5;
  initD();
  for (int v : {1, 2}) {
    for (int count : {2, 3}) {
      F = 4 * count;
      fill_n(corner, VX, -1);
      for (int i = 0; i < 5; i++)
        corner[1 + 5 * (count - 1) + i] = i;
      for (int c = 0; c < count; c++)
        for (int f = 0; f < 4; f++) {
          int q = 4 * c + f, i = (f + v * c) % 5, j = (i + 1) % 5;
          int a = 1 + 5 * c + i, b = 1 + 5 * c + j;
          if (!c)
            paths[q] = {{0, a, 1 + i}, {a, b, 6 + i}, {b, 0, -1 - j}};
          else
            paths[q] = {
                {a - 5, a, 1 + i}, {a, b, 6 + i}, {b, b - 5, -1 - j}, {b - 5, a - 5, -6 - i}};
          sizes[q] = static_cast<int>(paths[q].size());
        }
      assert(match());
      // Pretend every inner triangle contains a pentagon diagonal.
      // That makes a valid grouping impossible.
      for (int j = 0; j < 5; j++)
        corner[1 + j] = (2 * j) % 5;
      assert(!match());
    }
  }
  Basis b{};
  assert(b.add(Row{6, 0, 0, 0, 0, 5}));
  assert(b.add(Row{4, 0, 0, 0, 0, 0}));
  assert(b.add(Row{2, 0, 0, 0, 0, -5}));
  assert(!b.add(Row{2, 0, 0, 0, 0, -4}));
  nrpart = nrposs = nrcover = 0;
}
int main(int argc, char **argv) {
  controls();
  if (argc != 2) {
    cerr << "Use 8 or 12 for the number of cells, or test for the controls.\n";
    return 1;
  }
  string input = argv[1];
  if (input == "test") {
    cout << "Controls passed\n";
    return 0;
  }
  if (input != "8" && input != "12")
    return 1;
  F = stoi(input);

  V ord(M);
  iota(ord.begin(), ord.end(), 0);
  do {
    array<int, 32> p{};
    for (int mask = 0; mask < (1 << M); mask++) {
      EACH(i, mask) p[mask] |= 1 << ord[i];
    }
    perms.push_back(p);
  } while (next_permutation(ord.begin(), ord.end()));
  for (int x = 0; x < 1 << M; x++)
    for (int e = 0; e < 1 << M; e++) {
      int s = x | e;
      if ((x & e) || pop(s) < 2 || (!x && pop(s) < 3))
        continue;
      choices.push_back({x, e, Mask(edgeMask(s))});
    }
  enumeration(0, 0, 0, 0, F - 1 - M);
  cout << "Cuts " << M << ", cells " << F << "\n"
       << graphs << " interior junction lists\n"
       << ordersTried << " line orders, " << consistent << " after orientation tests\n"
       << locrot << " rotation systems, " << systems << " planar with leaves outside\n"
       << orders << " circular tip orders\n"
       << borders << " gap assignments, " << stars << " choices of split corners\n"
       << surv << " simple boundary encodings before the diameter test\n"
       << nrposs << " encodings after checking individual cells\n"
       << nrcover << " encodings with a grouping\n"
       << nrpart << " ordered groupings tried\n"
       << "No direction system survives\n";
}
