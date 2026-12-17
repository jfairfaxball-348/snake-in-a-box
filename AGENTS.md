# Research agent instructions
Owner: John Fairfax-Ball. Target: determine or improve s(9), currently 191 <= s(9) <= 247 (edge convention); develop general theory.
## Mandatory working rules
- Fetch latest repository state and read README.md, NEXT.md, relevant session reports and correction records. A named research session means execute actual research, not merely produce a proposal.
- Mathematical proof first: structural theorems, identities, exact counting, constructive arguments, contradiction, algebra and synthesis. Small finite checks are welcome; do not substitute large solver runs, SAT, stochastic search, or local laptop workloads for mathematics.
- Make every session ambitious in scope: set a principal outcome aimed at the actual open problem, pursue several complementary lines of attack, attempt to combine them into a stronger result, and red-team claims. If a route stalls, record its exact barrier and pivot within the same session. Do not inflate progress or claim novelty without prior-art review.
- Preserve existing proofs, hypotheses, correction history and provenance. Distinguish necessary conditions, countermodels, proved claims, computational evidence and conjectures. Reuse relevant Collatz RL machinery as reference only; never edit those repositories for this project.
- Verify current external bounds and compare mechanisms to known results where material. Maintain edge versus vertex conventions.
## Mandatory session close
Every completed or partial research session must (1) commit the actual derivations, checks, negative results and blockers in a numbered session report, (2) update NEXT.md with a complete self-contained, ambitious prompt for the following session, including the repo URL, exact starting documents/checkpoint where available, objective, multiple concrete mathematical tasks, verification and deliverables, (3) give the owner that next-session prompt in the final chat response, ready to copy and execute. Do not merely link to NEXT.md or wait for the owner to request a prompt. Report any failure to commit or verify. A session is not complete just because one approach failed.

## Owner stopping decision (15 December 2026, S009 close)
The final dedicated reduction session obtained the <=240 candidate. Freeze it for formal audit and publication, with <=241 as fallback if required. Do not initiate further exploratory reductions or lower-bound construction without explicit owner authorization. New sessions must focus on proof verification, formalization, reproducibility, prior art and manuscript; no external contact or submission without owner approval.

## Superseding owner instruction (S010)
The owner explicitly authorizes continued upper-bound reduction towards <=239 and beyond when justified. Preserve S009 as a separate publication checkpoint. This supersedes the S009 stopping rule, not its proof or release gate.

## Superseding owner instruction (S012)
Owner decision, 15 December 2026: S012 is the final dedicated attempt at <=239. If no complete proof is obtained, freeze S009 <=240 for formal verification and publication preparation (S005 <=241 fallback if audit fails). If <=239 is proved, freeze that candidate instead, keeping S009 as fallback. From S013 onward, no exploratory bound reductions or lower-bound construction without explicit owner authorization. Preserve all existing evidence and handover; no external contact or submission without approval. This supersedes S010's continuation instruction.

## Superseding owner instruction (S027)
Owner decision, 17 December 2026 (chat): the upper bound (S009 <=240, certified S025) is complete and pending Palomar registration; the next goal is to raise the lower bound for s(9), then the exact value, then general theory. Lower-bound construction research is explicitly authorized, superseding the S012/S026 restriction for this workstream only. Do not alter the frozen upper-bound proof, metadata or Palomar package; keep lower-bound work off `main` until the owner approves a merge. Compute rules above still apply (mathematics first, bounded deterministic checks); downloads of external data banks and any larger compute need owner approval.
