class LedgerError(Exception):
    """Base exception for banking ledger operations."""

class InvalidAmountError(LedgerError):
    """Raised when a deposit or withdrawal amount is zero or negative."""

class InsufficientFundsError(LedgerError):
    """Raised when an account balance cannot cover a withdrawal."""

class AccountNotFoundError(LedgerError):
    """Raised when an account ID does not exist in the ledger."""
  
