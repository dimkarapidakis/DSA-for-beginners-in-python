# Linked List


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_first(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def contains(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def delete(self, value):
        if self.head is None:
            return
        if self.head.value == value:
            self.head = self.head.next
            return
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                return
            current = current.next

    def show(self):
        current = self.head
        while current is not None:
            print(current.value, end=" -> ")
            current = current.next
        print("None")


# ---- example ----

if __name__ == "__main__":
    numbers = LinkedList()
    numbers.add_last(20)
    numbers.add_last(30)
    numbers.add_first(10)
    numbers.show()

    print("contains 20:", numbers.contains(20))

    numbers.delete(20)
    numbers.show()
    print("contains 20:", numbers.contains(20))
