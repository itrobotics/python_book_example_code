# 02_else_finally.py
# else：沒有例外才執行；finally：無論如何都執行
# ─────────────────────────────────────────────

def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("  除數不能為零！")
        return None
    else:
        # 只有 try 沒有發生例外時才執行
        print(f"  成功：{a} / {b} = {result:.2f}")
        return result
    finally:
        # 不管有沒有例外都會執行（常用於資源清理）
        print("  finally 執行（釋放資源）")

print("=== 測試 10/2 ===")
safe_divide(10, 2)

print("\n=== 測試 10/0 ===")
safe_divide(10, 0)

# 實際應用：確保檔案被關閉
print("\n=== 檔案操作 ===")
try:
    f = open("test_output.txt", "w")
    f.write("Hello, World!\n")
    print("  寫入成功")
except IOError as e:
    print(f"  檔案錯誤：{e}")
finally:
    f.close()
    print("  檔案已關閉（finally 確保執行）")
    import os
    os.remove("test_output.txt")   # 清除測試檔

# 推薦用 with 語句取代 finally 關閉檔案
print("\n=== with 語句（推薦）===")
try:
    with open("test2.txt", "w") as f:
        f.write("使用 with 語句\n")
    print("  寫入完成，with 自動關閉")
except IOError as e:
    print(f"  錯誤：{e}")
finally:
    import os
    if os.path.exists("test2.txt"):
        os.remove("test2.txt")
