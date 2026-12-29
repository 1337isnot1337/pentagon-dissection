"""Check reverse unit propagation with explicit clause indices.

Support the addition-only, positive-hint subset of LRAT. Clauses are numbered
from one. Every proof line is "next_id literals 0 reason_ids 0".
"""
import gzip


def check(n, original, lines):
    db = [None]
    for c in original:
        if any(not 0 < abs(v) <= n for v in c):
            raise ValueError("bad input literal")
        db.append(tuple(dict.fromkeys(c)))

    finished = False
    for step, line in enumerate(lines, 1):
        if finished:
            raise ValueError("data after proof")
        fields = list(map(int, line.split()))
        if not fields or fields[0] != len(db) or fields[-1] != 0:
            raise ValueError(f"malformed step {step}")
        end = fields.index(0)
        row = fields[1:end]
        refs = fields[end+1:-1]
        if not refs or any(not 0 < abs(v) <= n for v in row):
            raise ValueError(f"missing hints or invalid literal at step {step}")

        # Assume the proposed clause is false.
        true = {-v for v in row}
        if true.intersection(row):
            raise ValueError("tautological clause")
        for i, ref in enumerate(refs):
            if not 0 < ref < len(db):
                raise ValueError(f"invalid clause reference at step {step}")
            unit = 0
            for v in db[ref]:
                if -v not in true:
                    if unit or v in true:
                        raise ValueError(f"clause {ref} is not unit or false at step {step}")
                    unit = v
            if unit:
                true.add(unit)
            elif i != len(refs)-1:
                raise ValueError(f"unused hints at step {step}")
            else:
                break  # Every literal of this earlier clause is false.
        else:
            raise ValueError(f"no contradiction at step {step}")
        db.append(tuple(dict.fromkeys(row)))
        finished = not row

    if not finished:
        raise ValueError("proof does not end with the empty clause")
    return step


def replay(problem, path):
    with gzip.open(path, "rt", encoding="ascii") as lines:
        return check(len(problem.names), problem.clauses, lines)
