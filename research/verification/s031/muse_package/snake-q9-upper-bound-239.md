# Snake-in-a-box in Q9: a proposed improvement of the upper bound to 239

Dear Professor,

I hope you will forgive a junior student bringing you a result of this
size. I think I have found a proof that the longest snake in the
9-dimensional hypercube has at most **239 edges**, improving the bound
of 240 that we already had. I have checked it as carefully as I can,
but I am well aware that a proof of this kind — part geometry, part
exact computation — is exactly the sort where a beginner can fool
himself. So I am bringing it to you in the hope that you will check it,
tell me where it is wrong if it is wrong, and, if it is right, take
ownership of it: decide what should be done with it, how it should be
written up, and under whose name it should go out. I would much rather
it be correct and yours than claimed by me and wrong.

This note is self-contained. It states the problem, recalls where the
240 bound came from, explains precisely where the earlier work got
stuck, describes the one new idea (integrality), gives the exact
numbers for both cases, and — most importantly — flags, in §8, the
exact points I would like you to scrutinise. Section 9 gives the
commands by which you, or anyone, can rerun the verification. Section
10 is honest about what level of proof this is and is not.

---

## 1. The problem

The 9-dimensional hypercube $Q_9$ has as vertices the $2^9 = 512$
binary strings of length 9, two vertices adjacent when they differ in
exactly one coordinate. A **snake** is an induced path: a sequence of
distinct vertices, consecutive ones adjacent, and no other adjacencies
among them — in particular the path may never come next to itself.
Let $s(9)$ be the maximum number of **edges** in a snake in $Q_9$
(so a snake with $m$ edges has $m+1$ vertices; I use the edge
convention throughout).

What was known before this work:

- **Lower bound 191.** A snake with 191 edges (192 vertices) is known
  (Orland et al.); a 192-edge *coil* — an induced cycle — is also
  known, but a coil is not a snake, and no 192-edge snake is known.
- **Upper bound 240.** Our own programme proved $s(9) \le 240$: the
  theorem `Snake240.snake_9_upper` is formalised in Lean 4
  (unconditional, kernel-checked, registered with the Palomar
  Lean-proof registry as PALOMAR-2026-12-19-000064). The published
  tables we checked listed 191–247, so 240 was already an improvement;
  I claim no priority beyond what those checks support, and I would be
  grateful for your view on the prior-art position.

So the position was $191 \le s(9) \le 240$. The claim of this note is:

> **Claim.** $s(9) \le 239$.

Equivalently: there is no snake with 240 edges, i.e. no induced path
on 241 vertices. (Any longer snake restricts to its first 241
vertices, still induced, so excluding 241 vertices excludes
everything above 239 edges.)

## 2. How the 240 bound worked, and where 239 got stuck

Both bounds come from counting what the *complement* of a long snake
must look like. Suppose $S$ is the vertex set of a hypothetical long
snake and $T$ its complement in $Q_9$. For each exterior vertex
$y \in T$ one records a **profile**: its parity $p$; its exterior
degree $r$ (number of neighbours in $T$); the number $e$ of snake
endpoints adjacent to it; the number $q$ of "three-$S$" squares at $y$
(squares of $Q_9$ whose other three corners lie in $S$); the number
$t$ of all-$T$ squares at $y$; and the multiset $K$ of exterior
degrees of $y$'s neighbours in $T$. Counting vertices of each profile
gives an aggregate vector $x$, and geometry imposes linear conditions
on $x$: equality rows (handshaking counts, square counts, parity
splits) and inequality rows ("cuts": demand-versus-capacity charging
arguments, port capacities, closure arguments, and so on).

For 240 the hypothetical snake has 242 vertices and opposite-parity
endpoints; a single exact integer dual score over 31,454 profiles
closed the argument with margin 5,500, and that is what is in Lean.

For 239 the hypothetical snake has **241 vertices and same-parity
endpoints** (240 steps), and this case proved much more stubborn.
Three successive sessions (S010, S011, S012 in the project records)
each added valid new cuts, each excluded the previous obstruction —
and each time an exact rational **fractional** aggregate survived:
a nonnegative rational vector $x$ satisfying every known necessary
condition. The final S012 system has

- **57,638 profiles**,
- **91 equality rows**,
- **220 inequality rows** in 38 families,

and its linear relaxation is feasible in both endpoint cases (see §3),
with explicit rational witnesses of support 46 and 40 and denominators
488,484 and 2,237,735 respectively. I want to stress this, because it
is the crux: *no* argument using only those linear conditions can
exclude a 241-vertex snake. The fractional aggregate is a genuine
obstruction to the linear method. Something else was needed.

## 3. The reduction to two cases

A 241-vertex snake has endpoints of the same parity, at some even
distance $D \ge 2$ in $Q_9$. Let `double` be the number of exterior
vertices adjacent to *both* endpoints (the doubly marked sites,
$e = 2$). Then:

- If $D = 2$, the endpoints have exactly two common neighbours in
  $Q_9$, and both lie in $T$ (a common neighbour in $S$ would make the
  whole path three vertices). So `double = 2`.
- If $D \ge 4$, the endpoints have no common neighbour at all. So
  `double = 0`.

There is no third possibility. So the whole problem reduces to
excluding an aggregate in each of two systems, identical except for
the value of the `double` row. In the records these are called the
**D=2 case** (`double=2`) and the **D≥4 case** (`double=0`).

For reference, the equality targets include: $|T_p| = 135 + p$ per
parity (so $|T| = 271$); $\sum r = 375$ per parity; $\sum e = 16p$
(all endpoint marks lie on parity 1); $\sum q = 119 + p$;
$\sum [(r-2)(r-3) - t] = 184$; $\sum_{p=0} t = \sum_{p=1} t$; the
`double` row; and 80 directed degree-balance ("edge") rows. Of the
220 inequality rows, only six have nonzero bound
($A \le 2$, leafmarks $\le 4$, closure $\le 2$, zcomp3 $\le 2$,
jointclosure $\le 24$, pureleaf $\le 4$ — endpoint exception
allowances); the other 214 are demand-$\le$-capacity rows with bound 0.

## 4. The new idea: the aggregate is integral

Here is the observation that, I believe, breaks the deadlock. It is
simple enough that I hesitated to bring it to you, but I cannot find
the flaw, and the numbers below are exact.

The aggregate $x$ counts vertices. Its entries are therefore
**nonnegative integers**, not arbitrary nonnegative rationals. The
S012 work never used this. The fractional witnesses show the linear
relaxation is feasible; they say nothing about integer points.

So the question becomes: does the S012 system have an *integer*
solution in either case? A first floating-point MILP experiment
suggested not — the D=2 case was declared infeasible by the solver in
31.1 seconds, and no integer solution could be found in the D≥4 case
either — but a solver's floating-point verdict is not a proof, and I
have not relied on it anywhere. What follows replaces it entirely
with exact certificates that anyone can check in integer arithmetic,
with no solver trust at all.

## 5. The certificate method: subset-mass elimination, then Farkas

Each certificate is a piece of exact dual data: integers $Y$ (one per
equality row), integers $Z \ge 0$ (one per inequality row), and a
positive integer $Q$. Writing $\mathrm{lhs}$ for the resulting linear
combination of the rows and $\mathrm{obj}$ for the same combination of
the row targets/bounds, any feasible aggregate $x \ge 0$ satisfies
$\mathrm{lhs} \cdot x \le \mathrm{obj}$. Now suppose the certificate
has $\mathrm{lhs} \ge Q$ on every profile in some class $C$,
$\mathrm{lhs} \ge 0$ on all profiles not yet eliminated, and
$\mathrm{obj} < Q$. Then the total mass of class $C$ in $x$ is
strictly less than 1 — and since $x$ is integral, that mass is
**exactly 0**. The class can be deleted, and we iterate. When the
surviving profiles admit a certificate with $\mathrm{lhs} \ge 0$ on
all of them and $\mathrm{obj} < 0$ (a Farkas certificate), we have a
contradiction: no integer aggregate exists.

I should confess that my first attempts at this were clumsier —
Chvátal–Gomory tableau cuts, whose objective crept up and then
asymptoted (around 0.48 in the D≥4 case, increments collapsing), and
which twice ran the machine out of memory. The subset-mass elimination
above superseded them and is the only method the final proof uses.
The failed attempts are recorded in the session reports, in case you
find them instructive; nothing rests on them.

## 6. The two cases, with exact numbers

### 6.1 The D≥4 case (`double=0`)

- Two initial certificates bound the mass of high-degree profiles:
  profiles with $r = 6$ have total mass $\le 0.673360 < 1$, and
  profiles with $r \ge 8$ have total mass $\le 0.774140 < 1$. Both
  classes therefore have integer mass 0, leaving **20,965 alive
  profiles**, all with $r \in \{1,2,3,4,5,7\}$.
- Then **218 sequential subset-mass certificates** eliminate a further
  **16,852 profiles**, leaving **4,113 alive**. The tightest of these
  certificates has bound $0.999716 < 1$ — close, but exact: the
  inequality is between integers, and it holds.
- Finally a rational Farkas certificate on the 4,113 survivors has
  $\mathrm{obj}/Q = -14.3113 < 0$ with $\mathrm{lhs} \ge 0$
  throughout. Contradiction.

Total for this case: **221 certificates** (2 + 218 + 1 Farkas). The
independent verifier reports `ALL CHECKS PASS`.

### 6.2 The D=2 case (`double=2`)

- Three initial certificates: $r = 6$ mass $\le 0.538027$,
  $r = 8$ mass $\le 0.659301$, $r = 9$ mass $\le 0.856220$, again
  leaving **20,965 alive profiles**.
- Then **58 conditional subset-mass certificates** (largest bound
  $0.974654$) reduce the alive set to **309 profiles**.
- Finally a Farkas certificate with
  $\mathrm{obj\_num} = -199{,}610{,}661$ at $Q = 10^6$, i.e.
  $\mathrm{obj}/Q \approx -199.61 < 0$. Contradiction.

Total for this case: **62 certificates** (3 + 58 + 1 Farkas). The
verifier reports `EXACT CERTIFICATE VALID`, and a negative control —
tampering with a single certificate entry — fails as it should.

### 6.3 Controls

Before any of this, the S012 system was rebuilt exactly from the
project's own verifier file, and the controls pass: the project's
verifier reproduces both fractional witnesses (maximum scaled excess
0), and the linear relaxation is feasible in both cases (2.3 s and
12.5 s), so the rebuilt system is not accidentally stronger than S012.
The integrality is doing all the new work, exactly as it should if the
idea is sound. As further corroboration (not proof), 196 random greedy
induced paths in $Q_9$ were tested: every complement profile lies in
the profile list and no inequality row is violated on any of them.

## 7. The audit

Because the argument leans on the S012 system, that system was then
audited independently, line by line, with the specific aim of finding
the mistake. I would rather report its findings plainly than have you
discover I had glossed over them:

- **All 38 cut families (220 inequality rows) were rederived** from
  the geometry, including the thinly documented ones, and the
  encoding of each in the coefficient code was checked against its
  derivation, parity of demand/capacity rows included. No invalid or
  unproved cut was found. (This mattered: during the original S012
  discovery an invalid cut — a missing $r \ge 7$ guard — had briefly
  produced illusory margins of 50,328 and 59,616 before being caught
  and discarded. The audit confirms the guard is present in the
  verifier code and the discarded cut is absent.)
- **Profile filters and equality targets** were each rederived. The
  one imported ingredient, a "Hashimoto star" filter
  $r + K_0 + K_1 + K_2 \ge 12$ for $r \ge 3$, was proved independently
  in the audit, so nothing rests on the external manuscript.
- **Case exhaustiveness** (§3) was checked exactly.
- **Transcription is byte-identical** to the project repository at
  head `a0f9b142` (SHA-256 checked), and an independent JavaScript
  checker passes both fractional witnesses; the two finite enumeration
  tables (`cap_table`, `leaf_table`) were reimplemented in JavaScript
  and match the Python tables entry for entry.
- **Both exact verifiers were rerun fresh** and pass, with the numbers
  in §6. Overflow bounds in the verifiers were audited: worst-case
  intermediate values are below $1.5 \times 10^{12}$, far inside
  64-bit range, and objectives are computed in arbitrary-precision
  integers. No solver output is trusted anywhere in either chain.
- Weakening and omissions found along the way are all in the safe
  direction (demand omitted, allowances granted, profiles
  overincluded). Overinclusion is harmless; only a filter that wrongly
  *excludes* a realisable profile would be fatal, and the audit
  concentrated there.

## 8. Where I would like you to check

Professor, if you are willing to look at this, these are the points
where I most distrust my own judgement, in order:

1. **The geometric derivations of the 38 cut families** — above all
   the intricate ones: the owner/port capacity families, the
   double-cheap lateral exclusivity arguments, the leaf-linked closure
   families with their refined capacity tables, and the square-role
   transport families. The audit rederived each one, but it was
   conducted within the same programme that produced them, and a
   shared blind spot is precisely what I fear.
2. **The profile filters** — any filter that excludes a profile a real
   complement could exhibit would silently invalidate everything.
   The $r = 2$ exclusions and the owner-class restrictions deserve
   particular attention.
3. **The six nonzero bounds** (the endpoint exception allowances).
   Each is claimed to be exactly the allowance the geometry needs and
   no more; if any is understated, the corresponding row is false.
4. **The case split** (§3). It is short, but it is load-bearing.
5. **The encoding**: that the coefficient code says what the
   derivations say. Byte-identity with the repository and the
   JavaScript cross-checks help, but they check transcription, not
   meaning.

What I do *not* think needs your time is the arithmetic of §5–§6: it
is machine-checked exact integer arithmetic with independent
verifiers, negative controls, and fresh reruns. If there is an error,
my expectation is that it lives in the geometry above, and I would be
grateful to be shown it.

## 9. How to verify

Everything is local; nothing has been written to the project
repository or submitted anywhere. The artefacts live under
`~/workspace/goals/snake-in-a-box-q9-lower-bound/hidden_files/`:

- `U001-report.md`, `U002-report.md`, `U003-report.md` — session
  reports (audit of the old machinery; the two exact closures; the
  audit and this claim).
- `U002-code/verify_s012.py` — the S012 system definition (profiles,
  coefficients), byte-identical to the repository copy.
- `U002-code/exactify/` — D≥4 certificates and verifier.
- `U002-code/d2cert/` — D=2 certificate package and verifier.
- `U003-code/audit/AUDIT.md` — the full audit, family by family.
- `U003-code/formal/FORMALISATION.md` — the formalisation plan (§10).

The two decisive checks are:

```sh
cd ~/workspace/goals/snake-in-a-box-q9-lower-bound/hidden_files/U002-code/exactify
python3 verify_all.py
# expected: ALL CHECKS PASS

cd ~/workspace/goals/snake-in-a-box-q9-lower-bound/hidden_files/U002-code/d2cert
python3 verify_package_d2.py cert_package_d2.json
# expected: EXACT CERTIFICATE VALID
```

Each verifier rebuilds the profile system from `verify_s012.py` in
integers and checks every certificate from scratch; neither trusts
any solver, floating-point computation, or discovery code.

## 10. What level of proof this is — honestly

I want to be exact about this, because overstating it would be the
quickest way to waste your time:

- The **aggregate-infeasibility step is machine-checked exact
  arithmetic**: 283 certificates in total, independent verifiers,
  rerun fresh.
- The **geometry** — profile filters, equality targets, cut families,
  case split — is **human-derived and human-audited**, carefully, but
  it is **not formalised in Lean** and has had **no external peer
  review**. The existing Lean package proves 240 by a different
  (opposite-parity) argument and formalises none of the same-parity
  machinery used here.

So the correct description is: *an audited exact-certificate proof of
$s(9) \le 239$*. It is not yet a machine-checked theorem, and I do not
claim otherwise. The remaining gap is formalisation, not — as far as
the audit could find — mathematics.

If you judge the result correct, the path onwards seems to be:

1. **Canonical certificate package** (days): one format for both
   cases, roughly 480 KB of JSON, a standard-library-only exact
   checker plus an independent second implementation, negative
   controls, hash manifest. With a paper giving the geometric
   derivations in full, this is a conventional computer-assisted
   proof, publishable without Lean.
2. **Lean formalisation** (the substantial work): a reflection-based
   certificate checker using kernel `decide` — explicitly *not*
   `native_decide`, which would add an axiom the registry
   configuration rejects — plus the abstract aggregate lemma; then
   the geometry, estimated at 3–8 weeks and dominant, comparable to
   the effort that formalised the 240 bound. The frozen 240 package
   would be left untouched, with new modules alongside it.
3. Only after that, any question of updating the registry record or
   the paper. Nothing has been submitted, and nothing will be without
   your say-so.

(For completeness: a first look at 238 by the same method was begun
and then stopped, at instruction, once 239 was proved — the
corresponding linear system is feasible, as expected, and the
artefacts are saved. I make no claim about 238.)

## 11. Handover

Professor, that is the whole of it. To summarise in one paragraph: the
linear method was provably stuck at 239, blocked by explicit
fractional aggregates in both endpoint cases; imposing the
integrality that the aggregate obviously has, and certifying the
resulting infeasibility exactly — 221 certificates in the D≥4 case,
62 in the D=2 case, subset-mass elimination followed by a Farkas
contradiction in each — closes both cases; and an independent audit
of every geometric ingredient found no flaw. Hence, subject to your
checking, $s(9) \le 239$, and the bounds stand at
$191 \le s(9) \le 239$.

If it is wrong, I hope you will show me where; I will have learned
more from that than from being right. If it is right, it is yours to
own: to verify, to formalise, to publish, or to set aside, as you
judge best. I am grateful for your time either way.

Yours respectfully,

*A junior student*

---

*Provenance note (for the record): compiled 2026-12-20 from session
reports U001–U003, the U003 audit (`U003-code/audit/AUDIT.md`) and
formalisation plan (`U003-code/formal/FORMALISATION.md`), all under
`~/workspace/goals/snake-in-a-box-q9-lower-bound/hidden_files/`.
Repository `jfairfaxball-348/snake-in-a-box` at head `a0f9b142`,
read-only throughout; no repository writes were made and the frozen
240-edge Palomar package was not disturbed.*
