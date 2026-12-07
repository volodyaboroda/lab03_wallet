import unittest
from wallet import Wallet


class TestWallet(unittest.TestCase):
    def setUp(self):
        self.wallet = Wallet("Тестовый пользователь", "1234", 100)

    def test_initial_balance(self):
        self.assertEqual(self.wallet.cash, 100)

    def test_add_income(self):
        self.wallet.add_income(50)
        self.assertEqual(self.wallet.cash, 150)

    def test_spend_with_correct_pin(self):
        self.assertTrue(self.wallet.spend(30, "1234"))
        self.assertEqual(self.wallet.cash, 70)

    def test_spend_with_wrong_pin(self):
        self.assertFalse(self.wallet.spend(30, "0000"))
        self.assertEqual(self.wallet.cash, 100)

    def test_spend_more_than_balance(self):
        self.assertFalse(self.wallet.spend(150, "1234"))
        self.assertEqual(self.wallet.cash, 100)

    def test_negative_balance_is_forbidden(self):
        with self.assertRaises(ValueError):
            self.wallet.cash = -1

    def test_invalid_pin_is_forbidden(self):
        with self.assertRaises(ValueError):
            self.wallet.pin = "123"

    def test_change_pin(self):
        self.assertTrue(self.wallet.change_pin("1234", "5678"))
        self.assertTrue(self.wallet.authenticate("5678"))


if __name__ == "__main__":
    unittest.main()
