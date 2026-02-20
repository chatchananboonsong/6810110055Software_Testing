from fizz.fizzbuzz_logic import fizzbuzz
import unittest
class TestFizzBuzz(unittest.TestCase):

    # 1. Test Fizz (Divisible by 3)
    def test_give_3_should_return_fizz(self):
        self.assertEqual(fizzbuzz(3), "Fizz")

    # 2. Test Buzz (Divisible by 5)
    def test_give_5_should_return_buzz(self):
        self.assertEqual(fizzbuzz(5), "Buzz")

    # 3. Test FizzBuzz (Divisible by both 3 and 5)
    def test_give_15_should_return_fizzbuzz(self):
        self.assertEqual(fizzbuzz(15), "FizzBuzz")

    # 4. Test another FizzBuzz case (e.g., 30)
    def test_give_30_should_return_fizzbuzz(self):
        self.assertEqual(fizzbuzz(30), "FizzBuzz")

    # 5. Test a normal number (Not divisible by 3 or 5)
    def test_give_2_should_return_2(self):
        self.assertEqual(fizzbuzz(2), "2")