import unittest
from calculator2 import calculator

class test_calculator(unittest.TestCase):
    def test_add(self):
        obj = calculator(2,2)
        self.assertEqual(obj.add(), 4)
    
    def test_sub(self):
        obj = calculator(3,2)
        self.assertEqual(obj.sub(), 1)
        
    def div_test(self):
        obj = calculator(2,2)

        self.assertEqual(obj.div(), 1)
