"""Check one case file against an ASCII STL rendered by OpenSCAD.

Case directives, one per line:
  manifold                      closed, edge-manifold, single connected solid
  bbox X0 Y0 Z0 X1 Y1 Z1 TOL     axis-aligned bounds within TOL
  volume V REL                   enclosed volume within relative tolerance REL
  genus G                        number of through-holes (handles) of the solid
  inside X Y Z / outside X Y Z   point membership by ray parity
Prints CASE_COMPLETE when every directive holds.
"""
import sys


def load(path):
    verts, index, tris = [], {}, []
    tri = []
    with open(path) as f:
        for line in f:
            parts = line.split()
            if parts[:1] == ["vertex"]:
                key = tuple(parts[1:4])
                if key not in index:
                    index[key] = len(verts)
                    verts.append(tuple(float(v) for v in key))
                tri.append(index[key])
                if len(tri) == 3:
                    if len(set(tri)) == 3:
                        tris.append(tuple(tri))
                    tri = []
    if not tris:
        sys.exit("no triangles in model")
    return verts, tris


def edges_of(tris):
    count = {}
    for a, b, c in tris:
        for u, v in ((a, b), (b, c), (c, a)):
            count[(u, v)] = count.get((u, v), 0) + 1
    return count


def components(tris):
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b, c in tris:
        parent[find(b)] = find(a)
        parent[find(c)] = find(a)
    return len({find(v) for t in tris for v in t})


def volume(verts, tris):
    s = 0.0
    for a, b, c in tris:
        (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = verts[a], verts[b], verts[c]
        s += x1 * (y2 * z3 - z2 * y3) - y1 * (x2 * z3 - z2 * x3) + z1 * (x2 * y3 - y2 * x3)
    return abs(s) / 6.0


def inside(verts, tris, p):
    d = (0.5718, 0.6421, 0.5106)  # skewed so the ray avoids edges and vertices
    hits = 0
    for a, b, c in tris:
        v0, v1, v2 = verts[a], verts[b], verts[c]
        e1 = [v1[i] - v0[i] for i in range(3)]
        e2 = [v2[i] - v0[i] for i in range(3)]
        h = [d[1] * e2[2] - d[2] * e2[1], d[2] * e2[0] - d[0] * e2[2], d[0] * e2[1] - d[1] * e2[0]]
        det = sum(e1[i] * h[i] for i in range(3))
        if abs(det) < 1e-12:
            continue
        s = [p[i] - v0[i] for i in range(3)]
        u = sum(s[i] * h[i] for i in range(3)) / det
        if u < 0 or u > 1:
            continue
        q = [s[1] * e1[2] - s[2] * e1[1], s[2] * e1[0] - s[0] * e1[2], s[0] * e1[1] - s[1] * e1[0]]
        v = sum(d[i] * q[i] for i in range(3)) / det
        if v < 0 or u + v > 1:
            continue
        if sum(e2[i] * q[i] for i in range(3)) / det > 1e-9:
            hits += 1
    return hits % 2 == 1


def main(stl, case):
    verts, tris = load(stl)
    for n, line in enumerate(open(case), 1):
        w = line.split()
        if not w:
            continue
        op, args = w[0], [float(x) for x in w[1:]]
        if op == "manifold":
            count = edges_of(tris)
            bad = [e for e, k in count.items() if k != 1 or count.get((e[1], e[0])) != 1]
            if bad:
                sys.exit(f"line {n}: mesh is not closed and manifold ({len(bad)} bad edges)")
            if components(tris) != 1:
                sys.exit(f"line {n}: model is not a single connected solid")
        elif op == "bbox":
            lo = [min(v[i] for v in verts) for i in range(3)]
            hi = [max(v[i] for v in verts) for i in range(3)]
            tol = args[6]
            if any(abs(g - e) > tol for g, e in zip(lo + hi, args[:6])):
                sys.exit(f"line {n}: bounds {lo} {hi} differ from {args[:6]}")
        elif op == "volume":
            got = volume(verts, tris)
            if abs(got - args[0]) > args[1] * args[0]:
                sys.exit(f"line {n}: volume {got:.1f} differs from {args[0]:.1f}")
        elif op == "genus":
            chi = len(verts) - len(edges_of(tris)) // 2 + len(tris)
            got = (2 * components(tris) - chi) // 2
            if got != int(args[0]):
                sys.exit(f"line {n}: genus {got} differs from {int(args[0])}")
        elif op in ("inside", "outside"):
            if inside(verts, tris, args) != (op == "inside"):
                sys.exit(f"line {n}: point {w[1:]} should be {op} the solid")
        else:
            sys.exit(f"line {n}: unknown directive {op}")
    print("CASE_COMPLETE")


if __name__ == "__main__":
    main(*sys.argv[1:])
