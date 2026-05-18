# 03_while_loop.py
# while 迴圈：條件成立就繼續
# ─────────────────────────────────────────────

# 基本 while
count = 0
while count < 5:
    print(count, end=" ")
    count += 1            # 一定要改變條件，否則無窮迴圈
print()

# 用 while 做「不知道要跑幾次」的事
total = 0
n = int(input("請輸入正整數（輸入 0 結束）："))
while n != 0:
    total += n
    n = int(input("請輸入正整數（輸入 0 結束）："))
print(f"總和：{total}")

# 猜數字遊戲
import random
secret = random.randint(1, 100)
guess = 0
attempts = 0
while guess != secret:
    guess = int(input("猜一個 1-100 的數字："))
    attempts += 1
    if guess < secret:
        print("太小了！")
    elif guess > secret:
        print("太大了！")
print(f"正確！你猜了 {attempts} 次")
