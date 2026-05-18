#!/usr/bin/env python3

from unittest import TestCase 
import reverse_index

invert = reverse_index.invert

# This test suite does not exhaustively test the
# implementation, a passing "test & run" does not mean that all
# possible cases have been considered. For the grading, an
# extended tests suite will be executed that will cover many
# more cases.

# Feel free to add additional test cases here. All test cases
# will be executed as part of the "Test & Run".

class PublicTestSuite(TestCase):

    def test_1(self):
        actual = invert({"a": 1, "b": 1, "c": 3})
        expected = {1: ["a", "b"], 3: ["c"]}
        self.assertEqual(expected, actual)

    def test_2(self):
        actual = invert({"x": 2, "y": 2, "z": 2})
        expected = {2: ["x", "y", "z"]}
        self.assertEqual(expected, actual)

    def test_3(self):
        actual = invert({"apple": 3, "banana": 5, "cherry": 3})
        expected = {3: ["apple", "cherry"], 5: ["banana"]}
        self.assertEqual(expected, actual)

    def test_3_normalized(self):
        actual = invert({"apple": 3, "banana": 5, "cherry": 3})
        expected = {3: ["apple", "cherry"], 5: ["banana"]}
        normalized_actual = {k: [s.lower().strip() for s in v] for k, v in actual.items()}
        normalized_expected = {k: [s.lower().strip() for s in v] for k, v in expected.items()}
        self.assertEqual(normalized_expected, normalized_actual)


    def test_4(self):
        actual = invert({"one": 1, "two": 2, "three": 3})
        expected = {1: ["one"], 2: ["two"], 3: ["three"]}
        self.assertEqual(expected, actual)

    def test_4_normalized(self):
        actual = invert({"one": 1, "two": 2, "three": 3})
        expected = {1: ["one"], 2: ["two"], 3: ["three"]}
        normalized_actual = {k: [s.lower().strip() for s in v] for k, v in actual.items()}
        normalized_expected = {k: [s.lower().strip() for s in v] for k, v in expected.items()}
        self.assertEqual(normalized_expected, normalized_actual)    

    def test_5(self):
        actual = invert({})
        expected = {}
        self.assertEqual(expected, actual)

    def test_6(self):
        actual = invert({"a": 1, "b": 2, "c": 3, "d": 1})
        expected = {1: ["a", "d"], 2: ["b"], 3: ["c"]}
        self.assertEqual(expected, actual)

    def test_7(self):
        actual = invert({"a": "apple", "b": "banana", "c": "cherry"})
        expected = {"apple": ["a"], "banana": ["b"], "cherry": ["c"]}
        self.assertEqual(expected, actual)

    def test_8(self):
        actual = invert({"a": 1, "b": 2, "c": 3, "d": 2})
        expected = {1: ["a"], 2: ["b", "d"], 3: ["c"]}
        self.assertEqual(expected, actual)