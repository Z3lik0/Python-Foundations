def process(string, needle, mode="remove", character=None):
    if len(needle) < 1:
        raise ValueError
    if mode not in ["remove", "replace"]:
        raise NameError
    if mode == "replace" and character is None:
        raise TypeError
    if mode == "replace":
        return string.replace(needle, character)
    if mode == "remove":
        return string.replace(needle, "")
# examples of how process can be used:
print( process("abcd_abcd", "b", "remove") )       # acd_acd
print( process("abcd_abcd", "b", "replace", "*") ) # a*cd_a*cd


from unittest import TestCase, main

class Tests(TestCase):
    def test_valueerror(self):
        with self.assertRaises(ValueError):
            process("abcd_abcd", "", "remove")
    
    def test_nameerror(self):
        with self.assertRaises(NameError):
            process("abcd_abcd", "b", "hello")

    def test_string_replace(self):
        actual = process("abcd_abcd", "b", "replace", "*")
        expected = 'a*cd_a*cd'
        self.assertEqual(actual,expected)
    
    def test_string_remove(self):
        actual = process("abcd_abcd", "b", "remove")
        expected = 'acd_acd'
        self.assertEqual(actual,expected)

main()
