import math
import unittest

import kernels


class KernelTest(unittest.TestCase):
    def test_attention_weights_sum_to_one(self):
        query = [[1.0, 0.0], [0.0, 1.0]]
        key = [[1.0, 0.0], [0.0, 1.0]]
        value = [[2.0, 0.0], [0.0, 3.0]]
        _outputs, weights = kernels.scaled_dot_product(query, key, value)
        for row in weights:
            self.assertAlmostEqual(sum(row), 1.0, places=9)

    def test_causal_mask_hides_the_future(self):
        query = [[1.0, 0.0], [1.0, 0.0]]
        key = [[1.0, 0.0], [1.0, 0.0]]
        value = [[4.0], [8.0]]
        outputs, weights = kernels.scaled_dot_product(query, key, value, causal=True)
        self.assertAlmostEqual(weights[0][0], 1.0, places=9)
        self.assertEqual(weights[0][1], 0.0)
        self.assertAlmostEqual(outputs[0][0], 4.0, places=9)
        self.assertGreater(weights[1][1], 0.0)

    def test_empty_input_fails(self):
        with self.assertRaises(ValueError):
            kernels.scaled_dot_product([], [[1.0]], [[1.0]])

    def test_rotation_preserves_norm(self):
        x, y = kernels.rotate2(3.0, 4.0, 0.7)
        self.assertAlmostEqual(math.hypot(x, y), 5.0, places=9)

    def test_bpe_pair_is_deterministic_on_ties(self):
        tokens = ["a", "b", "a", "b"]
        self.assertEqual(kernels.most_frequent_pair(tokens), ("a", "b"))
        self.assertEqual(kernels.merge_pair(tokens, ("a", "b")), ["ab", "ab"])

    def test_most_frequent_pair_of_one_token_is_none(self):
        self.assertIsNone(kernels.most_frequent_pair(["solo"]))


if __name__ == "__main__":
    unittest.main()
