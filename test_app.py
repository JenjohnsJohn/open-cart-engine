import unittest
import app


class Tests(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(app.set_quantity({},"a",99) == {"a":99})
        self.assertTrue(app.set_quantity({"a":2},"a",2) == {"a":2})
        self.assertTrue(app.set_quantity({"a":2},"a",0) == {})
        with self.assertRaises(ValueError):
            app.set_quantity({},"a",100)
