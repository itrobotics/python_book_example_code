# 04_adt_stack.py
# ADT 實作：抽象 Stack 與具體實作
# ─────────────────────────────────────────────

class AbstractStack:
    """抽象 Stack：定義介面，不定義實作"""

    def push(self, item):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def peek(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError


class ListStack(AbstractStack):
    """用 List 實作的 Stack"""

    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)

    def __str__(self):
        return f"ListStack: {self._data}"


class LinkedNode:
    def __init__(self, val, next_node=None):
        self.val = val
        self.next = next_node

class LinkedStack(AbstractStack):
    """用 Linked List 實作的 Stack"""

    def __init__(self):
        self._head = None
        self._size = 0

    def push(self, item):
        self._head = LinkedNode(item, self._head)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        val = self._head.val
        self._head = self._head.next
        self._size -= 1
        return val

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._head.val

    def is_empty(self):
        return self._head is None

    def __len__(self):
        return self._size

    def __str__(self):
        items, node = [], self._head
        while node:
            items.append(node.val)
            node = node.next
        return f"LinkedStack: {items}"

# 測試兩種實作（多型！）
def test_stack(stack):
    print(f"測試 {type(stack).__name__}：")
    for v in [1, 2, 3, 4, 5]:
        stack.push(v)
    print(f"  {stack}")
    print(f"  peek: {stack.peek()}")
    print(f"  pop:  {stack.pop()}")
    print(f"  pop:  {stack.pop()}")
    print(f"  {stack}")
    print()

test_stack(ListStack())
test_stack(LinkedStack())
