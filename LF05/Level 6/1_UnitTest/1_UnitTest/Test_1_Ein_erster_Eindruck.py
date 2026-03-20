# **************************************************************************************************
# Beim Testen wird nach dem triple-A Prinzip vorgegangen (Arrange, Act, Assert)
# **************************************************************************************************


import unittest
from Calculator import Calculator

class TestCalculator(unittest.TestCase):

# **************************************************************************************************
# unittest-Methoden müssen mit "test_" beginnen
# **************************************************************************************************

    def test_add(self):
        # Arrange
        testObject = Calculator()
        expected = 2

        # Act
        result = testObject.add(1, 1)

        # Assert
        self.assertEqual(result, expected)



    def test_subtract(self):
        # Arrange
        testObject = Calculator()
        expected = 1

        # Act
        result = testObject.subtract(2, 1)

        # Assert
        self.assertEqual(result, expected)



    def test_multiply(self):
        # Arrange
        testObject = Calculator()
        expected = 2

        # Act
        result = testObject.multiply(2, 1)

        # Assert
        self.assertEqual(result, expected)



    def test_divide(self):
        # Arrange
        testObject = Calculator()
        expected = 5

        # Act
        result = testObject.divide(10, 2)

        # Assert
        self.assertEqual(result, expected)



    def test_divide_by_zero(self):
        # Arrange
        testObject = Calculator()

        # Act and Assert
        with self.assertRaises(ValueError):
            testObject.divide(10, 0)


    def test_fail(self):
        self.fail("Dieser Test schlägt absichtlich fehl. Schlägt er nicht fehl, war der Test nicht gültig.")


# Führe die Tests aus
if __name__ == '__main__':
    unittest.main()