# Experiment 001 · Two nonlinear branches vs one point neuron

**Claim tested (`MODEL`, `RESULT`):** A hand-parametrized two-branch rectified model can represent XOR on four binary inputs; one linear threshold unit cannot.

## Setup

Python 3.9+; standard library only. Run from repository root:

```bash
python3 experiments/001_branch_nonlin/dendritic_gate.py
python3 -m unittest discover -s experiments/001_branch_nonlin -p 'test_*.py' -v
```

## Models

- **Point threshold:** `H(w1*x1 + w2*x2 + b)`.
- **Two branches:** `d1=ReLU(x1-x2)`, `d2=ReLU(x2-x1)`, `y=H(d1+d2-0.5)`.
- **Ablations:** set `d1=0` or `d2=0`.
- **Metric:** exact accuracy over all four binary pairs. This is not a dataset benchmark or generalisation estimate.
- **Weights:** hand chosen, not learned.

## Why a linear threshold cannot implement XOR

To classify XOR exactly, for real coefficients `w1`, `w2`, `b`, one would require:

- `(0,0)` negative: `b < 0`
- `(1,0)` positive: `w1+b >= 0`
- `(0,1)` positive: `w2+b >= 0`
- `(1,1)` negative: `w1+w2+b < 0`

But the middle two imply `w1+w2+b >= -b > 0`, contradicting the last requirement. This is a proof independent of the code's bounded enumeration.

## Falsification and next step

Ablating either branch reduces accuracy from 100% to 75%. This shows the architecture's reliance on the two paths **for these hand-fixed parameters**. It does *not* show uniqueness: ordinary artificial neural networks with hidden units can do the same, nor that biological dendrites behave as these ReLU branches do.

**Next controlled question:** How does branch gain or somatic threshold alter the truth table? Record failures, not only successes.
