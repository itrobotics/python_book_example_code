# 02_list_methods.py
# 串列常用方法
# ─────────────────────────────────────────────
lst = [3, 1, 4, 1, 5, 9, 2, 6]

# ── 新增 ─────────────────────────────────────────
lst.append(7)        # 加到末尾
print(f"append(7): {lst}")

lst.insert(2, 99)    # 在索引2插入99
print(f"insert(2,99): {lst}")

lst.extend([10, 11]) # 在末尾加入多個元素
print(f"extend: {lst}")

# ── 刪除 ─────────────────────────────────────────
lst2 = [10, 20, 30, 20, 40]
lst2.remove(20)      # 刪除第一個值為20的元素
print(f"remove(20): {lst2}")

popped = lst2.pop()      # 刪除並回傳最後一個
print(f"pop(): {lst2}, 被刪的是 {popped}")

popped2 = lst2.pop(1)    # 刪除並回傳索引1
print(f"pop(1): {lst2}, 被刪的是 {popped2}")

del lst2[0]          # 刪除索引0
print(f"del [0]: {lst2}")

lst2.clear()         # 清空串列
print(f"clear(): {lst2}")

# ── 排序 ─────────────────────────────────────────
nums = [5, 2, 8, 1, 9, 3]
nums.sort()                       # 原地升序排序
print(f"sort(): {nums}")

nums.sort(reverse=True)           # 原地降序
print(f"sort(reverse=True): {nums}")

words = ["banana", "apple", "cherry", "date"]
words.sort(key=len)               # 按長度排序
print(f"sort(key=len): {words}")

# sorted()：回傳新串列，不修改原本的
original = [5, 2, 8, 1, 9, 3]
new_lst = sorted(original)
print(f"sorted(): {new_lst}, 原本: {original}")

nums2 = [3, 1, 4, 1, 5]
nums2.reverse()     # 原地反轉
print(f"reverse(): {nums2}")

# ── 查詢 ─────────────────────────────────────────
lst3 = [10, 20, 30, 20, 10]
print(f"index(20): {lst3.index(20)}")     # 第一個20的索引
print(f"count(20): {lst3.count(20)}")     # 20出現次數
