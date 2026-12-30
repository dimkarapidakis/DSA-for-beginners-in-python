# Queue, built with linked nodes


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.back = None

    def enqueue(self, value):
        node = Node(value)
        if self.back is None:
            self.front = node
            self.back = node
        else:
            self.back.next = node
            self.back = node

    def dequeue(self):
        if self.front is None:
            return None
        value = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.back = None
        return value

    def is_empty(self):
        return self.front is None


# ---- example ----

if __name__ == "__main__":
    line = Queue()
    line.enqueue("Anna")
    line.enqueue("Bob")
    line.enqueue("Chris")

    while not line.is_empty():
        print("served:", line.dequeue())

    print("empty line gives:", line.dequeue())
