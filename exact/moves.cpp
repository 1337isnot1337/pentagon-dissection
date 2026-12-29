// C++17 accelerator for single.py. Each edge is an atomic interval.
// The input is a graph with line labels and a list of required hit sets.
// Counts all edge sets meeting the requirements with at most two odd
// vertices. Outputs admissible, connected, lower bound and closed counts.
#include <algorithm>
#include <bitset>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
namespace {
constexpr int N = 256;
using Mask = bitset<N>;
struct Edge {
  int u, v, line;
};
int n, m;
Edge edges[N];
vector<int> incident[N];
vector<Mask> cycles;
vector<Mask> check_at[N];
long long candidates = 0, connected = 0, circuits = 0;
int least = 0;
int read(int lo, int hi) {
  int v;
  if (!(cin >> v) || v < lo || v > hi)
    throw runtime_error("input outside the expected range");
  return v;
}
struct Sets {
  int p[N], count;
  explicit Sets(int active) : count(active) { iota(p, p + m, 0); }
  int find(int v) {
    while (p[v] != v) {
      p[v] = p[p[v]];
      v = p[v];
    }
    return v;
  }
  void merge(int u, int v) {
    u = find(u);
    v = find(v);
    if (u != v) {
      p[u] = v;
      --count;
    }
  }
};
void score(const Mask &active, bool closed) {
  ++candidates;
  Sets sets(active.count());
  int runs = sets.count;
  // Union consecutive collinear atoms. At a vertex, two selected atoms
  // on one line continue through. A single one is a run endpoint.
  for (int x = 0; x < n; ++x) {
    int first_tip = -1, pending = -1;
    auto endpoint = [&](int i) {
      if (first_tip == -1)
        first_tip = i;
      else
        sets.merge(first_tip, i);
    };
    for (int i : incident[x]) {
      if (!active[i])
        continue;
      if (pending != -1 && edges[pending].line == edges[i].line) {
        sets.merge(pending, i);
        --runs;
        pending = -1;
      } else {
        if (pending != -1)
          endpoint(pending);
        pending = i;
      }
    }
    if (pending != -1)
      endpoint(pending);
  }
  // K maximal straight runs connected at endpoints only form C groups.
  // Each split adds one move and can join its run to at most one group
  // already ending at that point. Hence K+C-1 moves are necessary.
  int bound = runs + sets.count - 1;
  // Allow turns at all intersections to test connectivity.
  for (int x = 0; x < n; ++x) {
    int first = -1;
    for (int i : incident[x])
      if (active[i]) {
        if (first == -1)
          first = i;
        else
          sets.merge(first, i);
      }
  }
  if (sets.count != 1)
    return;
  ++connected;
  if (closed)
    ++circuits;
  if (least == 0 || bound < least)
    least = bound;
}
void walk(Mask picked, int j, bool closed) {
  for (const Mask &row : check_at[j])
    if ((picked & row).none())
      return;
  if (j == int(cycles.size())) {
    score(picked, closed);
    return;
  }
  walk(picked, j + 1, closed);
  walk(picked ^ cycles[j], j + 1, closed);
}
void prove() {
  n = read(2, N - 1);
  m = read(1, N - 1);
  int k = read(1, 10000);
  for (int i = 0; i < m; i++) {
    Edge &e = edges[i];
    e = {read(0, n - 1), read(0, n - 1), read(0, m - 1)};
    if (e.u == e.v)
      throw runtime_error("zero length edge");
    incident[e.u].push_back(i);
    incident[e.v].push_back(i);
  }
  for (int i = 0; i < n; i++) {
    auto &a = incident[i];
    sort(a.begin(), a.end(), [](int x, int y) { return edges[x].line < edges[y].line; });
    for (int j = 2; j < int(a.size()); j++)
      if (edges[a[j - 2]].line == edges[a[j]].line)
        throw runtime_error("overlapping atoms");
  }
  Mask fixed;
  vector<Mask> rows;
  for (int i = 0; i < k; i++) {
    int len = read(1, m);
    Mask r;
    for (int j = 0; j < len; j++)
      r.set(read(0, m - 1));
    if (r.count() == 1)
      fixed |= r;
    else
      rows.push_back(r);
  }
  Mask odd, need, tree;
  for (int i = 0; i < m; i++)
    if (fixed[i]) {
      odd.flip(edges[i].u);
      odd.flip(edges[i].v);
    }
  // For each vertex find the edge mask of a forest path to the root, using
  // only optional edges. need records the rooted components with odd demand.
  int root[N];
  fill(root, root + n, -1);
  Mask path[N];
  for (int v = 0; v < n; v++)
    if (root[v] == -1) {
      root[v] = v;
      vector<int> q{v};
      for (size_t j = 0; j < q.size(); j++) {
        int u = q[j];
        if (odd[u])
          need.flip(v);
        for (int i : incident[u])
          if (!fixed[i]) {
            int w = edges[i].u ^ edges[i].v ^ u;
            if (root[w] == -1) {
              root[w] = v;
              path[w] = path[u];
              path[w].set(i);
              q.push_back(w);
              tree.set(i);
            }
          }
      }
    }
  Mask base = fixed;
  for (int i = 0; i < n; i++)
    if (odd[i])
      base ^= path[i];
  // A spanning forest gives one correction for each feasible endpoint pair.
  // Non-tree edges give a basis for all parity-preserving changes.
  for (int i = 0; i < m; i++)
    if (!tree[i] && !fixed[i]) {
      Mask c = path[edges[i].u] ^ path[edges[i].v];
      c.set(i);
      cycles.push_back(c);
    }
  if (cycles.size() > 24)
    throw runtime_error("outside the supplied examples");
  sort(cycles.begin(), cycles.end(), [](const Mask &a, const Mask &b) { return a.count() > b.count(); });
  // Check each row only after its last variable cycle has been decided.
  for (Mask r : rows)
    if ((r & fixed).none()) {
      int j = cycles.size();
      while (j > 0 && (r & cycles[j - 1]).none())
        --j;
      check_at[j].push_back(r);
    }
  if (need.none())
    walk(base, 0, true);
  for (int i = 0; i < n; i++)
    for (int j = 0; j < i; j++) {
      Mask residual;
      residual.flip(root[i]);
      residual.flip(root[j]);
      if (residual == need)
        walk(base ^ path[i] ^ path[j], 0, false);
    }
  cout << candidates << " " << connected << " " << least << " " << circuits << "\n";
}
} // namespace
int main() {
  try {
    prove();
  } catch (const exception &e) {
    cerr << e.what() << "\n";
    return 1;
  }
}
