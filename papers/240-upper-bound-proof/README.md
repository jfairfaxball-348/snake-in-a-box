# Paper: the 240-edge upper bound, s(9) <= 240

*A 240-edge upper bound for snakes in the nine-dimensional hypercube*, John Fairfax-Ball, 19 December 2026.

This folder is only for the upper-bound paper. Put any other paper in its own folder under `papers/`.

| File | What it is |
|---|---|
| `240-upper-bound-proof.pdf` | The compiled paper |
| `main.tex` | LaTeX source, with figures and references included |
| `anc/verify_certificate.py` | Standalone check of the 31,454 local profiles |
| `arxiv-form.txt` | Title, abstract, comments and subject codes for arXiv |

- Lean theorem: `Snake240.snake_9_upper`, in [`formal/`](../../formal/)
- Registered source commit: `c82539f1b4ab08151f05191d321646c2e4a8e94e`
- Palomar: [PALOMAR-2026-12-19-000064, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000064&version=1)

From this folder:

```sh
latexmk -pdf main.tex                       # build the paper
python3 anc/verify_certificate.py           # run the check
tar czf arxiv.tar.gz main.tex anc/verify_certificate.py   # arXiv upload
```
