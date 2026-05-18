# 01_if_basic.py
# if 基本結構：單一條件判斷
# ─────────────────────────────────────────────
score = 75

# 基本 if
if score >= 60:
    print("通過！")

# 縮排是結構，不是裝飾
if score >= 60:
    print("通過")
    print("恭喜你")      # 兩行都屬於 if 區塊
print("這行不論如何都執行")  # 不屬於 if

# if 的條件可以是任何運算式
x = 10
if x:                    # 非零數字 → True
    print("x 是非零值")

name = "Alice"
if name:                 # 非空字串 → True
    print(f"你好，{name}")

lst = [1, 2, 3]
if lst:                  # 非空串列 → True
    print("串列有內容")
