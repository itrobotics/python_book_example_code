# 03_stack_class.py
# 用類別實作 Stack（後進先出）
# ─────────────────────────────────────────────

class Stack:
    """後進先出（LIFO）的堆疊"""

    def __init__(self):
        self.__data = []         # 用 list 作為底層儲存

    def push(self, item):
        """把元素推入堆疊頂端"""
        self.__data.append(item)

    def pop(self):
        """移除並回傳頂端元素"""
        if self.is_empty():
            raise IndexError("Stack underflow：堆疊已空")
        return self.__data.pop()

    def peek(self):
        """查看頂端元素（不移除）"""
        if self.is_empty():
            raise IndexError("堆疊是空的")
        return self.__data[-1]

    def is_empty(self):
        return len(self.__data) == 0

    def size(self):
        return len(self.__data)

    def __str__(self):
        return f"Stack（頂端←）{self.__data[::-1]}"

    def __len__(self):
        return self.size()

# ── 基本操作測試 ──────────────────────────────────
s = Stack()
print(f"空的？{s.is_empty()}")

s.push(10)
s.push(20)
s.push(30)
print(s)
print(f"頂端：{s.peek()}")
print(f"大小：{len(s)}")

print(f"\npop：{s.pop()}")
print(f"pop：{s.pop()}")
print(s)

# ── 應用：括號配對檢查 ─────────────────────────────
def is_balanced(expr):
    """檢查括號是否配對正確"""
    stack = Stack()
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in expr:
        if ch in '([{':
            stack.push(ch)
        elif ch in ')]}':
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()

tests = [
    ("(a + b) * (c - d)", True),
    ("{[()]}", True),
    ("([)]", False),
    ("((())", False),
    ("", True),
]
print("\n括號配對測試：")
for expr, expected in tests:
    result = is_balanced(expr)
    status = "✓" if result == expected else "✗"
    print(f"  {status} \"{expr}\" → {result}")
