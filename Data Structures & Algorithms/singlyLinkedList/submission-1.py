class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
    
    def get(self, index: int) -> int:
        cur = self.head
        i = 0
        while cur:
            if i == index:
                return cur.val
            i += 1
            cur = cur.next
        return -1

    def insertHead(self, val: int) -> None:
        node = Node(val)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head = node

    def insertTail(self, val: int) -> None:
        node = Node(val)
        if self.tail is None:
            self.tail = node
            self.head = node
        else:
            self.tail.next = node
            self.tail = node

    def remove(self, index: int) -> bool:
        if self.head is None or index < 0:
            return False
        if index == 0:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return True
        cur = self.head
        i = 0
        while cur and i < index - 1:
            cur = cur.next
            i += 1

        if cur is None or cur.next is None:
            return False

        if cur.next == self.tail:
            self.tail = cur

        cur.next = cur.next.next
        return True     

    def getValues(self) -> List[int]:
        res = []
        cur = self.head
        while cur:
            res.append(cur.val)
            cur = cur.next
        return res
