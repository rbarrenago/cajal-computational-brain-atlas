# CAJAL · Living roadmap v0.1

**Established:** 2026-12-01  
**Time budget through February 2027:** approximately **30–90 minutes per week**. A skipped week is fine: resume rather than catch up.

## Research territories (not deadlines)

1. **Foundations**: scientific workflow, neuron doctrine and modern neurobiology, reproducible computational experiments.
2. **Dendritic computation**: compartments, nonlinear integration, active branches, context and coincidence sensitivity.
3. **Plasticity and local learning**: Hebbian/STDP/three-factor rules, eligibility traces, stability.
4. **Topology and memory**: spines, rewiring, formation and elimination of synapses, retention/forgetting.
5. **Dynamics and prediction**: recurrent activity, spontaneous dynamics, predictive hypotheses.
6. **Integrated agents**: small environments, modular mechanisms, control conditions and ablations.
7. **Intrinsic exploration and creativity**: operational tests for curiosity, imagination and novelty; no assumption of emergence.

## First quarter: 2026-12-01 to 2027-02-28

**Focus:** A minimal dendritic computation Atlas entry. Local learning and structural memory are future chapters, not extra obligations for the first quarter.

| Week | Dates | Small, finite activity | Evidence of completion |
| --- | --- | --- | --- |
| 01 | Dec 1–7 | Open repo; run branch-vs-point neuron toy; write one caveat | One commit and log entry |
| 02 | Dec 8–14 | Derive why one linear threshold cannot compute XOR | Four-row truth table and 3 inequalities |
| 03 | Dec 15–21 | Explain two nonlinear branches mathematically | Annotated equations and inputs |
| 04 | Dec 22–28 | Light reading: Poirazi et al. (2003), abstract and introduction | Five-sentence reading note |
| 05 | Dec 29–Jan 4 | Write first mechanism summary; checkpoint | `entries/001_dendritic_computation.md` draft |
| 06 | Jan 5–11 | Vary one branch weight at a time | Tiny results table |
| 07 | Jan 12–18 | Remove a branch; compare outcome | Ablation and interpretation |
| 08 | Jan 19–25 | Run tests and reproducibility check | Recorded commands and environment |
| 09 | Jan 26–Feb 1 | Read a modern study of active dendrites | Evidence/simplification comparison |
| 10 | Feb 2–8 | Sketch interactive visualisation | One annotated wireframe |
| 11 | Feb 9–15 | Build minimal static browser demo (optional if busy) | Working HTML or documented design |
| 12 | Feb 16–22 | Write limitations and alternative explanations | Mechanism note revised |
| 13 | Feb 23–28 | Review and choose March branch | Experiment report and next question |

## First milestones

- **M0 · 7 Dec 2026:** Foundational repository and first question/observation logged.
- **M1 · 31 Dec 2026:** An understandable, reproducible toy model and a draft theory note.
- **M2 · 31 Jan 2027:** Parameter variation, branch ablation and a transparent limits assessment.
- **M3 · 28 Feb 2027:** First complete Atlas mechanism entry; interactive visual if time permits; March decision note.

## March 2027 onward

Subject to real availability, move to deeper mathematics and empirically grounded dendritic models, or review the initial mechanism before advancing. **Do not assume increased time without checking.**

## Exit criteria for the first mechanism

- A sourced biological account with uncertainty labels
- Explicit equations and assumptions
- Code that runs reproducibly and has tests
- Point-neuron baseline and at least one ablation
- A documented negative or limiting case
- A comprehensible visualization or annotated alternative
- A list of open questions and potential interactions
