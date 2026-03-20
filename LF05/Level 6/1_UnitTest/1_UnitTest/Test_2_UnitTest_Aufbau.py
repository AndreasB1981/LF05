import unittest
from Calculator import Calculator
import sys

# Farb-Codes definieren
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
RESET = '\033[0m'  # Zum Zurücksetzen auf Standardfarbe

#**************************************************************************************************
# setUpModule - wird einmal vor allen Tests im Modul ausgeführt
#**************************************************************************************************
def setUpModule():
    print(f"{RED}setUpModule(): wird einmal am Anfang des Moduls ausgeführt (vor allen Tests).{RESET}")
    sys.stdout.flush()


#**************************************************************************************************
# tearDownModule - wird einmal nach allen Tests im Modul ausgeführt
#**************************************************************************************************
def tearDownModule():
    print(f"{GREEN}tearDownModule(): wird einmal am Ende des Moduls ausgeführt (nach allen Tests im Modul).{RESET}")
    sys.stdout.flush()


class TestCalculator(unittest.TestCase):

    # **************************************************************************************************
    # setUpClass - wird einmal vor allen Tests in der Testklasse ausgeführt
    # **************************************************************************************************
    @classmethod
    def setUpClass(cls):
        print(f"{YELLOW}setUpClass(cls): wird einmal am Anfang der Testklasse ausgeführt (vor den Tests der Klasse).{RESET}")
        sys.stdout.flush()

    # **************************************************************************************************
    # tearDownClass - wird einmal nach allen Tests in der Testklasse ausgeführt
    # **************************************************************************************************
    @classmethod
    def tearDownClass(cls):
        print(f"{BLUE}tearDownClass(cls): wird einmal am Ende der Testklasse ausgeführt (nach allen Tests der Klasse).{RESET}")
        sys.stdout.flush()

    # **************************************************************************************************
    # setUp - wird vor jedem Test ausgeführt
    # **************************************************************************************************
    def setUp(self):
        print(f"{MAGENTA}setUp(self): wird vor jedem einzelnen Test in der Testklasse ausgeführt{RESET}")
        sys.stdout.flush()

    # **************************************************************************************************
    # tearDown - wird nach jedem Test ausgeführt
    # **************************************************************************************************
    def tearDown(self):
        print(f"{CYAN}tearDown(self): wird nach jedem einzelnen Test in der Testklasse ausgeführt{RESET}")
        sys.stdout.flush()


# **************************************************************************************************
# die folgende Methode ist selbst formuliert. Hier finden die eigentlichen Tests statt
# Es wird nach dem Triple-A Verfahren vorgegangen. ( Arrange, Act, Assert )
# **************************************************************************************************

    def test_somthing1(self):
        print("\t ++ hier findet ein Test statt. ++")

        # Arrange
        testObject = Calculator()
        expected = 2

        # Act
        result = testObject.add(1, 1)

        # Assert
        self.assertEqual(expected, result)

if __name__ == '__main__':
    unittest.main()