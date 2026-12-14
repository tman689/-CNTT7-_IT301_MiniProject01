class _Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def peek(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def enqueue(self, value):
        # HOAN_THIEN: thêm vào cuối hàng đợi O(1)
        new_node = _Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        # HOAN_THIEN: lấy phần tử ở đầu hàng đợi O(1)
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        removed = self.head
        self.head = self.head.next
        self._size -= 1
        if self.head is None:
            self.tail = None
        return removed.value

    def roi_hang(self, value):
        # HOAN_THIEN: xoá node đầu tiên có giá trị bằng value, giữ head, tail, _size chính xác
        prev = None
        curr = self.head
        while curr is not None:
            if curr.value == value:
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                if curr is self.tail:
                    self.tail = prev
                self._size -= 1
                if self._size == 0:
                    self.head = None
                    self.tail = None
                return True
            prev = curr
            curr = curr.next
        return False

    def to_list(self):
        result = []
        curr = self.head
        while curr is not None:
            result.append(curr.value)
            curr = curr.next
        return result


class LinkedStack:
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def push(self, value):
        # HOAN_THIEN: đẩy phần tử vào đỉnh ngăn xếp O(1)
        self.head = _Node(value, self.head)
        self._size += 1

    def pop(self):
        # HOAN_THIEN: lấy phần tử ở đỉnh ngăn xếp O(1)
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        removed = self.head
        self.head = self.head.next
        self._size -= 1
        return removed.value

    def peek(self):
        # HOAN_THIEN: xem phần tử ở đỉnh ngăn xếp O(1)
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def clear(self):
        # HOAN_THIEN: làm rỗng ngăn xếp O(1)
        self.head = None
        self._size = 0