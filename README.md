# Erdős Problem #620: a(18) = 8 and a(19) = 9 in OEIS A403071

A403071 is the Erdős–Rogers function f_{3,4}(n): the minimum, over K4-free graphs on n vertices, of the largest
number of vertices that induce a triangle-free subgraph. OEIS lists n = 1..17 (…, a(15) = a(16) = a(17) = 8).

**New term: a(18) = 8.**

* **Upper bound, a(18) ≤ 8.** `graph_18_9_8.txt` is an 8-regular graph on 18 vertices with 72 edges. It has no K4,
  and every set of 9 vertices contains a triangle, so its largest triangle-free induced subgraph has 8 vertices.
  Checked by `verify2.py` (brute force over all 4-sets and all C(18,9) = 48,620 nine-sets) and by `verify.py`
  (branch-and-bound search for the largest triangle-free set). Both run in about a second.
* **Lower bound, a(18) ≥ 8.** Deleting vertices keeps a graph K4-free, so a(n) is nondecreasing and
  a(18) ≥ a(17) = 8 (OEIS). Our SAT runs also reproduce a(15) ≥ 8 directly (every K4-free graph on 15 vertices has a
  triangle-free set of 8: UNSAT for every maximum degree).

So the upper bound is a self-contained certificate; the lower bound rests on the OEIS terms.

## Second term: a(19) = 9 (computer-assisted, no proof certificate)

* **Upper bound, a(19) ≤ 9.** Add an isolated vertex to the 18-vertex graph above: still K4-free, largest
  triangle-free set 9.
* **Lower bound, a(19) ≥ 9.** Every K4-free graph on 19 vertices has a triangle-free set of 9 vertices. SAT: the same
  encoding (`sat_any.py`, solver chosen by the environment variable `SOLVER`) is UNSAT for n = 19, s = 9 and every
  maximum degree d = 1..8, with **two solvers**: CaDiCaL 1.9.5 (d = 8 took 40 minutes) and Glucose 4 (d = 8 took
  3 h 20 min). Logs are the `log_*.txt` files. A maximum degree of 9 or more is impossible for a counterexample, because a
  neighbourhood is triangle-free; degree 0 is trivial.
* **Encoding.** Vertex 0 has maximal degree d with neighbours 1..d; all degrees ≤ d (sequential counter); no K4;
  every 9-set contains a triangle (triangle variables imply their three edges); implied clauses: every 8-set of
  non-neighbours of 0 contains a triangle. Symmetry breaking: rows of consecutive vertices inside each block
  {1..d} and {d+1..n−1} are lexicographically ordered (Codish–Miller–Prosser–Stuckey argument, valid for the
  transpositions inside a block).
* **Checks.** A separate Claude instance reviewed the encoding (verdict: sound), reran d = 1..5 and confirmed that
  the same encoding reproduces OEIS a(7..14) both ways (UNSAT at s = a(n), SAT at s = a(n)+1). There are **no DRAT
  proofs**: the lower bound rests on trusting the two solvers.

## How a(18) was found

`sat_save.py` (pysat with CaDiCaL 1.9.5): variables for the edges, clauses forbidding K4 and forcing a triangle in
every 9-set, split by the maximum degree d of the graph (vertex 0 has neighbours 1..d; d ≤ 8 since a neighbourhood is
triangle-free and has at most 8 vertices). d = 3..7 are UNSAT; d = 8 is SAT and gave the graph above (about 16 minutes).
Run: `python sat_save.py 18 9 8`. The search is not needed to check the result.

## Edge list

```
0-1 0-2 0-3 0-4 0-5 0-6 0-7 0-8 1-6 1-7 1-8 1-14 1-15 1-16 1-17 2-5 2-7 2-8 2-10 2-11 2-12 2-13 3-4 3-8 3-9 3-12 3-13
3-16 3-17 4-7 4-9 4-10 4-11 4-14 4-15 5-6 5-9 5-11 5-13 5-15 5-17 6-9 6-10 6-12 6-14 6-16 7-11 7-12 7-14 7-17 8-10
8-13 8-15 8-16 9-11 9-13 9-14 9-16 10-11 10-12 10-15 10-16 11-16 11-17 12-13 12-14 12-17 13-14 13-15 14-15 15-17 16-17
```

## Scope and credits

This is a new term of a sequence, not progress on the growth rate asked in Problem 620 (see Morris, Sahasrabudhe and
Verstraëte, arXiv:2607.16118, as reported). Sequence: Seiichi Manyama (OEIS, Dec 2026). The SAT search and the checks
were done with Claude (Anthropic), an AI model, for backlands420; a separate Claude instance wrote its own checker from
scratch and confirmed the graph (no K4, 8-regular, 0 triangle-free 9-sets).
