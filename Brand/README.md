# Linktree mark

**Idea:** the linktree is a link that takes you out, so the mark is an arrow pointing up and to the right (↗),
cut by the Quinde rules (`Design logic/LOGO-BIBLE.md`, way B: a new subject, Quinde-cut).

| Facet | What it is | Corners | Area after the gap |
|---|---|---|---|
| Head | Right triangle in the top-right corner, legs 377 | (233, 0), (610, 0), (610, 377) | 67 642 |
| Shaft, upper | From the head's long edge (377, 144)–(466, 233) to the cut on x = 233 | edges aimed at (0, 560.04) and (2.98, 610) | 25 837 |
| Shaft, lower | From x = 233 to the end on x = 55 | same edges | 15 968 |

Ratios: head : upper = 2.618 (φ²), upper : lower = 1.618 (φ). Every corner is on a lattice line
(`lattice_report` empty); 13-unit gap on shared edges only; #1030ff (neon / Quinde blue) and white only.

Compared with the Quinde (46 595 / 17 798 / 10 999 / 6 798), this mark has three facets and is about 1.45 times
heavier, so it stays solid at 16 px.

## Files

| File | What it is |
|---|---|
| `construct_mark.py` | The construction; rebuilds and checks everything (`python3 Brand/construct_mark.py`) |
| `mark.json` | The facets after the gap, the source of every other file |
| `linktree-mark.svg` | Single-colour mark on the 610 canvas |
| `linktree-mark-white-on-blue.svg` / `.png` | Press tile, 1024 px, 23.6 % corners, mark at 62 % |
| `linktree-mark-blue-on-white.svg` / `.png` | The inverse |
| `construction.png` | The mark on its lattice |
| `../favicon_io/` | Favicons from `mark.json` (LOGO-SYSTEM.md §5): ICO 16/32/48 and PNG 16/32 at 66 %, Apple touch 180 and Android 192/512 at 52 % |

PNGs are rendered with `Design logic/logo-kit/render_png.swift`.
