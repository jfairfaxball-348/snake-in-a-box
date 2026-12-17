# S028 — Operation Linked Halves (next-session prompt, ready to execute)

**Repository:** https://github.com/jfairfaxball-348/snake-in-a-box
**Branch:** `s027-lower-bound`, at its head (the S027 commit; parent `c82539f` on `main`). If the owner has merged it, use `main`. Do not touch `main`, `formal/`, `LICENSE` or the Palomar package without explicit owner approval.

**Read first:**
- AGENTS.md, including the S027 owner authorization.
- README.md.
- research/S027_OPERATION_PROJECTION_LIFT.md: the starting checkpoint, with Theorem 1, the exact tables and the certificates.
- research/OPEN_QUESTIONS.md (S027 section), research/THEOREM_REGISTER.md (S027) and research/CORRECTIONS.md.
- For upper-bound context only: research/S009_OPERATION_JOINT_FACE_CLOSURE.md.

**State at start:**
- 191 <= s(9) <= 240 (edges). The lower bound is Orland et al. (arXiv:2607.15270). The upper bound is the repository's S009 proof, kernel-certified in S025; Leaps in Bounds still lists 247. The best known Q9 coil is 192.
- S027 proved the Projection Theorem: a Q9 snake is the same thing as a simple path P in Q8 plus a non-consecutive set D of doubled positions such that every chord of P avoids D and skips an odd number of D positions. The length is |P| + |D| − 1.
- All published 190/191/192-coil objects are exact local optima for windows of 44–50 vertices. Symmetric snake ansätze lose by Q7, whereas coil doubling is lossless for Q4–Q7.
- No 192-snake exists in the repository.

**Objective (principal outcome):** construct and verify a 192-edge snake in Q9, so that s(9) >= 192. Failing that, prove structural theorems that sharply restrict where a 192-snake can live, and turn them into an exhaustive, mathematically reduced search. Every session must also advance the general theory (s(n) and its relation to c(n)).

**Mathematical tasks (pursue several and combine):**
1. **Reproduce S027.** In `research/verification/s027/`, run `python fetch_inputs.py` and then `bash run_all.sh`; it needs cargo, python and gh. Confirm every log matches the S027 report: tables, certificates, 0 validation mismatches.
2. **Projection-Theorem structure theory.** Let c be the number of uses of the least-used coordinate in a 192-snake, so c <= 21.
   - For c = 1, 2, 3, derive necessary conditions on the chord structure of P. Example: for c = 2, every chord crosses exactly one of the two cuts.
   - Obtain upper bounds for each c using s(8) = 98 and the Q8 linear-forest structure. Prove, or exactly refute, statements such as "c_min = 1 implies L <= 191".
   - Analyse the projection along the most-used coordinate (c >= 22) in the same way.
3. **The c = 1 problem.** Compute the exact P1(n) = max |F| + |G| over pairs of Q_n snakes sharing one endpoint and otherwise disjoint, for n <= 6, and compare with s(n+1). Find the deficit pattern. Then aim for 193 total vertices in Q8: the best known is 96 + 95, and the Q10 record is a c = 1 pair of Q9 snakes, 190 + 188 edges.
4. **Coil doubling in Q8 and the 194-coil.**
   - Determine C(7) exactly, i.e. whether some 96-coil in Q8 is two-period σ-symmetric. Use stronger admissible bounds: σ-orbit pairs, parity, subcube capacity. Exhibit a witness or give the exact class maxima.
   - Analyse the defect-2 condition a 194-coil doubling in Q9 would need. A 194-coil gives a 192-snake.
5. **Snake-versus-coil mechanism.** Optimal Q7/Q8 snakes are not local modifications of coils (S027 §6.4). Find the global mechanism that gives s(n) = c(n) + 2 for n = 7, 8. Prove a general lemma, or construct the Q9 analogue relative to the 192-coil.
6. **Stronger exact local certificates.** Add sharper admissible bounds (subcube capacity, square-occupancy) to `sib`. Extend the record-191 interior windows to >= 60, the two-end retraction to >= 60 and the coil-cut windows to >= 72, with full completion logs.
7. **Bank certificates (only with owner approval to download** `record_snakes.csv.zip` **from Math-AI-Caltech/Snake-in-the-Box; it is 16.7 MB and has no licence file).** Run the exact interior (<= 44) and end (<= 24) certificates on all 131 191-classes and all 1,042 190-classes. Note that a +2 interior gain on a 190 gives 192 directly.

**Verification:**
- Every claimed snake: run `sib verify` and an independent Python check, give the transition sequence, and check it independently along all 9 coordinates with `projection_check.py`.
- Every exhaustive claim: the run must complete with no abort; validate the tool against brute force on small dimensions.
- Distinguish proved results, computational certificates, heuristic attempts and conjectures. Refresh Leaps in Bounds and minortriad before claiming any record. Use edge convention throughout.

**Deliverables:**
- A numbered report `research/S028_OPERATION_LINKED_HALVES.md` with derivations, checks, negative results and barriers.
- Code and logs under `research/verification/s028/`.
- Updated THEOREM_REGISTER, OPEN_QUESTIONS, LOG and CORRECTIONS, and a new self-contained NEXT.md prompt.
- A commit on the lower-bound branch.
- The final chat response must contain the next-session prompt. No external contact or submission without owner approval.
