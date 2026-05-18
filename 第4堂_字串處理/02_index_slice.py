# 02_index_slice.py
# 索引與切片：s[i] / s[start:stop:step]
# ─────────────────────────────────────────────
s = "Hello, Python!"
#    0123456789...
#    正索引：0 是第一個
#    負索引：-1 是最後一個

# 索引（Index）
print(s[0])     # H
print(s[6])     # P
print(s[-1])    # !
print(s[-7])    # P

# 切片（Slice）：s[start:stop]，不含 stop
print(s[0:5])    # Hello
print(s[7:13])   # Python
print(s[:5])     # Hello（start 省略 = 從頭）
print(s[7:])     # Python!（stop 省略 = 到尾）
print(s[:])      # Hello, Python!（全部）

# 切片加步進：s[start:stop:step]
print(s[::2])    # 每2個取1個：Hlo yhn
print(s[::-1])   # 反轉字串：!nohtyP ,olleH

# 字串是不可變的，切片會回傳新字串
sub = s[7:13]
print(sub)       # Python

# 實用：判斷字串是否為回文
word = "racecar"
is_palindrome = (word == word[::-1])
print(f"{word} 是回文：{is_palindrome}")
