import unittest
from datetime import date

from main import calculate_age


class CalculateAgeTests(unittest.TestCase):
    def test_birthday_boundary(self) -> None:
        birth_date = date(2000, 6, 15)
        self.assertEqual(calculate_age(birth_date, date(2025, 6, 14)), 24)
        self.assertEqual(calculate_age(birth_date, date(2025, 6, 15)), 25)

    def test_leap_day_birthday(self) -> None:
        birth_date = date(2000, 2, 29)
        self.assertEqual(calculate_age(birth_date, date(2025, 2, 28)), 24)
        self.assertEqual(calculate_age(birth_date, date(2025, 3, 1)), 25)

    def test_future_date_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            calculate_age(date(2026, 1, 1), date(2025, 12, 31))


if __name__ == '__main__':
    unittest.main()
