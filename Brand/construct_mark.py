"""The Linktree mark: an outbound-link arrow, Quinde-cut (Design logic/LOGO-BIBLE.md, way B).

Idea: "Linktree is a link that takes you out, so it reads as an arrow pointing up and to the right."

Facets, largest first (areas after the 13-unit gap follow the Quinde chain phi^2, phi):
- head: a right triangle in the top-right corner, legs 377 (corners (233, 0), (610, 0), (610, 377));
- shaft_upper, shaft_lower: the shaft leaves the head's long edge between (377, 144) and (466, 233) and runs
  down-left towards the canvas edges at (0, f1) and (f2, 610). It is cut by the vertical lattice lines
  x = 233 and x = 55, so every cut corner keeps x on a lattice line whatever f1 and f2 are.
The two free values f1 and f2 (each sliding along a canvas-edge lattice line) are solved for the chain.

    python3 Brand/construct_mark.py        (from the linktree repo) writes Brand/
"""
import os
import sys

sys.path.insert(0, os.path.expanduser("~/Documents/GITHUB/Design logic/logo-kit"))
from quinde_kit import PHI, chain_report, cut_gap, export, lattice_report, solve

HERE = os.path.dirname(os.path.abspath(__file__))
CHAIN = [PHI ** 2, PHI]
P1, P2 = (377, 144), (466, 233)   # where the shaft meets the head's long edge (x - y = 233)
CUT, END = 233, 55                # the vertical lattice lines that cut the shaft


def at_x(p, q, x):
    t = (x - p[0]) / (q[0] - p[0])
    return (x, p[1] + t * (q[1] - p[1]))


def build(f1, f2):
    F1, F2 = (0, f1), (f2, 610)
    c1, c2 = at_x(P1, F1, CUT), at_x(P2, F2, CUT)
    e1, e2 = at_x(P1, F1, END), at_x(P2, F2, END)
    return {"head": [(233, 0), (610, 0), (610, 377)],
            "shaft_upper": [P1, P2, c2, c1],
            "shaft_lower": [c1, c2, e2, e1]}


v = solve(build, start={"f1": 521, "f2": 89}, bounds={"f1": (401, 641), "f2": (-31, 209)}, chain=CHAIN)
facets = build(**v)
print("free coordinates:", {k: round(x, 2) for k, x in v.items()})
print("off the lattice:", lattice_report(facets) or "none")
final = cut_gap(facets)
text, ok = chain_report(final, CHAIN)
print(text)
print("chain holds" if ok else "chain does NOT hold")
export(final, HERE, "linktree-mark")
