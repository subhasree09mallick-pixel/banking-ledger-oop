import os
import tempfile
import unittest
from ledger.exceptions import InsufficientFundsError, InvalidAmountError
from ledger.models import BankingLedger, CheckingAccount, SavingsAccount

class TestBankingLedger(unittest.TestCase):
    def test_transactions_and_exceptions(self):
        ledger = BankingLedger()
        savings = SavingsAccount("S101", "Alice", 1000.0)
        checking = CheckingAccount("C202", "Bob", 200.0, overdraft_limit=300.0)
        ledger.add_account(savings)
        ledger.add_account(checking)

        savings.deposit(500.0)
        self.assertEqual(savings.balance, 1500.0)

        with self.assertRaises(InsufficientFundsError):
            savings.withdraw(2000.0)

        with self.assertRaises(InvalidAmountError):
            checking.deposit(-50.0)

        checking.withdraw(450.0)
        self.assertEqual(checking.balance, -250.0)

    def test_json_and_csv_persistence(self):
        ledger = BankingLedger()
        ledger.add_account(SavingsAccount("S101", "Alice", 1200.0))

        with tempfile.TemporaryDirectory() as tmpdir:
            json_path = os.path.join(tmpdir, "ledger.json")
            csv_path = os.path.join(tmpdir, "ledger.csv")
            ledger.export_json(json_path)
            ledger.export_csv(csv_path)
            self.assertTrue(os.path.exists(json_path))
            self.assertTrue(os.path.exists(csv_path))

if __name__ == "__main__":
    unittest.main()
