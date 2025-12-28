from accounting import Ledger


def test_add_and_balance():
    l = Ledger()
    assert l.balance() == 0
    l.add(100, "Initial capital")
    l.add(-25.5, "Purchase")
    assert l.balance() == 74.5


def test_entries_are_copied():
    l = Ledger()
    l.add(10)
    e = l.entries()
    e.append({"amount": 999})
    assert l.balance() == 10
