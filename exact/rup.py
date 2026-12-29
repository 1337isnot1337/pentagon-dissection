"""Check a sequence of reverse unit propagation steps, with no deletions.

Use signed integers for literals. A proof ends with the empty clause.
No solver or external package is needed.
"""


class Database:
    def __init__(self, n):
        self.n = n
        self.units = []
        self.inconsistent = False
        # Index by signed literal. Indices -n through -1 occupy the last n slots.
        self.watch = [[] for _ in range(2 * n + 1)]

    def add(self, row):
        c = list(dict.fromkeys(row))
        if any(not 0 < abs(t) <= self.n for t in c):
            raise ValueError("literal out of range")
        if not c:
            self.inconsistent = True
        elif len(c) == 1:
            self.units.append(c[0])
        else:
            self.watch[c[0]].append(c)
            self.watch[c[1]].append(c)

    def follows(self, row):
        """Try to derive a conflict from the formula and the negation of row."""
        if self.inconsistent:
            return True
        true = bytearray(2 * self.n + 1)
        pending = self.units + [-x for x in row]
        for x in pending:  # Derived units join the end of this queue.
            if true[-x]:
                return True
            if true[x]:
                continue
            true[x] = 1
            bucket = self.watch[-x]
            i = 0
            while i < len(bucket):
                c = bucket[i]
                if c[0] == -x:
                    c[0], c[1] = c[1], c[0]
                # c[1] just became false. Try to move this watch.
                other = c[0]
                if true[other]:
                    i += 1
                    continue
                for j in range(2, len(c)):
                    if not true[-c[j]]:
                        c[1], c[j] = c[j], c[1]
                        self.watch[c[1]].append(c)
                        bucket[i] = bucket[-1]
                        bucket.pop()
                        break
                else:
                    # All literals except possibly other are false.
                    if true[-other]:
                        return True
                    pending.append(other)
                    i += 1
        return False


def check(n, clauses, lines):
    """Return the number of verified steps, or raise ValueError on failure."""
    db = Database(n)
    for row in clauses:
        db.add(row)
    finished = False
    for i, line in enumerate(lines, 1):
        if finished:
            raise ValueError("data after empty clause")
        row = list(map(int, line.split()))
        if not row or row.pop() != 0 or any(not 0 < abs(t) <= n for t in row):
            raise ValueError(f"malformed step {i}")
        if not db.follows(row):
            raise ValueError(f"no unit propagation conflict at step {i}")
        db.add(row)
        finished = not row
    if not finished:
        raise ValueError("missing empty clause")
    return i
