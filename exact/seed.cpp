// Rebuild a dissection by repeatedly filling just the forced patches.
// Usage: pass one seed table on stdin. stdout is read by verify.py.
// --frames adds every source patch on stderr. No target or ranks are inputs.
#define main construct_by_rank
#include "construct.cpp"
#undef main

int number(int lo, int hi) {
  int x;
  test(bool(cin >> x) && x >= lo && x <= hi, "integer outside the seed format");
  return x;
}
Shape read_patch(bool more = false) {
  int den = number(1, DEN);
  test(DEN % den == 0, "unsupported denominator");
  int n = number(1, 300);
  Shape parts;
  for (int i = 0; i < n; ++i) {
    Loop v;
    int m = number(3, 128);
    for (int j = 0; j < m; ++j) {
      Point p{{number(-10000, 10000), number(-10000, 10000)}, {number(-10000, 10000), number(-10000, 10000)}};
      v.push_back(p * K{DEN / den});
    }
    Shape piece = shape(v);
    test(area2(piece).sign() != 0, "degenerate boundary");
    parts = juxtapose(parts, piece);
  }
  if (!more) {
    string extra;
    test(!(cin >> extra), "trailing data");
  }
  // Negative cycles are holes. The total winding on both sides of each
  // oriented boundary interval must be zero or one.
  Shape result = overlay({&parts}, [](const auto &x) {
    test(x[0] == 0 || x[0] == 1, "invalid seed winding");
    return x[0] != 0;
  });
  test(area2(result).sign() > 0, "empty seed");
  return result;
}
// Count joined collinear runs, ignoring only the five outer edges.
int strokes(const Shape &s) {
  set<Line> exterior;
  for (auto &e : pentagon())
    exterior.insert(e.l);
  map<Line, map<K, int>> delta;
  for (auto &e : s)
    if (!exterior.count(e.l)) {
      auto a = e.l.pos(e.a), b = e.l.pos(e.b);
      if (b < a)
        swap(a, b);
      delta[e.l][a]++;
      delta[e.l][b]--;
    }
  int count = 0;
  for (auto &[line, ends] : delta) {
    int active = 0;
    for (auto &[where, change] : ends) {
      if (!active && change > 0)
        count++;
      active += change;
    }
  }
  return count;
}
#ifndef SEED_FUNCTIONS_ONLY
int main(int argc, char **argv) {
  try {
    bool frames = argc == 2 && string(argv[1]) == "--frames";
    test(argc == 1 || frames, "expected --frames or no argument");
    setup_angles();
    Shape seed = read_patch();
    Plan space;
    Shape t;
    int passes = 0;
    for (Shape q = seed;; q = space.forced()) {
      test(!q.empty(), "an unfilled area needs a choice");
      test(passes < 100, "forced pass limit exceeded");
      space.place(q, true);
      if (frames)
        printshape(cerr, q);
      t = juxtapose(t, q);
      if (space.available.empty())
        break;
      ++passes;
    }
    t = clean(t);
    test(area2(t) * K{4} == area2(pentagon()) && same(clean(allfour(t)), pentagon()), "coverage failed");
    if (frames)
      cerr << "0\n";
    else
      cerr << "Starting regions " << components(seed, {}).size() << ", interior strokes " << strokes(seed)
           << ", forced passes " << passes << "\n";
    cout << turn << " " << pivot << "\n";
    printshape(cout, t);
    test(bool(cout), "failed to write the result");
    return 0;
  } catch (const exception &e) {
    cerr << "Error. " << e.what() << "\n";
    return 1;
  }
}
#endif
