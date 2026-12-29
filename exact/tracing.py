#!/usr/bin/env python3
"""Verify continuous pen paths and prove the minimum number of paths.

Unless no_retrace is true, pen paths may backtrack. They use the same four motions as the direct
stencils. The standard rule permits only interior seams. The optional
outline variant also permits tracing over the five exterior sides.
"""
from collections import defaultdict
from itertools import combinations
from math import lcm
from pathlib import Path
import json
import sys
from verify import K, O, ONE, add, cross, mirror, point, require, rotate, sides, sub, verify
from minimum import bits, interval, merge, minimum, options


def contacts(segments):
    """Group the maximal legal intervals by contact, even at just one point."""
    scale = lcm(*(x.denominator for pair in segments for v in pair
                  for u in v for x in (u.a, u.b)))

    def integer(p):
        return tuple(K(int(u.a*scale), int(u.b*scale)) for u in p)

    pairs = [(integer(a),integer(b)) for a,b in segments]
    boxes = [[min(a[j],b[j]) for j in (0,1)]+[max(a[j],b[j]) for j in (0,1)]
             for a,b in pairs]
    zero = K(0,0)

    def straddles(a,b,c,d):
        dx = sub(b,a)
        p, q = cross(dx,sub(c,a)), cross(dx,sub(d,a))
        return not ((p<zero and q<zero) or (zero<p and zero<q))

    for i,j in combinations(range(len(pairs)),2):
        r,s = boxes[i],boxes[j]
        if r[2]<s[0] or s[2]<r[0] or r[3]<s[1] or s[3]<r[1]:
            continue
        if straddles(*pairs[i],*pairs[j]) and straddles(*pairs[j],*pairs[i]):
            yield i,j


def groups(segments):
    graph = [set() for _ in segments]
    for i,j in contacts(segments):
        graph[i].add(j)
        graph[j].add(i)
    labels = [0]*len(graph)
    next_id = 1
    for i in range(len(graph)):
        if not labels[i]:
            labels[i]=next_id
            queue=[i]
            for u in queue:
                for v in graph[u]:
                    if not labels[v]:
                        labels[v]=next_id
                        queue.append(v)
            next_id *= 2
    return labels


def paths_needed(data, outline):
    # A continuous path lies in one component of the legal drawing. Its
    # full component can replace it without introducing any wrong seam.
    # Conversely a connected finite union of intervals can be walked.
    strokes, rows = options(data, outline)
    labels = groups(strokes)
    cover = set()
    for row in rows:
        mask = 0
        for bit in bits(row):
            mask |= labels[bit.bit_length()-1]
        cover.add(mask)
    return minimum(tuple(sorted(cover)))


def union(pairs):
    result = defaultdict(list)
    for a,b in pairs:
        l,x,y = interval(a,b)
        result[l].append((x,y))
    return {l:merge(v) for l,v in result.items()}


def no_overlap(pairs):
    """A crossing is permitted. A repeated positive-length interval is not."""
    runs = defaultdict(list)
    for a,b in pairs:
        line,x,y = interval(a,b)
        runs[line].append((x,y))
    for items in runs.values():
        items.sort()
        for (_,hi),(lo,_) in zip(items,items[1:]):
            require(hi<=lo, 'the path retraces a line')


def check(data, drawing):
    pivot = point(data['center'])
    outer = list(sides([rotate((ONE,O),i) for i in range(5)]))

    def copies(pairs):
        for a,b in pairs:
            for k in (0, data['rotation_steps']):
                u = add(rotate(sub(a,pivot),k),pivot)
                v = add(rotate(sub(b,pivot),k),pivot)
                yield u,v
                yield mirror(u),mirror(v)

    variant = drawing['outline']
    require(type(variant) is bool,'outline flag must be Boolean')
    lines = outer if variant else []
    master = [(point(a),point(b)) for a,b in data['strokes']]
    expected = union(lines+list(copies(master)))
    result = []
    for raw in drawing['paths']:
        points = [point(v) for v in raw]
        require(len(points)>1, 'empty path')
        result += list(zip(points,points[1:]))
    once = drawing.get('no_retrace',False)
    require(type(once) is bool,'no_retrace flag must be Boolean')
    if once:
        no_overlap(result)
    require(expected == union(lines+list(copies(result))), 'wrong seam coverage')
    count = sum(map(len,union(result).values()))
    require(count == drawing['segments'], 'incorrect straight segment count')
    needed = paths_needed(data, variant)
    require(needed == len(drawing['paths']), 'path count is not optimal')
    return needed, count


if __name__ == '__main__':
    folder = Path(__file__).resolve().parent
    files = [Path(v) for v in sys.argv[1:]] or sorted(folder.glob('paths-*.json'))
    require(files, 'no path certificates found')
    for name in files:
        doc = json.loads(name.read_text())
        data = json.loads((name.parent / (doc['layout']+'.json')).read_text())
        verify(data)
        for item in doc['variants']:
            n,s = check(data,item)
            mode = 'outline permitted' if item['outline'] else 'interior only'
            motion = 'no retracing' if item.get('no_retrace') else 'retracing permitted'
            total = sum(len(v)-1 for v in item['paths'])
            print('PASS',name.name,mode,'minimum paths',n,'segments',s,'moves',total,motion)
