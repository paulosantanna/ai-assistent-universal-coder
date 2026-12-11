import unittest

import retrieval


class RetrievalTest(unittest.TestCase):
    def test_rrf_prefers_a_document_in_both_lists(self):
        fused = retrieval.reciprocal_rank_fusion(
            [["b", "a"], ["a", "c"]],
            k=60,
        )
        self.assertEqual(fused[0][0], "a")
        self.assertGreater(fused[0][1], fused[1][1])

    def test_rrf_tie_breaks_by_id(self):
        fused = retrieval.reciprocal_rank_fusion([["b"], ["a"]], k=60)
        self.assertEqual([doc for doc, _score in fused], ["a", "b"])

    def test_rrf_rejects_bad_k_and_duplicates(self):
        with self.assertRaises(ValueError):
            retrieval.reciprocal_rank_fusion([["a"]], k=0)
        with self.assertRaises(ValueError):
            retrieval.reciprocal_rank_fusion([["a", "a"]])

    def test_chunk_overlap_and_empty(self):
        self.assertEqual(retrieval.chunk_chars("", 4, 1), [])
        self.assertEqual(retrieval.chunk_chars("abcdef", 4, 1), ["abcd", "def"])
        with self.assertRaises(ValueError):
            retrieval.chunk_chars("abc", 4, 4)

    def test_citation_map_rejects_an_ungrounded_fact(self):
        result = retrieval.citation_map(
            [
                {"kind": "fact", "text": "measured", "chunk_ids": ["c1"]},
                {"kind": "fact", "text": "guessed", "chunk_ids": []},
                {"kind": "opinion", "text": "maybe"},
            ]
        )
        self.assertFalse(result["ok"])
        self.assertEqual(result["ungrounded"], [1])


if __name__ == "__main__":
    unittest.main()
