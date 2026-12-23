# A Universal Modelling Investigation (UMI)

**Liam Grinstead · 2026**

*Evidence before belief. Mathematics before interpretation. Integrity throughout.*

A six-volume mathematical investigation of the shared requirements, predictive structures and limitations of established physical models. The programme examines when mathematical descriptions are equivalent, when observations distinguish competing models, and when additional assumptions or measurements are necessary.

## Start here

- [Publication register](#publication-register) — six volumes, in reading order.
- [Mathematical investigation index](mathematics/INDEX.md) — all sixty investigations, UMI-001–060.
- [Evidence and reproducibility guide](#evidence-and-reproducibility) — how to locate and assess supporting material.


## Complete evidence collection — v1.0.0

[Download the evidence collection from GitHub Releases](https://github.com/rftsystems4ai-afk/A-Universal-Modelling-Investigation/releases/tag/v1.0.0). The author reports publishing the release with the supplementary ZIP attached. A user-supplied copy was checked against the original local mirror: identical SHA-256 `3474bc235e973ae10d66129ac2887ee8b24160dc1a1c955a4b185172165abb7a`, 1,114,647 bytes, and all 568 consolidated manifest entries matched. Direct retrieval from the public release has not been independently verified. Zenodo remains the publication reference for each volume.

## Publication register

| Volume | Title | Investigations | Publication |
|---|---|---|---|
| I | The Common Mathematical Requirements of Physical Reality | 001–010 | [Zenodo](https://doi.org/10.5281/zenodo.25544332) |
| II | Quantum Dynamics, Light and Observation | 011–020 | [Zenodo](https://doi.org/10.5281/zenodo.25546593) |
| III | Geometry, Fields and Interactions | 021–030 | [Zenodo](https://doi.org/10.5281/zenodo.25559273) |
| IV | Emergence, Thermodynamics and Time | 031–040 | [Zenodo](https://doi.org/10.5281/zenodo.25561731) |
| V | Universal Mathematical Reconstruction | 041–050 | [Zenodo](https://doi.org/10.5281/zenodo.25568288) |
| VI | Cosmology, Predictions and Validation | 051–060 | [Zenodo](https://doi.org/10.5281/zenodo.25575647) |

Publication identifiers supplied by the author; live DOI resolution has not been independently confirmed.

## Central mathematical result

For an observation map $F:X\\to Y$ and a quantity of interest $Q:X\\to Z$, the quantity is identifiable from the observations precisely when

$$F(x)=F(y)\\implies Q(x)=Q(y).$$

Equivalently, there exists a unique map $q:F(X)\\to Z$ such that $Q=q\\circ F$. This is a mathematical criterion for identifiability, not a claim that any particular physical theory is uniquely established.

**Observational agreement does not imply physical uniqueness.**

## Repository structure

| Directory | Contents |
|---|---|
| [mathematics/](mathematics/) | Mathematical index and foundational derivations |
| [research/](research/) | Research charter and selected investigation records |
| [simulations/](simulations/) | Selected executable numerical experiments |
| [evidence/](evidence/) | Selected integrity records and evidence receipts |
| [publications/](publications/) | Historical publication checkpoints |
| [references/](references/) | Reference notes |
| [data/](data/) | Data documentation |
| [tests/](tests/) | Test documentation |

This repository contains selected working sources; the complete supplementary collection is distributed separately through GitHub Releases. Consult the supplementary material associated with each Zenodo volume for its publication evidence.

## Evidence and reproducibility

1. Choose a volume and investigation from the mathematical index.
2. Read the published derivation, including its assumptions and limitations.
3. Obtain the corresponding supplementary evidence archive from the publication record.
4. Verify supplied SHA-256 manifests before running code. Follow the archive-specific environment and execution instructions.
5. Compare reproduced outputs with archived results and stated tolerances.

The repository includes a [dependency file](requirements.txt) for selected experiments. Archive-specific dependencies take precedence.

## Interpretation and limitations

- **Analytical results:** mathematical statements under explicit assumptions.
- **Numerical results:** computational tests of specified models and implementations.
- **Empirical results:** comparisons with observational data, subject to dataset and validation limitations.
- **Counterexamples and failures:** retained as evidence of model limitations.
- **Independent verification:** not established merely by publication or author-side replay.

UMI does not establish a uniquely correct universal physical theory. Its purpose is to identify mathematical requirements and distinguish what follows from assumptions from what observations actually establish.

## Citation

Cite Liam Grinstead (2026), the relevant volume title and its DOI from the publication register. Include the investigation identifier when discussing a specific result. Consult the individual publication records for applicable reuse terms; no repository-wide licence is asserted here.
