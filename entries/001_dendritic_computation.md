# Atlas entry 001 · Dendritic nonlinear integration

**Status:** Draft / preliminary model only · **Created:** 2026-12-01

## 1. Biological foundation

`OBSERVATION` Dendrites in certain neurons can support nonlinear integration and active electrical events. Representative sources: Poirazi et al. (2003), Stuart & Spruston (2015), Gidon et al. (2020).

## 2. Research question

Can multiple nonlinear subunits in a single abstract neuron compute input-output relations that a single linear-threshold point neuron cannot?

## 3. Mathematics

**Point neuron:** $y = H(w_1x_1 + w_2x_2+b)$, where $H(z)=1$ for $z\ge 0$, else $0$.

**Two-branch toy:** $d_1=\max(0,x_1-x_2)$, $d_2=\max(0,x_2-x_1)$, $y=H(d_1+d_2-0.5)$.

Parameters are deliberately **hand-set**. Branch rectification is an `MODEL` convenience, **not** a detailed biophysical model.

## 4. Implementation

`experiments/001_branch_nonlin/dendritic_gate.py` (Python 3 standard library only).

## 5. Controls and observations

Compare all four binary input pairs. Best point threshold can get at most 3/4 of XOR pairs, whereas the two-branch toy matches 4/4. Remove either branch as an ablation.

## 6. Important limitations

- This result is a statement about *model expressivity*, not natural computation in real dendrites.
- No learning, spiking dynamics, ion channels, compartments, input noise, or metabolism are modelled.
- An artificial two-layer network also solves XOR; no uniqueness to biology is demonstrated.
- Capacity is not the same as learnability or generalisation.

## 7. Next questions

Can a graded or saturating dendritic nonlinearity also implement the relation? What changes if inhibitory inputs or branches are constrained by measured electrophysiology? Can weights be learned locally?
