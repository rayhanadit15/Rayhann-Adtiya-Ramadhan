import unittest

from savings import calculate_savings, format_rupiah, parse_amount


class SavingsTests(unittest.TestCase):
    def test_calculates_daily_and_monthly_deposits(self):
        plan = calculate_savings(target=1_000_000, current=100_000, months=3)

        self.assertEqual(plan.remaining, 900_000)
        self.assertEqual(plan.daily, 10_000)
        self.assertEqual(plan.monthly, 300_000)
        self.assertEqual(plan.days, 90)

    def test_rounds_up_so_the_target_is_reached(self):
        plan = calculate_savings(target=100, current=0, months=3)

        self.assertEqual(plan.daily, 2)
        self.assertEqual(plan.monthly, 34)

    def test_rejects_current_savings_above_target(self):
        with self.assertRaises(ValueError):
            calculate_savings(target=100, current=101, months=1)

    def test_parses_and_formats_indonesian_amounts(self):
        self.assertEqual(parse_amount("Rp 1.250.000"), 1_250_000)
        self.assertEqual(format_rupiah(1_250_000), "Rp1.250.000")


if __name__ == "__main__":
    unittest.main()
