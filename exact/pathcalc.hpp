// Compile once for an entire line family. The exact elementary intervals (edges)
// are the adjacent cell pairs on the full pentagon. A direct stroke can run
// exactly where one of these intervals and its rotation are both active.
// Their mirrors are then active by symmetry. A candidate is a whole such run.
struct Covers {
  using Clause = vector<int>;
  using System = vector<Clause>;
  struct Arc {
    int first, second, prev, start, finish;
  };
  struct Position {
    int edge;
    Clause offers;
  };
  map<Point, int> vertex;
  int index(Point p) { return vertex.emplace(p, int(vertex.size())).first->second; }
  vector<Arc> arcs;
  vector<Position> positions;
  map<Line, vector<int>> on;
  vector<Edge> edges;

  void add(Edge e) {
    on[e.l].push_back(edges.size());
    edges.push_back(e);
  }

  void prepare() {
    // Overlay the two subdivisions, then project each common interval
    // back onto the four positions where it could draw a seam.
    using Event = pair<int, int>;
    map<Line, map<K, vector<Event>>> events;
    auto span = [&](Edge e, int index) {
      K x = e.l.pos(e.a), y = e.l.pos(e.b);
      if (y < x)
        swap(x, y);
      events[e.l][x].push_back({index, 1});
      events[e.l][y].push_back({index, -1});
    };
    for (int i = 0; i < int(edges.size()); ++i)
      span(edges[i], -i - 1);
    for (const auto &[l, ids] : on) {
      int prev = -1;
      Point last;
      for (int i : ids) {
        Edge r = edges[i].moved(2);
        if (!on.count(r.l))
          continue;
        auto order = [&](Point a, Point b) { return r.l.pos(a) < r.l.pos(b); };
        if (order(r.b, r.a))
          swap(r.a, r.b);
        vector<pair<Point, int>> pieces;
        for (int j : on.at(r.l)) {
          auto t = edges[j];
          if (order(t.b, t.a))
            swap(t.a, t.b);
          Point a = max(r.a, t.a, order), b = min(r.b, t.b, order);
          if (!order(a, b))
            continue;
          a = movept(a, -1);
          b = movept(b, -1);
          if (l.pos(b) < l.pos(a))
            swap(a, b);
          pieces.emplace_back(a, j);
          pieces.emplace_back(b, -1);
        }
        if (pieces.size() > 2 && l.pos(pieces[2].first) < l.pos(pieces.front().first)) {
          for (size_t k = 0; k < pieces.size(); k += 2)
            swap(pieces[k], pieces[k + 1]);
          reverse(pieces.begin(), pieces.end());
        }
        for (size_t k = 0; k < pieces.size(); k += 2) {
          auto [a, j] = pieces[k];
          auto b = pieces[k + 1].first;
          test(j >= 0 && l.pos(a) < l.pos(b), "unordered subintervals");
          int id = arcs.size();
          arcs.push_back({i, j, last == a ? prev : -1, index(a), index(b)});
          last = b;
          prev = id;
          for (int f = 0; f < 4; f++)
            span(Edge(a, b).moved(f), id);
        }
      }
    }
    for (auto &[l, checkpoints] : events) {
      multiset<int> active;
      for (auto &[x, events_at_x] : checkpoints) {
        if (!active.empty()) {
          test(*active.begin() < 0 && (active.size() == 1 || *next(active.begin()) >= 0),
               "bad row");
          positions.push_back({-*active.begin() - 1, Clause(next(active.begin()), active.end())});
        }
        for (auto [i, k] : events_at_x) {
          if (k > 0)
            active.insert(i);
          else
            active.erase(active.find(i));
        }
      }
      test(active.empty(), "unfinished sweep");
    }
  }

  // A solution must use one member of each clause. Apply forced choices,
  // discard supersets and split independent systems before branching.
  static int solve(System rows) {
    if (rows.empty())
      return 0;
    sort(rows.begin(), rows.end(), [](const Clause &a, const Clause &b) {
      if (a.size() != b.size())
        return a.size() < b.size();
      return a < b;
    });
    rows.erase(unique(rows.begin(), rows.end()), rows.end());
    System req;
    set<int> force;
    for (const auto &r : rows) {
      if (r.size() == 1)
        force.insert(r[0]);
      bool drop = false;
      for (int i : r)
        if (force.count(i))
          drop = true;
      if (drop)
        continue;
      for (const auto &z : req) {
        if (z.size() >= r.size())
          break;
        if (includes(r.begin(), r.end(), z.begin(), z.end())) {
          drop = true;
          break;
        }
      }
      if (!drop)
        req.push_back(r);
    }
    if (req.empty())
      return force.size();
    // Keep a single representative for equivalent columns. A stroke whose
    // rows are a subset of another stroke's rows is also unnecessary.
    map<int, Clause> by_id;
    for (int k = 0; k < int(req.size()); ++k)
      for (int i : req[k])
        by_id[i].push_back(k);
    set<int> drop;
    for (const auto &[i, rows_i] : by_id)
      for (int j : req[rows_i.front()]) {
        if (i == j)
          continue;
        const auto &rows_j = by_id.at(j);
        if (rows_j.size() < rows_i.size())
          continue;
        if (rows_j.size() == rows_i.size() && i < j)
          continue;
        if (includes(rows_j.begin(), rows_j.end(), rows_i.begin(), rows_i.end())) {
          drop.insert(i);
          break;
        }
      }
    if (!drop.empty()) {
      for (auto &r : req) {
        r.erase(remove_if(r.begin(), r.end(), [&](int i) { return drop.count(i); }), r.end());
        test(!r.empty(), "required stroke removed");
      }
      return int(force.size()) + solve(std::move(req));
    }
    set<int> part(req.front().begin(), req.front().end());
    auto match = [&](const Clause &a) {
      for (int i : a)
        if (part.count(i))
          return true;
      return false;
    };
    size_t old;
    do {
      old = part.size();
      for (const auto &r : req)
        if (match(r))
          part.insert(r.begin(), r.end());
    } while (old != part.size());
    System left, right;
    for (const auto &r : req)
      (match(r) ? left : right).push_back(r);
    int best = left.size();
    for (int j : left.front()) {
      System rest;
      for (const auto &r : left)
        if (!binary_search(r.begin(), r.end(), j))
          rest.push_back(r);
      best = min(best, 1 + solve(std::move(rest)));
    }
    return int(force.size()) + best + solve(std::move(right));
  }
  int paths(const vector<char> &uses, bool border) const {
    int n = int(uses.size());
    auto cut = [&](int i) { return i < n ? bool(uses[i]) : border; };
    vector<int> parent(vertex.size(), -1);
    auto root = [&](int i) {
      if (parent[i] == -1)
        return -1;
      while (i != parent[i]) {
        parent[i] = parent[parent[i]];
        i = parent[i];
      }
      return i;
    };
    vector<int> map(arcs.size(), -1);
    for (int i = 0; i < int(arcs.size()); i++) {
      auto &a = arcs[i];
      if (!cut(a.first) || !cut(a.second))
        continue;
      if (parent[a.start] < 0)
        parent[a.start] = a.start;
      if (parent[a.finish] < 0)
        parent[a.finish] = a.finish;
      parent[root(a.finish)] = root(a.start);
      map[i] = a.start;
    }
    for (int &j : map)
      if (j >= 0)
        j = root(j);
    System grouped;
    Clause candidates;
    for (auto &p : positions)
      if (p.edge < n && uses[p.edge]) {
        candidates.clear();
        for (int a : p.offers)
          if (map[a] >= 0)
            candidates.push_back(map[a]);
        if (candidates.empty())
          return -1;
        sort(candidates.begin(), candidates.end());
        candidates.erase(unique(candidates.begin(), candidates.end()), candidates.end());
        if (grouped.empty() || grouped.back() != candidates)
          grouped.push_back(candidates);
      }
    return solve(std::move(grouped));
  }
  int minimum(const vector<char> &cut) const {
    vector<int> ids(arcs.size(), -1);
    int n = 0;
    for (int i = 0; i < int(arcs.size()); i++) {
      const auto &[a, b, prev, start, finish] = arcs[i];
      if (a < int(cut.size()) && b < int(cut.size()) && cut[a] && cut[b])
        ids[i] = (prev >= 0 && ids[prev] >= 0) ? ids[prev] : n++;
    }
    System rows;
    Clause row;
    for (const auto &[e, options] : positions)
      if (e < int(cut.size()) && cut[e]) {
        row.clear();
        for (int i : options)
          if (ids[i] >= 0 && (row.empty() || row.back() != ids[i]))
            row.push_back(ids[i]);
        if (row.empty())
          return -1;
        if (rows.empty() || row != rows.back())
          rows.push_back(row);
      }
    return solve(std::move(rows));
  }
};
