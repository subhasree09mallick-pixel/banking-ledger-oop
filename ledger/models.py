import csv
import json
from abc import ABC, abstractmethod
from typing import Dict, List
from .exceptions import (
    AccountNotFoundError,
    InsufficientFundsError,
    InvalidAmountError,
)

class Account(ABC):
    def __init__(self, account_id: str, owner: str, balance: float = 0.0) -> None:
        if balance < 0:
            raise InvalidAmountError("Initial balance cannot be negative.")
        self.account_id = account_id
        self.owner = owner
        self.balance = float(balance)

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive.")
        self.balance += amount
        return self.balance

    @abstractmethod
    def withdraw(self, amount: float) -> float:
        pass

    def to_dict(self) -> Dict[str, object]:
        return {
            "type": self.__class__.__name__,
            "account_id": self.account_id,
            "owner": self.owner,
            "balance": round(self.balance, 2),
        }

class SavingsAccount(Account):
    def __init__(self, account_id: str, owner: str, balance: float = 0.0, interest_rate: float = 0.04) -> None:
        super().__init__(account_id, owner, balance)
        self.interest_rate = interest_rate

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise InsufficientFundsError("Insufficient funds in savings account.")
        self.balance -= amount
        return self.balance

class CheckingAccount(Account):
    def __init__(self, account_id: str, owner: str, balance: float = 0.0, overdraft_limit: float = 500.0) -> None:
        super().__init__(account_id, owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive.")
        if amount > self.balance + self.overdraft_limit:
            raise InsufficientFundsError("Withdrawal exceeds overdraft limit.")
        self.balance -= amount
        return self.balance

class BankingLedger:
    def __init__(self) -> None:
        self.accounts: Dict[str, Account] = {}

    def add_account(self, account: Account) -> None:
        self.accounts[account.account_id] = account

    def get_account(self, account_id: str) -> Account:
        if account_id not in self.accounts:
            raise AccountNotFoundError(f"Account '{account_id}' not found.")
        return self.accounts[account_id]

    def export_json(self, filepath: str) -> None:
        data: List[Dict[str, object]] = [acc.to_dict() for acc in self.accounts.values()]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def export_csv(self, filepath: str) -> None:
        fieldnames = ["type", "account_id", "owner", "balance"]
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for acc in self.accounts.values():
                writer.writerow(acc.to_dict())
