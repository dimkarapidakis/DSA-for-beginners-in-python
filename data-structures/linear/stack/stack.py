# Stack


class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0


# Classic use: are the brackets balanced?
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for i in text:
        if i in "([{":
            stack.push(i)
        elif i in pairs:
            if stack.pop() != pairs[i]:
                return False
    return stack.is_empty()


# ---- example ----

if __name__ == "__main__":
    plates = Stack()
    plates.push(1)
    plates.push(2)
    plates.push(3)
    print("pop: ", plates.pop())
    print("peek:", plates.peek())

    print("([]) balanced:", balanced("([])"))
    print("([)] balanced:", balanced("([)]"))
    print("((   balanced:", balanced("(("))
