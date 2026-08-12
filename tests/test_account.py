import os
import sys

import pytest

# Ensure the package in src/ is importable during tests
SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
sys.path.insert(0, SRC)

from student_account import BankAccount


def test_init_valid():
    acc = BankAccount("Alice", 100)
    assert acc.owner == "Alice"
    assert acc.balance == 100.0
    assert acc.transaction_count == 0


def test_init_empty_owner_raises():
    with pytest.raises(ValueError):
        BankAccount("", 0)


def test_init_negative_balance_raises():
    with pytest.raises(ValueError):
        BankAccount("Bob", -10)


def test_deposit_increases_balance_and_transactions():
    acc = BankAccount("Alice", 100)
    new = acc.deposit(50)
    assert new == 150.0
    assert acc.balance == 150.0
    assert acc.transaction_count == 1


def test_deposit_invalid_amount():
    acc = BankAccount("A", 0)
    with pytest.raises(ValueError):
        acc.deposit(0)
    with pytest.raises(ValueError):
        acc.deposit(-5)


def test_withdraw_reduces_balance_and_transactions():
    acc = BankAccount("A", 100)
    new = acc.withdraw(40)
    assert new == 60.0
    assert acc.balance == 60.0
    assert acc.transaction_count == 1


def test_withdraw_insufficient_funds():
    acc = BankAccount("A", 50)
    with pytest.raises(ValueError):
        acc.withdraw(100)


def test_withdraw_invalid_amount():
    acc = BankAccount("A", 50)
    with pytest.raises(ValueError):
        acc.withdraw(0)


def test_transfer_to_and_type_check():
    a = BankAccount("A", 100)
    b = BankAccount("B", 10)
    a.transfer_to(b, 30)
    assert a.balance == 70.0
    assert b.balance == 40.0
    assert a.transaction_count == 1
    assert b.transaction_count == 1
    with pytest.raises(TypeError):
        a.transfer_to("not an account", 10)


def test_monthly_interest():
    acc = BankAccount("A", 1200)
    interest = acc.monthly_interest(0.12)
    assert pytest.approx(interest, rel=1e-9) == 12.0
    assert pytest.approx(acc.balance) == 1212.0
    assert acc.transaction_count == 1


def test_statement_no_transactions():
    acc = BankAccount("A", 0)
    s = acc.statement()
    assert "Owner: A" in s
    assert "No transactions." in s


def test_statement_with_transactions():
    acc = BankAccount("A", 100)
    acc.deposit(50)
    s = acc.statement()
    assert "Transactions: 1" in s
    assert "Balance: 150.00" in s
