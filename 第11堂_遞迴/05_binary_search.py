# 05_binary_search.py
# 二分搜尋（Binary Search）遞迴版
# ─────────────────────────────────────────────

def binary_search(arr, target, low, high):
    """在已排序的 arr[low..high] 中搜尋 target"""
    # 終止條件：搜尋範圍空了
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)   # 找右半
    else:
        return binary_search(arr, target, low, mid - 1)    # 找左半

# 測試
data = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(f"陣列：{data}")

for target in [23, 72, 1, 100]:
    idx = binary_search(data, target, 0, len(data) - 1)
    if idx >= 0:
        print(f"  找到 {target}，索引 = {idx}")
    else:
        print(f"  找不到 {target}")

# 比較：迴圈版二分搜尋
def binary_search_iter(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

print(f"\n迴圈版：找 56 → 索引 {binary_search_iter(data, 56)}")
