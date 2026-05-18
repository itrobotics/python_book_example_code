# 03_raise_custom.py
# 主動引發例外 / 自訂例外類別
# ─────────────────────────────────────────────

# raise：主動引發例外
def set_age(age):
    if not isinstance(age, int):
        raise TypeError(f"年齡必須是整數，收到 {type(age).__name__}")
    if age < 0 or age > 150:
        raise ValueError(f"年齡 {age} 超出合理範圍（0-150）")
    return age

try:
    print(set_age(25))
    print(set_age(-5))
except ValueError as e:
    print(f"ValueError：{e}")

try:
    print(set_age(3.14))
except TypeError as e:
    print(f"TypeError：{e}")

# ── 自訂例外類別 ──────────────────────────────────
class InsufficientFundsError(Exception):
    """餘額不足時引發此例外"""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(
            f"餘額不足：現有 {balance}，嘗試提領 {amount}（差 {amount-balance}）"
        )

class AccountLockedError(Exception):
    """帳戶被鎖定"""
    pass

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance
        self._locked = False

    def withdraw(self, amount):
        if self._locked:
            raise AccountLockedError(f"{self.owner} 的帳戶已被鎖定")
        if amount > self._balance:
            raise InsufficientFundsError(self._balance, amount)
        self._balance -= amount
        return self._balance

acc = BankAccount("Alice", 1000)
try:
    print(f"提領500後餘額：{acc.withdraw(500)}")
    print(f"提領800後餘額：{acc.withdraw(800)}")
except InsufficientFundsError as e:
    print(f"自訂例外：{e}")
    print(f"  餘額：{e.balance}，嘗試提領：{e.amount}")
