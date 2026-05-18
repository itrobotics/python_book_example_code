# 03_copy.py
# 複製：淺層（Shallow Copy）vs 深層（Deep Copy）
# ─────────────────────────────────────────────
import copy

# ── 淺層複製 ─────────────────────────────────────
a = [1, 2, 3]
b = a.copy()         # 方法一：.copy()
c = a[:]             # 方法二：切片
d = list(a)          # 方法三：list()

b.append(99)
print(f"a = {a}")    # [1, 2, 3]（不受影響）
print(f"b = {b}")    # [1, 2, 3, 99]

# 淺層複製的陷阱：巢狀物件仍然共享！
original = [[1, 2], [3, 4], [5, 6]]
shallow  = original.copy()

shallow[0].append(99)     # 修改巢狀 list
print(f"\noriginal = {original}")  # [[1, 2, 99], ...]（也被改了！）
print(f"shallow  = {shallow}")

# ── 深層複製 ─────────────────────────────────────
original2 = [[1, 2], [3, 4], [5, 6]]
deep = copy.deepcopy(original2)

deep[0].append(99)        # 修改巢狀 list
print(f"\noriginal2 = {original2}")  # [[1, 2], ...]（不受影響）
print(f"deep      = {deep}")

# 總結
print("""
淺層複製（copy / [:]）：
  - 外層是新物件，內層仍然共享
  - 適合一維 list
深層複製（copy.deepcopy）：
  - 完全獨立，連巢狀物件都是新的
  - 適合多維 list / 複雜資料結構
""")
