from typing import List, Dict

class Ledger:
    """Simple in-memory ledger for transactions.

    Transactions are stored as dicts with `amount` (positive for credit,
    negative for debit) and optional `description`.
    """
    def __init__(self) -> None:
        self.transactions: List[Dict] = []

    def add(self, amount: float, description: str = "") -> None:
        if not isinstance(amount, (int, float)):
            raise TypeError("amount must be a number")
        self.transactions.append({"amount": float(amount), "description": description})

    def balance(self) -> float:
        return sum(t["amount"] for t in self.transactions)

    def entries(self) -> List[Dict]:
        return list(self.transactions)
