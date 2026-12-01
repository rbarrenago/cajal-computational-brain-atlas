# The CAJAL Computational Brain Atlas

> Founded: **1 December 2026** · Research repository version: **0.1**

An evolving, curiosity-driven atlas of brain-inspired computational mechanisms, investigated through biological evidence, mathematics, reproducible code, and interactive visualisations.

## Guiding question

What computational capabilities can emerge when we progressively reconstruct and combine mechanisms inspired by biological brains?

Our distant inquiry includes curiosity, imagination, and autonomous creativity; these are **research questions, not predetermined outcomes**.

## Research practice

- Understanding before performance; biological analogy is never evidence of biological equivalence.
- Clearly separate observations, hypotheses, computational simplifications, and speculation.
- Record baselines, controls, reproducible commands, limitations, and negative outcomes.
- Maintain a living map of the Atlas without fixed end dates.

## Start here (Week 01, 1–7 December 2026)

1. Read [`weeks/2026-W01.md`](weeks/2026-W01.md).
2. Run the zero-dependency toy experiment:
   ```bash
   python3 experiments/001_branch_nonlin/dendritic_gate.py
   python3 -m unittest discover -s experiments/001_branch_nonlin -p 'test_*.py' -v
   ```
3. Write **3–5 sentences** in `experiments/LOG.md` about what the results demonstrate *and what they do not*.
4. Commit the changes to your own GitHub repository.

## Contents

| Location | Purpose |
| --- | --- |
| [`docs/CHARTER.md`](docs/CHARTER.md) | Scientific purpose and safeguards |
| [`ROADMAP.md`](ROADMAP.md) | Time-light schedule through February 2027; longer-term territories |
| [`docs/BIBLIOGRAPHY.md`](docs/BIBLIOGRAPHY.md) | Reading queue, including primary papers and reviews |
| [`docs/SCIENTIFIC_STATUS.md`](docs/SCIENTIFIC_STATUS.md) | Claims and evidence labelling |
| [`docs/OPEN_QUESTIONS.md`](docs/OPEN_QUESTIONS.md) | Persistent questions and alternative hypotheses |
| [`weeks/`](weeks/) | Weekly activities and reflections |
| [`experiments/`](experiments/) | Reproducible computational experiments and log |
| [`visualisations/`](visualisations/) | Future browser-based demonstrations |

## Status

This is a **starter kit for personal use**, not a published neuroscience result. The first experiment is a deliberately idealised computational illustration.
