from analyze_recursively import analyze
from unittest import TestCase, main


class PublicTestSuite(TestCase):

    def test_mixed(self):
        actual = analyze([1, [6, 1, {}], 2, "s"])
        expected = (10, [1, [6, 1, {}], 2, 3])
        self.assertEqual(expected, actual)
    
    def test_string_only(self):
        actual = analyze('bob')
        expected = (0, [9])
        self.assertEqual(expected, actual)

    def test_number_only(self):
        actual = analyze(3.5)
        expected = (3.5, [3.5])
        self.assertEqual(expected, actual)
    
    def test_arbitrary_value(self):
        actual = analyze({1: print})
        expected = (9, [1, 3, 5])

    def test_list_just_strings(self):
        actual = analyze(["bob", "alice"])
        expected = (0, [9, 15])
        self.assertEqual(expected, actual)
    

    def test_list_just_numbers(self):
        actual = analyze([1, 3, 5])
        expected = (9, [1, 3, 5])
        self.assertEqual(expected, actual)

    def test_1_mixed_numbers_strings_nested_lists(self):
        actual = analyze([1, [6.1, 1], 2.5, "s"])
        expected = (10.6, [1, [6.1, 1], 2.5, 3])
        self.assertEqual(expected, actual)

    def test_2_numbers_strings_nested_lists(self):
        actual = analyze([[["bob", 7], []], 3])
        expected = (10, [[[9, 7], []], 3])
        self.assertEqual(expected, actual)
    
    def test_mixed_other_types(self):
        actual = analyze([1, [{}, 2], print, "hi"])
        expected = (3, [1, [{}, 2], '<built-in function print>', 6])
        self.assertEqual(expected, actual)

if __name__ == '__main__':
    main()