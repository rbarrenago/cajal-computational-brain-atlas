"""Regression tests for the CAJAL Atlas first toy experiment."""
import unittest
from dendritic_gate import (
    INPUTS, xor_target, branch_neuron, accuracy,
    best_small_integer_point_neuron,
)


class TestDendriticGate(unittest.TestCase):
    def test_xor_truth_table(self):
        self.assertEqual([branch_neuron(*xy) for xy in INPUTS], [0, 1, 1, 0])

    def test_hand_set_model_matches_all_four_cases(self):
        self.assertEqual(accuracy(branch_neuron), 1.0)

    def test_bounded_linear_baseline(self):
        score, _ = best_small_integer_point_neuron()
        self.assertEqual(score, 0.75)

    def test_branch_ablation_hurts(self):
        for active in ((True, False), (False, True)):
            with self.subTest(active=active):
                self.assertEqual(accuracy(lambda a, b: branch_neuron(a, b, active)), 0.75)


if __name__ == '__main__':
    unittest.main()
