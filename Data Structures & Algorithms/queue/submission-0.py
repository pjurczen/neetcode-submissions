class Node:

    def __init__(self, val: int, prev: 'Node | None' = None, next: 'Node | None' = None):
        self.val = val
        self.prev = prev
        self.next = next


class Deque:
    
    def __init__(self):
        self.head = Node(val=-1)
        self.tail = Node(val=-1)
        self.tail.prev = self.head
        self.head.next = self.tail

    def isEmpty(self) -> bool:
        return self.head.next is self.tail

    def append(self, value: int) -> None:
        node = Node(val=value)
        tmp = self.tail.prev
        tmp.next = node
        self.tail.prev = node
        node.prev = tmp
        node.next = self.tail
        

    def appendleft(self, value: int) -> None:
        node = Node(val=value)
        tmp = self.head.next
        tmp.prev = node
        self.head.next = node
        node.prev = self.head
        node.next = tmp

    def pop(self) -> int:
        if self.tail.prev is self.head:
            return -1
        node = self.tail.prev
        node.prev.next = self.tail
        self.tail.prev = node.prev
        return node.val

    def popleft(self) -> int:
        if self.head.next is self.tail:
            return -1
        node = self.head.next
        node.next.prev = self.head
        self.head.next = node.next
        return node.val
