# Ground-State Absoluteness

*Why identity crystallizes: convergence, inertia, and modal isolation in Petersson-weighted spectral memory*

John Zachary Fitch (zack@internetuniverse.org) · ORCID [0009-0007-7953-1531](https://orcid.org/0009-0007-7953-1531)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25745563.svg)](https://doi.org/10.5281/zenodo.25745563)

**DOI:** [10.5281/zenodo.25745563](https://doi.org/10.5281/zenodo.25745563) (all versions; resolves to the latest). Release `v1.0.0` is archived as [10.5281/zenodo.25745564](https://doi.org/10.5281/zenodo.25745564).

The paper is [`04-ground-state-absoluteness.pdf`](04-ground-state-absoluteness.pdf), 14 pages. This repository also has the LaTeX source and the code.

## Abstract

A chat system that remembers its user can combine the records of past sessions into one weighted record, called a shadow. We study what happens to the identity component of a Petersson-weighted shadow as sessions accumulate. The identity component is the content of the shadow as seen through the positive top eigenmode of the reconstruction kernel. We separate three effects: convergence of the coefficient to the persistent signal, noise reduction through the effective sample size, and bounds on the error in the other modes.

The effective sample size is the number of equally weighted sessions that would give the same noise. The weight parameter k controls what happens to it in the long run. For k = 2 all sessions count the same, the effective sample size is the number N of sessions, and the variance of the identity coefficient falls as O(1/N). For k &lt; 2 newer sessions count more. If the sessions are equally spaced, the effective sample size then saturates at (1+ρ)/(1−ρ), where ρ is the ratio of successive weights, so a fixed variance remains.

If the errors of different sessions are uncorrelated, the mean-square error of the identity coefficient is exactly the squared common bias of the reconstruction plus the per-session variance divided by the effective sample size. No energy bound controls that error. The energy measures how fast an error changes with recency, and an error in the ground state of the recency operator does not change at all, so its energy is zero. The spectral gap bounds only the error outside the ground state, and only when that error has no jumps between sessions.

As a consequence, each target noise level has a smallest admissible k, given in closed form. A scope is the range that a memory covers, such as a user or a project, and a scope whose target needs more effective samples needs a larger k. This is the part of the monotone principle of the paper <em>Scoped Spectral Memory</em> that concerns k.

## Files

| Path | What it is |
|---|---|
| `04-ground-state-absoluteness.pdf` | the paper |
| `04-ground-state-absoluteness.tex` | its LaTeX source |
| `code/` | the programs, with their stored outputs |
| `shadow_series.bib` | the bibliography |

## Running the programs

`python code/neff_gaps.py` (standard library only).

## Lean proofs

Results of this paper are proved in Lean 4 with Mathlib, in [`lean/GroundState`](https://github.com/johnzfitch/lean-proofs/tree/main/lean/GroundState) and [`lean/RecencyOperator`](https://github.com/johnzfitch/lean-proofs/tree/main/lean/RecencyOperator) of the repository [`lean-proofs`](https://github.com/johnzfitch/lean-proofs). The `README.md` there says which statements are proved, where the formal statement differs from the paper, and what is not formalized.

## The source

The LaTeX source uses Etch & Sketch, my own LaTeX style, which is not public. So the PDF in this repository is the reference copy, and the source is here to be read.

## Use of AI

The paper says in its text what language models did in this work.

## License

The paper, its figures, the stored outputs and the data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the code is under the MIT License. See [`LICENSE`](LICENSE).
