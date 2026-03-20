import unittest

class TestAssertions(unittest.TestCase):

    # **************************************************************************************************
    # assertEqual - Prüft, ob zwei Werte gleich sind
    # **************************************************************************************************
    def test_assertEqual(self):
        self.assertEqual(1, 2, "assertEqual failed")



    # **************************************************************************************************
    # assertNotEqual - Prüft, ob zwei Werte nicht gleich sind
    # **************************************************************************************************
    def test_assertNotEqual(self):
        self.assertNotEqual(1, 1, "assertNotEqual failed")



    # **************************************************************************************************
    # assertTrue - Prüft, ob der Wert True ist
    # **************************************************************************************************
    def test_assertTrue(self):
        self.assertTrue(False, "assertTrue failed")



    # **************************************************************************************************
    # assertFalse - Prüft, ob der Wert False ist
    # **************************************************************************************************
    def test_assertFalse(self):
        self.assertFalse(True, "assertFalse failed")



    # **************************************************************************************************
    # assertIs - Prüft, ob zwei Objekte identisch sind
    # **************************************************************************************************
    def test_assertIs(self):
        self.assertIs(1, 2, "assertIs failed")



    # **************************************************************************************************
    # assertIsNot - Prüft, ob zwei Objekte nicht identisch sind
    # **************************************************************************************************
    def test_assertIsNot(self):
        self.assertIsNot(1, 1, "assertIsNot failed")



    # **************************************************************************************************
    # assertIsNone - Prüft, ob der Wert None ist
    # **************************************************************************************************
    def test_assertIsNone(self):
        self.assertIsNone(1, "assertIsNone failed")



    # **************************************************************************************************
    # assertIsNotNone - Prüft, ob der Wert nicht None ist
    # **************************************************************************************************
    def test_assertIsNotNone(self):
        self.assertIsNotNone(None, "assertIsNotNone failed")



    # **************************************************************************************************
    # assertIn - Prüft, ob ein Wert in einer Sequenz enthalten ist
    # **************************************************************************************************
    def test_assertIn(self):
        self.assertIn(1, [2, 3, 4], "assertIn failed")



    # **************************************************************************************************
    # assertNotIn - Prüft, ob ein Wert nicht in einer Sequenz enthalten ist
    # **************************************************************************************************
    def test_assertNotIn(self):
        self.assertNotIn(1, [1, 2, 3], "assertNotIn failed")



    # **************************************************************************************************
    # assertIsInstance - Prüft, ob ein Objekt eine Instanz einer bestimmten Klasse ist
    # **************************************************************************************************
    def test_assertIsInstance(self):
        self.assertIsInstance(123, str, "assertIsInstance failed")



    # **************************************************************************************************
    # assertNotIsInstance - Prüft, ob ein Objekt keine Instanz einer bestimmten Klasse ist
    # **************************************************************************************************
    def test_assertNotIsInstance(self):
        self.assertNotIsInstance(123, int, "assertNotIsInstance failed")



    # **************************************************************************************************
    # assertAlmostEqual - Prüft, ob zwei Werte annähernd gleich sind
    # **************************************************************************************************
    def test_assertAlmostEqual(self):
        self.assertAlmostEqual(1.0001, 1.0002, places=4, msg="assertAlmostEqual failed")



    # **************************************************************************************************
    # assertNotAlmostEqual - Prüft, ob zwei Werte nicht annähernd gleich sind
    # **************************************************************************************************
    def test_assertNotAlmostEqual(self):
        self.assertNotAlmostEqual(1.0001, 1.0001, places=4, msg="assertNotAlmostEqual failed")



    # **************************************************************************************************
    # assertGreater - Prüft, ob der erste Wert größer ist als der zweite
    # **************************************************************************************************
    def test_assertGreater(self):
        self.assertGreater(1, 2, "assertGreater failed")



    # **************************************************************************************************
    # assertGreaterEqual - Prüft, ob der erste Wert größer oder gleich dem zweiten ist
    # **************************************************************************************************
    def test_assertGreaterEqual(self):
        self.assertGreaterEqual(1, 2, "assertGreaterEqual failed")



    # **************************************************************************************************
    # assertLess - Prüft, ob der erste Wert kleiner ist als der zweite
    # **************************************************************************************************
    def test_assertLess(self):
        self.assertLess(2, 1, "assertLess failed")



    # **************************************************************************************************
    # assertLessEqual - Prüft, ob der erste Wert kleiner oder gleich dem zweiten ist
    # **************************************************************************************************
    def test_assertLessEqual(self):
        self.assertLessEqual(2, 1, "assertLessEqual failed")



    # **************************************************************************************************
    # assertRegex - Prüft, ob ein Muster in einem Text gefunden wird
    # **************************************************************************************************
    def test_assertRegex(self):
        self.assertRegex("Hello World", r"Hi", "assertRegex failed")



    # **************************************************************************************************
    # assertNotRegex - Prüft, ob ein Muster nicht in einem Text gefunden wird
    # **************************************************************************************************
    def test_assertNotRegex(self):
        self.assertNotRegex("Hello World", r"Hello", "assertNotRegex failed")



    # **************************************************************************************************
    # assertRaises - Prüft, ob eine bestimmte Exception ausgelöst wird
    # **************************************************************************************************
    def test_assertRaises(self):
        with self.assertRaises(ValueError, msg="assertRaises failed"):
            int("a")



    # **************************************************************************************************
    # assertRaisesRegex - Prüft, ob eine bestimmte Exception mit einem bestimmten Muster ausgelöst wird
    # **************************************************************************************************
    def test_assertRaisesRegex(self):
        with self.assertRaisesRegex(ValueError, r"invalid literal", msg="assertRaisesRegex failed"):
            int("a")



    # **************************************************************************************************
    # assertLogs - Prüft, ob eine bestimmte Nachricht in den Logs enthalten ist
    # **************************************************************************************************
    def test_assertLogs(self):
        with self.assertLogs(level='INFO') as log:
            print("This is a log message", "assertLogs failed")
        self.assertIn('INFO', log.output[0], "assertLogs failed")

if __name__ == '__main__':
    unittest.main()
