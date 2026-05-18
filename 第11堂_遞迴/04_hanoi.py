# 04_hanoi.py
# 河內塔（Towers of Hanoi）
# ─────────────────────────────────────────────

def hanoi(n, source, target, auxiliary):
    """
    把 n 個圓盤從 source 移到 target，借助 auxiliary
    終止條件：n == 1，直接移動
    """
    if n == 1:
        print(f"  移動圓盤 1：{source} → {target}")
        return

    # 第一步：把上面 n-1 個從 source 移到 auxiliary
    hanoi(n - 1, source, auxiliary, target)
    # 第二步：把最大的圓盤從 source 移到 target
    print(f"  移動圓盤 {n}：{source} → {target}")
    # 第三步：把 n-1 個從 auxiliary 移到 target
    hanoi(n - 1, auxiliary, target, source)

# 測試 3 個圓盤
n = 3
print(f"河內塔（{n} 個圓盤）：")
hanoi(n, "A", "C", "B")
print(f"  共需 {2**n - 1} 步")

# 步數分析
print("\n步數表：")
for i in range(1, 9):
    print(f"  {i} 個圓盤需要 {2**i - 1:4d} 步")
