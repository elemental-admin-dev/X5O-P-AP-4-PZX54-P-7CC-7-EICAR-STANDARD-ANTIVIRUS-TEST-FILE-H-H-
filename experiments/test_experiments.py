"""Checks for the numbers quoted in docs/. Run: python3 -m unittest discover experiments"""
import math
import unittest
from collections import Counter

import exact_circuit_size as ecs
import php_dpll


class ExactCircuitSize(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.best = ecs.compute()

    def test_every_function_found(self):
        self.assertEqual(len(self.best), 256)

    def test_distribution_matches_docs(self):
        self.assertEqual(Counter(self.best.values()), {0: 5, 1: 33, 2: 114, 3: 80, 4: 24})

    def test_named_functions(self):
        parity = ecs.INPUTS[0] ^ ecs.INPUTS[1] ^ ecs.INPUTS[2]
        self.assertEqual(self.best[ecs.majority()], 4)
        self.assertEqual(self.best[parity], 2)

    def test_ops_closed_under_negation(self):
        # Justifies never placing explicit NOT gates inside a circuit.
        a, b, m = 0b1100, 0b1010, 0b1111
        tables = {op(a, b) & m for op in ecs.OPS}
        for op in ecs.OPS:
            self.assertIn(~op(a, b) & m, tables)
            self.assertIn(op(~a, b) & m, tables)
            self.assertIn(op(a, ~b) & m, tables)


class PigeonholeDPLL(unittest.TestCase):
    def test_node_count_is_two_factorial_minus_one(self):
        for n in range(1, 8):
            stats = {"nodes": 0}
            self.assertFalse(php_dpll.dpll(php_dpll.php(n), {}, stats))
            self.assertEqual(stats["nodes"], 2 * math.factorial(n) - 1)

    def test_satisfiable_formula(self):
        stats = {"nodes": 0}
        self.assertTrue(php_dpll.dpll([[1, 2], [-1, 2], [-2, 3]], {}, stats))


if __name__ == "__main__":
    unittest.main()
