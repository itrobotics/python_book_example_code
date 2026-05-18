# 02_private_str.py
# 私有屬性 / __str__ / 類別屬性 vs 實例屬性
# ─────────────────────────────────────────────

class BankAccount:
    # 類別屬性（所有實例共享）
    bank_name = "Python 銀行"
    interest_rate = 0.03

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance   # __開頭 = 私有屬性（name mangling）

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("存款金額必須大於零")
        self.__balance += amount
        print(f"存入 {amount}，餘額：{self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("餘額不足！")
            return False
        self.__balance -= amount
        print(f"提領 {amount}，餘額：{self.__balance}")
        return True

    def get_balance(self):        # 透過方法讀取私有屬性
        return self.__balance

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate
        self.__balance += interest
        print(f"加計利息 {interest:.2f}，新餘額：{self.__balance:.2f}")

    def __str__(self):           # print(account) 時顯示的內容
        return f"[{BankAccount.bank_name}] {self.owner} 的帳戶，餘額：{self.__balance}"

# 測試
acc = BankAccount("Alice", 1000)
print(acc)                    # 呼叫 __str__

acc.deposit(500)
acc.withdraw(200)
acc.add_interest()

print(f"目前餘額：{acc.get_balance():.2f}")
# print(acc.__balance)        # AttributeError！私有屬性不能直接存取

# 類別屬性
print(f"\n銀行名稱：{BankAccount.bank_name}")
print(f"利率：{BankAccount.interest_rate}")
BankAccount.interest_rate = 0.05   # 修改類別屬性，影響所有實例

acc2 = BankAccount("Bob", 2000)
acc2.add_interest()
