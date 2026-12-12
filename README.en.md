# Interactive Math Visualizer

<p align="center"><img src="docs/shots/C14.gif" width="500" alt="Conic sections: drag e from 0.2 to 1.8, PF÷d stays equal to e"></p>

<p align="center">
  <b>Drag, rotate, move a slider — a line of live numbers tells the student: the quantity you thought would change, didn't.</b><br>
  <sub>MIT · zero dependencies · 36 single-file demos · works offline ｜ <a href="README.md">中文</a></sub>
</p>

<p align="center"><sub>This English page may lag behind the <a href="README.md">Chinese original</a> — when in doubt, trust the Chinese one.</sub></p>

---

## Try it online

**<https://clara-zcy.github.io/interactive-math-visualizer/demos/>**

36 demos, click and play. No install, no network needed.

### Three English samples

Start here. These three are fully in English and cover the three interaction models:

| Demo | Drag / move | What it shows |
|---|---|---|
| [C14 · Conic sections unified](https://clara-zcy.github.io/interactive-math-visualizer/demos/C14.html) | slider `e` | ellipse → parabola → hyperbola, while PF ÷ d stays equal to `e` |
| [E2 · Plane cutting a cube](https://clara-zcy.github.io/interactive-math-visualizer/demos/E2.html) | slider `d`, or drag to rotate | the cross-section goes triangle → hexagon → triangle |
| [C24 · Binomial distribution](https://clara-zcy.github.io/interactive-math-visualizer/demos/C24.html) | slider `n` | bar height **is** probability, and they always sum to 1 |

> The other 33 demos and all documentation are in Chinese — this skill is built for Chinese
> high-school math teaching. The three above exist so that non-Chinese readers can judge the
> interaction quality without reading Chinese.

## What this is

A set of interactive demos for **high-school mathematics**. Each demo is a single `.html` file:
the student drags a point or moves a slider, and a live readout shows that something they expected
to change stays constant.

It is also an **AI skill**. Drop this repository into `~/.codebuddy/skills/` (or `~/.claude/skills/`
for Claude Code) and the model can generate demos in the same style for arbitrary problems, driven by
31 kernel cards plus one 3D engine.

## Three examples

| | Drag | What should be discovered |
|---|---|---|
| <img src="docs/shots/C24.png" width="250"> | `n`, `p` | The bar shape keeps changing, but **the area always sums to 1**; bar height is a density, not a count |
| <img src="docs/shots/C21.png" width="250"> | the tangent point | Where `f` climbs, `f′` crosses zero — **both panels share one scale** |
| <img src="docs/shots/E2.png" width="250"> | section parameter `d` | The section goes triangle → hexagon → triangle; **the edge count only depends on how many edges the plane cuts** |

## Coverage

31 kernel cards + 5 solid-geometry demos, grouped by textbook module:

| Module | IDs | Count | Representative |
|---|---|---|---|
| Functions & sets | C01–C06 | 6 | graph transformations, bisection, Venn diagrams |
| Trigonometry | C07–C10 | 4 | unit circle, y=A·sin(ωx+φ), law of cosines, auxiliary angle |
| Vectors · complex · analytic geometry | C11–C16 | 6 | dot-product projection, complex multiplication = rotate + scale, **distance-to-focus over distance-to-directrix = e** |
| Sequences & calculus | C17–C21 | 5 | geometric series, tangent sweeping a curve, Riemann sums, f and f′ linked |
| Probability | C22–C28 | 7 | two dice, binomial, normal 3σ, expectation as centroid, conditional probability |
| Statistics & counting | C29–C31 | 3 | least squares, χ² independence, Pascal's triangle |
| Solid geometry | D1, E1–E4 | 5 | rotatable polyhedra, three views, cube sections, body-diagonal angle, circumsphere |

Each card has 9 fields: `insight / free parameter / sliders / readout slots / residual type / misconception / pitfalls / code`.
The **misconception** field records how students most likely get it wrong — that is the real value here,
and every demo prints it at the bottom of the page.

The full list of all 36 demos — ID, file, and topic — is in [`demos/README.md`](demos/README.md): one screen, enough to tell whether tomorrow's lesson already has one.

## Install as a skill

```bash
git clone https://github.com/clara-zcy/interactive-math-visualizer.git \
  ~/.codebuddy/skills/interactive-math-visualizer
```

Two hard requirements:

1. `SKILL.md` must sit at the root of the directory;
2. the directory name must equal the frontmatter `name: interactive-math-visualizer` — a `-v2` style
   suffix makes some platforms report a name mismatch and refuse to load.

`~/.codebuddy/skills` is the skills directory of your platform (Claude Code uses `~/.claude/skills`).
Verify: `ls ~/.codebuddy/skills/interactive-math-visualizer/references/ | wc -l` should print `12`.

> Do not copy `SKILL.md` alone — **all the code lives in `references/`**. Without them the model can only
> guess from memory.

**Trigger phrases**: "make an interactive demo", "a draggable graph", "a rotatable solid",
"move a slider and watch", "locus of a moving point", "single-file html demo".

## Quality: self-test plus a visual baseline

Every demo supports `?selftest=1`: it pushes each slider to both ends, sweeps the sampling range, and
catches NaN / Infinity / degenerate readouts / reset drift, printing `PASS` / `FAIL` / `WARN` at the top.

```bash
# syntax
perl -0777 -ne 'print $1 if /<script>(.*?)<\/script>/s' demos/C14.html > /tmp/a.js && node --check /tmp/a.js
# zero external references (must be 0)
grep -cE 'src="http|href="http|@import|url\(http' demos/C14.html
# self-test
chromium --headless --disable-gpu --no-sandbox --virtual-time-budget=2500 \
  --dump-dom "file://$PWD/demos/C14.html?selftest=1" | grep -A1 'id="selftest"'
```

**The self-test only checks readouts — it cannot see a wrong or missing drawing.** In the last review,
9 of the 36 demos had all four readouts correct while the figure was wrong. That is why `demos/` doubles
as a **visual baseline** rather than a nice-to-have sample. Details in [`VERIFY.md`](VERIFY.md).

## Repository layout

```
SKILL.md                 entry point: criterion, load protocol, 11 hard contracts, budgets, 7-step flow
references/              12 files, routed by ID; a single task loads 900–1000 lines
├── 00-routing.md        keywords → ID, textbook module → ID, priorities
├── 10-2d-core.md        2D skeleton (runnable, includes ?selftest=1)
├── 11–16-kernel-*.md    31 kernel cards, C01–C31
├── 20-3d-core.md        3D engine (vertex/face tables, projection, shading)
├── 21-3d-variants.md    E1 three views / E2 section / E3 space vectors / E4 circumsphere
├── 30-quality.md        check commands, 9-point manual list, failure gallery
└── 40-formulas.md       formula sheet, degenerate cases, number formatting
demos/                   36 verified demos + index.html (browsable catalogue)
docs/shots/              screenshots used by the README
scripts/check_skill.py   structural check (used by CI)
```

Trade-off: `SKILL.md` is read in full on every task, so **it contains no code**; code is fetched by ID.
A typical task reads 4–6 files, about 900–1000 lines.

## A trade-off: slower, not fewer lines

Some feedback says generating one demo takes several minutes. It could be compressed; it isn't. The 350–500 lines per page are what the content needs — readout row, residual row, misconception paragraph, each takes its space. Cut to 200 lines and it runs twice as fast, but the readouts are gone, the residual is gone, and what is left is an animation that looks alive and proves nothing.

What can be improved is **how much gets loaded**: at most 3 references per run (~900–1000 lines) rather than all 12 at once. The model's own inference speed is outside what this repo controls.

## Known limitations

- Sphere surfaces are 12-meridian wireframes, **no hidden-surface removal** — good for "does the sphere contain the vertices", not for solid-looking renders
- Cylinders and cones use n=28 approximation; volume readouts differ from 2π by ~0.1% and are marked "≈"
- Visualisation shows consistency, it does **not** prove theorems; class (a) residuals are tautologies and must never be called "verified"
- In dark mode some `fill-opacity .18–.22` fills have weak contrast (outlines remain visible)
- Purely symbolic manipulation, counting tricks and quantifier structure should not be visualised; `SKILL.md` §6 says so

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). The most welcome contribution is **reporting a wrong figure** —
the self-test cannot catch those, only human eyes can.

## AI involvement

This repository is a **human–AI collaboration**, divided roughly as follows:

- **Knowledge framework and teaching judgement** (author): which problems deserve a figure, what the
  invariant is for each card, when to decline, how each misconception is phrased, what counts as accepted.
- **Implementation of code and prose** (AI-assisted): first drafts of all 36 demos, the skeletons and
  kernel code in `references/`, documentation cleanup and wording.
- **Verification** (author + tooling): the author runs every page, drags, pushes each slider to both ends
  and checks that the readouts match the figure; `?selftest=1` does the numerical regression; screenshots
  are inspected one by one.

Tooling can show that "the numbers did not blow up"; it cannot show that "the figure is drawn correctly".
The nine "all four readouts right, figure wrong" cases in [`VERIFY.md`](VERIFY.md) §3 are exactly what the
human pass caught. If you find an error, please open an issue — that is worth more than any disclaimer.

## License

[MIT](LICENSE).
