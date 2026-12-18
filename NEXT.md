# S029 — Operation Calibration Ladder (next-session prompt, ready to execute)

**Repository:** https://github.com/jfairfaxball-348/snake-in-a-box

**Start from:** branch `claude/elegant-newton-u4d93r` at its head (the S028 commit; parent `a53d753` = S027). Do not touch `main`, `formal/`, `LICENSE`, the frozen S009 <=240 proof, its metadata or the Palomar package. Palomar registration and the arXiv submission of the upper-bound paper are pending.

**Read first:**
- `AGENTS.md`, especially the S027 and S028 owner instructions and compute rules.
- `README.md`.
- `research/S028_OPERATION_STRATEGY_REVIEW.md` (barriers B1–B4).
- `research/S027_OPERATION_PROJECTION_LIFT.md` (Projection Theorem, linked halves, endpoint parity).
- `research/S004_OPERATION_INDEPENDENT_LOCK.md` §1 (the local lemmas where acyclicity and connectivity enter).
- `research/S009_OPERATION_JOINT_FACE_CLOSURE.md`.
- `research/PRIOR_ART_HASHIMOTO.md`.
- `research/THEOREM_REGISTER.md` and `research/CORRECTIONS.md`.

## State at start

**Bounds.**
- Repository: 191 <= s(9) <= 240 edges. Leaps in Bounds lists 191–247.
- c(9) >= 192 (the record coil).
- Exact values (literature):

| n | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| s(n), edges | 2 | 4 | 7 | 13 | 26 | 50 | 98 |
| c(n) | 4 | 6 | 8 | 14 | 26 | 48 | 96 |

As far as this project knows, every value from n = 6 up was settled by exhaustive computer search.

**S027.**
- Projection Theorem: a Q_n snake is a simple path P in Q_(n−1) plus a set D of doubled positions. D has no two consecutive positions. No chord of P touches D, and every chord separates an odd number of D positions.
- Linked halves: if some coordinate is used once, the snake is two Q_(n−1) snakes sharing only an endpoint.
- Endpoint parity.

**S028 barriers** (proved; `research/verification/s028/barriers.py`).
- **B1 (capacity).** Per-subcube maxima never exclude the next length. For n = 5..9 the excluded object has 15, 28, 52, 100 and 193 vertices, against best capacity bounds of 16, 28, 54, 102 and 198. So any proof must couple pieces in different subcubes.
- **B2 (cycle unions).** Q_n contains induced 2-regular subgraphs with 2^(n−1) vertices: disjoint, pairwise non-adjacent 8-coils obtained by a parity lift of a Q4 split into two 8-coils. Arguments that never use acyclicity or connectivity cannot go below 2^(n−1). S009 gets below 256 only through S004's 8-cycle and closed-component lemmas.
- **B3 (coils).** s(9) = 191 forces c(9) = 192. The snake-versus-coil vertex gap (s+1) − c is 0, 0, +1, +3, +3 for n = 4..8. Q5 is the largest gap-0 case below Q9, so it is the structural analogue of s(9) = 191.
- **B4 (single crossing).** Let d_m = 2(s(m)+1) − max(|F|+|G|) over pairs of Q_m snakes sharing only an endpoint. Then d_3..d_5 = 2, d_6 >= 3 and d_7 >= 3. A 192-edge Q9 snake that uses some coordinate once needs d_8 <= 5; the best known pairs give 7.

## Owner rules for this session

Mathematics, not the solver/enumeration route.
- Proofs must be human-readable.
- A finite check may support a stated lemma only if it is in a dimension below the target cube or on a bounded local configuration. It must be validated by an independent brute force and labelled as computer-assisted.
- Brute force may re-confirm a known value but never replace the proof.
- No search for snakes or coils in the target cube. No SAT/ILP, annealing, beam search or open-ended DFS.
- A small exact LP to discover certificate weights is allowed only in task 6, and must be reported as certificate discovery.

## Objective (principal outcome)

- **Main target:** a complete, human-readable proof by contradiction that no 27-edge snake exists in Q6 (s(6) <= 26), with the matching coil bound c(6) <= 26.
- **Warm-up:** the same for Q5, i.e. no 14-edge snake and no 16-coil.
- **Required alongside:** a scalability ledger, and a precise statement of what the scaled argument proves at Q9 for 192 edges.
- **Stretch:** Q7 (no 51-edge snake).

If a rung already has a computer-free proof in the literature, reproduce and dissect it, and move up a rung.

## Tasks (pursue several, combine, red-team)

### 1. Prior art (do first)

Find computer-free proofs, if any, of s(4) = 7, s(5) = 13, c(5) = 14, s(6) = 26, c(6) = 26 and s(7) = 50. Candidates:
- Davies 1965; Danzer–Klee 1967; Douglas 1969; Solov'eva 1987;
- Abbott–Katchalski 1988/91; Snevily 1994; Kochut 1996; Zémor 1997;
- Kinny 2012; Östergård–Pettersson 2015;
- Hashimoto 2026 (Table 2 and closed forms).

Record each value, its method and whether a computer was used.

### 2. Rung Q5 (the gap-0 analogue)

Prove that no 14-edge snake and no 16-coil exist in Q5.

- **Transition counts.** The counts sum to 14, so the least-used coordinate has c_min <= 2.
- **c_min <= 1.** Use linked halves and prove d_4 = 2 by hand. Classify 8-vertex Q4 snakes up to symmetry, and show that two Q4 snakes sharing only an endpoint have at most 14 vertices.
- **c_min = 2.** Project along that coordinate. One layer is a two-component induced linear forest, the other is an induced path, and they are linked at two crossings.
  - First state and prove a crossing-cost lemma from the Projection Theorem: a crossing point has no chords, so its n−3 non-path neighbours in Q_(n−1) lie outside the projected path.
  - Use exact capacities Λ_4(k): the maximum induced linear forest in Q4 with k components, proved by hand.
- **Explain the proof's structure:**
  - say exactly where acyclicity or connectivity enters (B2) and where the endpoints enter (B3);
  - explain why the coil version is tight on the 14-coil.

### 3. Rung Q6 (principal)

Prove that no 27-edge snake exists in Q6 (28 vertices, exactly the B1 tie with two Q5 halves), together with c(6) <= 26.

- The least-used coordinate has c_min <= 4.
- The Q5 rung supplies lemmas, including a stability statement: the structure of Q5 snakes and linear forests near extremal size, proved by hand or by a labelled Q5 check.
- Explain the endpoint gain of +1 over coils.

Lines of attack, to be combined into one proof:
- (a) induction by projection plus stability;
- (b) S003–S009-style local weights at n = 6, with the B2 global lemmas (acyclicity, connectivity, endpoints) made explicit. Can a short hand certificate reach 26?
- (c) transition-word combinatorics: every factor of length >= 2 has at least two letters of odd multiplicity. Use it for gap and repetition bounds and to control c_min.
- (d) direct coupling: show how pieces in adjacent Q5 halves block each other, which B1 says is necessary.

Treat the high-c_min case uniformly in c, because in Q9 c_min can be as large as 21.

### 4. Scalability ledger and the Q9 test

- For every lemma, classify it as one of:
  - dimension-free;
  - needing an exact lower-dimensional input;
  - a case analysis that grows with n.

  Estimate its cost at n = 9.
- State the Q9 analogue at 192 edges and attempt it. Record what it proves: a contradiction; a class exclusion such as "c_min <= k is impossible" or "d_8 >= 6"; or an upper bound below 240. Record the exact barrier where it stops.

### 5. Rung Q7 (stretch)

Show that no 51-edge snake exists in Q7. The gap is +3: snakes beat coils by three vertices there. Identify the endpoint mechanism that any coil-tight argument must account for.

### 6. Baseline

For n = 5..8, tabulate known upper-bound methods against the truth:
- the S004 §5 general inequality;
- Hashimoto's closed forms;
- the classical bounds found in task 1.

Optionally, port the S009 certificate to n = 6 with a small exact LP (certificate discovery only) to measure the local method's gap in a known dimension.

### 7. Red-team

- Give every proof an independent adversarial second derivation.
- Brute-force-check every lemma for n <= 5 where possible.
- The Q6 proof must use no Q6 enumeration.
- Wherever a route stalls, record its exact barrier and pivot within the session.

## Verification

- Use separate labels for proved, computer-assisted, computational and conjectural claims.
- Use the edge convention throughout.
- For every computer-assisted lemma, record:
  - the statement;
  - the script;
  - an independent brute force;
  - the log.
- Make no novelty claim without a prior-art review.
- Refresh Leaps in Bounds and minortriad before stating any bound as a record.

## Deliverables

- `research/S029_OPERATION_CALIBRATION_LADDER.md`, containing:
  - complete proofs;
  - failed routes with their exact barriers;
  - the scalability ledger;
  - the Q9 statement.
- Lemma checks and logs in `research/verification/s029/`.
- Updates to `THEOREM_REGISTER`, `OPEN_QUESTIONS`, `LOG`, `CORRECTIONS`, `MASTER_FINDINGS` and the README status.
- A new self-contained `NEXT.md`: the next rung, or the Q9 attack built from the ledger.
- A commit and push on this session's lower-bound branch.
- The final chat response must contain the next-session prompt.
- No external contact or submission without owner approval.
