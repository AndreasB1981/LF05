import unittest
from MyUtils import MyUtils

class TestMyUtils(unittest.TestCase):

    def setUp(self):
        self.utils = MyUtils()

    def test_reverse_string_with_hallo(self):
        result = self.utils.reverse_string("Hallo")
        self.assertEqual(result, "ollaH", "Die Umkehrung von 'Hallo' sollte 'ollaH' ergeben.")

    def test_is_palindrome_with_anna(self):
        result = self.utils.is_palindrome("anna")
        self.assertTrue(result, "'anna' sollte als Palindrom erkannt werden.")

    def test_is_palindrome_with_python(self):
        result = self.utils.is_palindrome("python")
        self.assertFalse(result, "'python' sollte nicht als Palindrom erkannt werden.")

    def test_count_vowels_with_hallo(self):
        result = self.utils.count_vowels("Hallo")
        self.assertEqual(result, 2, "'Hallo' hat 2 Vokale.")

    def test_find_max_with_list(self):
        result = self.utils.find_max([1, 7, 3, 9, 5])
        self.assertEqual(result, 9, "Das Maximum in der Liste [1, 7, 3, 9, 5] sollte 9 sein.")

    def test_find_max_with_empty_list(self):
        result = self.utils.find_max([])
        self.assertIsNone(result, "Die Methode sollte None zurückgeben, wenn die Liste leer ist.")

if __name__ == '__main__':
    unittest.main()
