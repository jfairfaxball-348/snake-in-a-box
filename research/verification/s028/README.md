# S028 verification

`python3 -I barriers.py` (Python 3, standard library only, under a second) regenerates `logs/barriers.log`:

- brute-force confirmation of s(n), c(n) for n <= 5 (all induced paths from vertex 0; 41,186 paths in Q5);
- B1 capacity barrier table, including the calibration dimensions n = 5..9;
- B2 cycle-union barrier: the two-coil split of Q4, the parity lift H_n (2^(n-1) vertices, all of degree 2) for n = 5..9, and the S009 exterior profile of H_9 with S009's admissibility filter replicated from `../verify_s009.py`;
- B3 snake-versus-coil vertex gap table.

No search for snakes or coils in Q6–Q9 is performed.
