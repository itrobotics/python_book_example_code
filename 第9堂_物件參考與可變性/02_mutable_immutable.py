# 02_mutable_immutable.py
# 可變（Mutable）vs 不可變（Immutable）
# ─────────────────────────────────────────────

# ── 不可變（Immutable）───────────────────────────
# int, float, str, bool, tuple, frozenset
s = "hello"
print(f"id(s) before: {id(s)}")
s = s + " world"         # 建立新的字串，不是修改原本的
print(f"id(s) after:  {id(s)}")   # id 不同！

t = (1, 2, 3)
# t[0] = 99    # TypeError！Tuple 不可變

# ── 可變（Mutable）───────────────────────────────
# list, dict, set
lst = [1, 2, 3]
print(f"\nid(lst) before: {id(lst)}")
lst.append(4)            # 修改原本的物件
print(f"id(lst) after:  {id(lst)}")   # id 相同！

d = {"a": 1}
print(f"\nid(d) before: {id(d)}")
d["b"] = 2               # 修改原本的物件
print(f"id(d) after:  {id(d)}")       # id 相同！

# 可變性對函式呼叫的影響
def modify(lst):
    lst.append(99)        # 修改原物件

data = [1, 2, 3]
modify(data)
print(f"\n函式呼叫後 data = {data}")   # [1, 2, 3, 99]

def reassign(lst):
    lst = [100, 200]      # 重新指定，只影響區域變數

data2 = [1, 2, 3]
reassign(data2)
print(f"reassign 後 data2 = {data2}") # [1, 2, 3]（不受影響）
