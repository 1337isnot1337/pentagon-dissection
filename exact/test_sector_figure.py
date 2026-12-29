"""Match the three panels of Sectors.svg to the independently checked 168 template."""
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

from verify import add, mirror, point, require, rotate, sub, verify


def screen(p, center_x):
    # The complex plane is drawn with positive real up and positive imaginary right.
    def value(k):
        return float(k.a) + float(k.b)*(math.sqrt(5)-1)/2
    u, v = map(value, p)
    theta = 2*math.pi/5
    return complex(center_x + 294*v*math.sin(theta), 405 - 294*(u+v*math.cos(theta)))


def compare(drawing, expected):
    pending = list(expected)
    for segment in drawing:
        a, b = segment
        for index, (x, y) in enumerate(pending):
            if min(max(abs(a-x), abs(b-y)), max(abs(a-y), abs(b-x))) < 0.00001:
                pending.pop(index)
                break
        else:
            raise ValueError(f"unexpected SVG stroke {segment}")
    require(not pending, "missing SVG stroke")


def main():
    folder = Path(__file__).resolve().parent
    path = folder.parent / "figures" / "Sectors.svg"
    if not path.exists():
        path = folder / "Sectors.svg"
    data = json.loads((folder / "168.json").read_text())
    require(verify(data)["interior_segments"] == 168, "incorrect certificate")
    c = point(data["center"])

    def image(p, i):
        if i >= 2:
            p = add(c, rotate(sub(p, c), data["rotation_steps"]))
        return mirror(p) if i % 2 else p

    template = [tuple(map(point, s)) for s in data["strokes"]]
    placed = [(image(a, i), image(b, i)) for a, b in template for i in range(4)]
    panels = {321: [], 963: [], 1641: []}
    for shape in ET.parse(path).getroot().iter("{http://www.w3.org/2000/svg}path"):
        if shape.get("stroke-width") not in ("2.5", "5", "3.55"):
            continue
        for line in shape.get("d").split("M")[1:]:
            a, b = [complex(*map(float, v.split(","))) for v in line.split()]
            cx = min(panels, key=lambda x: abs(x - a.real))
            panels[cx].append((a, b))
    for cx, strokes in panels.items():
        expected = placed if cx == 1641 else template
        compare(strokes, [(screen(a, cx), screen(b, cx)) for a, b in expected])
        print(f"PASS {len(strokes)} strokes in the panel at x = {cx}")


if __name__ == "__main__":
    main()
