"""CAJAL Atlas Experiment 001: a deliberately non-biophysical two-branch toy.

No third-party dependencies. This illustrates representational capacity,
NOT measured dendritic physiology or biologically plausible learning.
"""

from itertools import product

INPUTS = list(product((0, 1), repeat=2))


def relu(value: float) -> float:
    return max(0.0, value)


def threshold(value: float) -> int:
    return int(value >= 0.0)


def xor_target(x1: int, x2: int) -> int:
    return x1 ^ x2


def point_neuron(x1: int, x2: int, w1: int, w2: int, bias: int) -> int:
    return threshold(w1 * x1 + w2 * x2 + bias)


def dendritic_branches(x1: int, x2: int) -> tuple[float, float]:
    return relu(x1 - x2), relu(x2 - x1)


def branch_neuron(x1: int, x2: int, active_branches=(True, True)) -> int:
    d1, d2 = dendritic_branches(x1, x2)
    total = (d1 if active_branches[0] else 0) + (d2 if active_branches[1] else 0)
    return threshold(total - 0.5)


def accuracy(predictor) -> float:
    return sum(predictor(x1, x2) == xor_target(x1, x2) for x1, x2 in INPUTS) / len(INPUTS)


def best_small_integer_point_neuron():
    """Exhaustive search over a bounded weight grid, for illustration.

    This is not a proof over all real-valued weights; see experiment README.
    """
    best = None
    for w1, w2, bias in product(range(-3, 4), repeat=3):
        score = accuracy(lambda a, b: point_neuron(a, b, w1, w2, bias))
        if best is None or score > best[0]:
            best = (score, (w1, w2, bias))
    return best


def main():
    print("CAJAL · Experiment 001 — XOR expressivity")
    print("x1 x2 | target | branch1 branch2 | output")
    for x1, x2 in INPUTS:
        d1, d2 = dendritic_branches(x1, x2)
        print(f" {x1}  {x2} |   {xor_target(x1, x2)}    |    {d1:.0f}       {d2:.0f}    |   {branch_neuron(x1, x2)}")
    best, params = best_small_integer_point_neuron()
    print(f"Best point threshold accuracy on bounded search: {best:.0%}; w1,w2,bias={params}")
    print(f"Two-branch toy accuracy: {accuracy(branch_neuron):.0%}")
    for active in ((True, False), (False, True)):
        print(f"Ablation {active}: {accuracy(lambda a,b: branch_neuron(a,b,active)):.0%}")
    print("Caution: this is a hand-specified mathematical toy, not a biological neuron.")


if __name__ == "__main__":
    main()
