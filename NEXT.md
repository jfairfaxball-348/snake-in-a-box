# S032 — Operation Calibration Gaps (prompt for a long-running research agent, ready to execute)

Written at the owner's direction on 20 December 2026 for Meta's Muse agent. The Rigid Halves prompt queued here before is superseded; it is kept in git history (`git show dd1b215:NEXT.md`).

**Repository:** https://github.com/jfairfaxball-348/snake-in-a-box (public). Start from `main` at `dd1b215` or later.

**How to work with the repository.** Treat it as read-only and deliver results to the owner as packages, as you did for 239. Claude audits each package and records it in the repository as a numbered session.

**Owner:** John Fairfax-Ball. The standing rules in `AGENTS.md` apply:
- **Edge convention:** s(n) is the number of edges of a longest snake, and a snake with N vertices has N − 1 edges.
- **Frozen:** never alter the S009 <= 240 proof, `formal/`, the metadata or the Palomar package.
- **No external contact,** posting or submission without the owner's approval.
- **Mathematics first.**

## Where things stand

**Q9.** 191 <= s(9) <= 239.
- 239 is your integrality result on the S012 system. S031 audited it: it is computer-assisted and not Lean-formalised.
- 240 is a Lean theorem, registered in Palomar as PALOMAR-2026-12-19-000064.

**Settled values (edges).**
- s(n) = 1, 2, 4, 7, 13, 26, 50, 98 for n = 1..8.
- c(n) = 4, 6, 8, 14, 26, 48, 96 for n = 2..8 (coils).
- s(7), s(8), c(7) and c(8) are known only from exhaustive computer search; there is no human proof even of s(7) = 50.
- s(n)/2^(n−1) for n = 5..8 is 0.81, 0.81, 0.78 and 0.77, and 191/256 = 0.746 continues the decline.

**Known limits of the existing machinery** (read these before designing anything):
- S028 barriers B1–B5:
  - B1: an argument must couple subcubes;
  - B2: a 256-vertex union of disjoint 8-cycles in Q9 passes every S009 local test except the acyclicity and connectivity ones;
  - B3: settling s(9) = 191 also settles c(9) = 192;
  - B4: the single-crossing loss;
  - B5: the slack at 192 edges.
- S030 Theorem 2.10: no counting refinement of the projection recursion can prove s(7) <= 54, s(8) <= 110 or s(9) <= 222.
- S031:
  - the 239 chain closes with a tightest margin of 0.9997, and raising A <= 2 by 0.0001 breaks it;
  - genuine snakes never exercise 72 of its 220 inequality rows (50 of them load-bearing);
  - genuine complements have average exterior degree about 4.8, against about 2.8 forced at 241 vertices.

**Not known:** how far the S004–S012 machinery, with the S031 integrality step, gets in the settled cubes. That is the first measurement of this programme.

**Read first:**
- `README.md` and `AGENTS.md`;
- `research/S031_OPERATION_INTEGRALITY_AUDIT.md`;
- the S004, S005, S009, S010, S011 and S012 reports;
- `research/verification/verify_s004.py`, `verify_s009.py` and `verify_s012.py`;
- S027–S030 (projection theorem, barriers, calibration ladder, forest recursion);
- `research/CORRECTIONS.md`, `THEOREM_REGISTER.md` and `OPEN_QUESTIONS.md`.

## Objective

Run the repository's existing structure in the settled cubes Q5–Q8, where the answers are known, and measure exactly where each method stops short of the truth. Identify the non-snake configurations that survive in the gap, then attack those gaps with mathematics. Aim at statements valid for all n. Q9 is the test the methods must finally pass, not the place to design them. Any method that is to settle s(9) must first reproduce s(7) = 50 and s(8) = 98.

## Stopping rule (owner's)

Work continuously. Stop only when one of the following is achieved and has passed the self-audit below.
1. **s(9) settled:** matching upper and lower bounds.
2. **An improved bound for s(9):** an upper bound <= 238 edges (for example, excluding 240-vertex snakes), or a lower bound >= 192 edges (an explicit snake, verified).
3. **A qualifying general theorem.** It must be proved for all n (or all n >= n0 with n0 <= 9), be new relative to this repository and the literature, and do at least one of:
   - (a) improve the best known upper or lower bound on s(n) or c(n) for infinitely many n;
   - (b) give an n-general inequality family or structural theorem that, added to the system, strictly lowers the method bound in at least two of Q5–Q8 and holds unchanged in Q9.

These do not stop the work; record them at a checkpoint and continue:
- necessary conditions;
- barrier theorems (proofs that a method cannot reach some bound);
- certificates in a single dimension for values already known;
- a candidate that fails the self-audit.

## Phase A — calibrate (do this first)

**A1. Parametrise by n.** Write a generator for:
- the S004/S005 local potential;
- the S009 opposite-parity exterior-profile system;
- the S010–S012 same-parity system;
- coil versions (no endpoints).

Its inputs are the dimension n, the vertex count N and the case. Replace every n-specific constant by its n-general form, with a written derivation. Examples:
- `m = 9 − r` and `10 − r − c` in `cap_table`;
- `high = r >= 7`;
- the K = (2,8) companion;
- `r == 8` in `g2`;
- the star cut r + K0 + K1 + K2 >= 12;
- the 8-cycle arguments;
- the allowances A <= 2, leafmarks <= 4, closure (2,0) and the `ucomp4` capacity.

If a family has no valid analogue in some dimension, drop it there and say why.

**Regression requirement:** at n = 9 the generator must reproduce `verify_s012.py` (N = 241) and `verify_s009.py` (N = 242) exactly: the same profile list, row coefficients and right-hand sides, checked by hash.

**A2. Measure the bound each method proves.** A method that excludes every N-vertex configuration proves s(n) <= N − 2. Odd N means same-parity endpoints; even N means opposite parity.
- Cover each n = 5..8, each parity case and endpoint-distance subcase (D = 2 / D >= 4 for same parity, D = 3 / D >= 5 for opposite parity), and the coils.
- Find the smallest N excluded (i) by an exact LP/Farkas certificate and (ii) after the S031 integrality chain.
- Report U_LP(n), U_int(n), the truth s(n) (or c(n)) and the gap.
- Include n = 9 (240 and 239). Add n = 10 and 11 if the profile LPs are tractable, to see the trend of U(n)/2^(n−1).

**A3. Add the structural methods to the same table:** the S029 calibration ladder, the S030 projection recursion R_n(k) and the S004 local potential.

**Deliverable:** a calibration table of method × dimension × case, with:
- an exact integer certificate for every "excluded" entry;
- an exact rational witness for every "not excluded" entry.

## Phase B — diagnose each gap

For each n, take every length that is impossible but that the method fails to exclude (those between s(n) and the method bound).
- **B1. Surviving aggregates.** Extract the exact rational LP point, and an integer point where one exists.
- **B2. What object it describes.**
  - In Q5 and Q6, decide by bounded exact checks whether some vertex set of Q_n realises the aggregate, and what it is: a union of cycles (as in B2), a linear forest, a path plus cycles, a set that is not induced, or nothing at all.
  - In Q7 and Q8, argue structurally.
- **B3. Mechanism.** Name the global property the survivor violates: connectedness, acyclicity, coupling between subcubes, endpoint structure or integrality. Check whether the same mechanism recurs across n = 5..8. A mechanism that recurs is the target for Phase C.
- **B4. Stress-test every row in every dimension on genuine snakes.**
  - In Q5, use all snakes (complete enumeration is small).
  - In Q6–Q8, use published extremal and near-extremal snakes and coils, taken from pinned files as in `research/verification/s031/fetch_inputs.sh`.
  - List the rows that are never exercised.

## Phase C — attack the gaps (the main work)

- **C1. Connectivity and acyclicity.** Derive new valid inequalities on the profile aggregate that see that S is a single path. Starting points:
  - per-subcube component counts: each half of a snake is a linear forest (S027 linked halves; the S030 saturation rule and defect identity);
  - GF(2) / cycle-space parity (S002);
  - fibre and face constraints (S001, S008).

  Take the B2 cycle-union mechanism first.
- **C2. Coupling across subcubes.** Build a two-level system: profile aggregates in each half, plus the crossing structure. Calibrate it in Q7 (halves Q6: s(6) = 26, and Λ6(k) partly known from S030) and Q8, then apply it in Q9.
- **C3. Make integrality structural.** Explain why the S031 deletions work: which small classes are forced empty, and why. Try to replace the 283-step chain by a short human-readable family of lemmas. An n-general human proof of the class deletions is a candidate for stop condition 3(b).
- **C4. Promotion loop.** Add each new family in all of Q5–Q8. If a family closes or narrows the gap in two or more settled cubes, promote it to Q9 and test it at N = 240, where excluding gives s(9) <= 238, and at N = 241, to re-prove 239 more simply. If the machinery closes the gap entirely in Q5–Q8, run it in Q9 at once.

## Phase D — the lower side, calibrated

- **D1. What the constructions achieve.** For n = 5..8, record what each repository construction achieves against s(n) and c(n): the S027 projection/lift, linked halves and coil doubling.
- **D2. Decompose the optimal objects.** Apply the S027 Projection Theorem to the published optimal Q7 and Q8 snakes and coils: halves, components, crossings and transition words. Identify the structure the constructions miss (see S027 and S028 B4).
- **D3. Prove a construction theorem** that reproduces the optimal Q7/Q8 values from smaller pieces, and apply it at n = 9. A verified snake of 192 or more edges meets stop condition 2.
  - Data point: s(7) = 2s(6) − 2 and s(8) = 2s(7) − 2, and the same rule would give 194 at n = 9.
  - Extensive searches stop at 191, so treat this as a question, not a hope.

## Phase E — general theory

- **E1. A general bound.** From the A2 trend, conjecture how the method bound behaves in n. Try to prove a parametric family of certificates that gives a bound for all n, and compare it with the best known general bounds. Verify the current literature yourself: Snevily (1994) and Zémor (1997) on the upper side, Abbott–Katchalski and later work on the lower side.
- **E2. A general theorem from the gaps.** Turn any recurring gap mechanism found in B3 into an n-general theorem.

## Compute rules (owner's standing rules, AGENTS.md S028)

Mathematics comes first.

**Allowed:**
- LP/dual discovery over local-profile aggregates in any dimension, provided every claim rests on an exact integer certificate;
- complete enumeration of snakes in Q5;
- bounded exhaustive checks of stated lemmas in Q6 or on bounded local configurations, with the budget stated in advance;
- verification of explicit objects;
- small pinned public witness files.

**Not allowed:**
- snake or coil search in Q7 or above, including Q9;
- SAT or ILP solvers, annealing, beam search and open-ended DFS;
- downloading data banks.

## Self-audit (before any stop, and for every checkpoint claim)

These are the lessons of the S031 audit of 239.
1. **Derivations.** Every row has a written derivation for the exact dimension, parity case and endpoint case in which it is used, and the steps that depend on n are marked. (S031 found the `ucomp4` justification wrong.)
2. **Verifier.** Standard-library Python using only integers. It:
   - rebuilds the system from repository files plus your generator;
   - reads certificates as data only;
   - requires certificate row labels to be a bijection onto the rebuilt rows;
   - maintains the alive sets itself.
3. **Stress tests.** Every row is tested on genuine snakes (B4). Rows that are never exercised are listed and get extra scrutiny.
4. **Necessity.** A family's necessity is shown by deleting it, not by its certificate weight.
5. **Sensitivity.** For each allowance, report how far it can rise before a certificate breaks.
6. **Prior art.** Check the literature and the Leaps in Bounds listing before any novelty claim.
7. **Status labels.** Proved by hand; computer-assisted with an exact certificate; computational evidence; or conjecture.

## Checkpoints (these do not stop the work)

At each milestone, issue a versioned package to the owner and then continue. Milestones are:
- a completed row of the calibration table;
- a newly proved inequality family;
- a diagnosed gap mechanism;
- a barrier.

Each package contains `MANIFEST.sha256`, a README, a report, certificates, verifiers and logs.

## Final deliverable (when a stop condition is met)

A package in the form of the 239 package, containing:
- a report with full derivations;
- the exact certificates, or the explicit snake;
- an independent verifier and a manifest;
- the row-weight and deletion tables;
- the stress tests and the sensitivity table;
- a prior-art note;
- the calibration table to date;
- a list of what remains open.
