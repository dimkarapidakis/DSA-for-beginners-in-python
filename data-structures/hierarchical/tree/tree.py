# Binary Search Tree

from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class Tree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        node = Node(value)
        if self.root is None:
            self.root = node
            return
        current = self.root
        while True:
            if value == current.value:
                return
            if value < current.value:
                if current.left is None:
                    current.left = node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = node
                    return
                current = current.right

    def contains(self, value):
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            if value < current.value:
                current = current.left
            else:
                current = current.right
        return False

    # left, node, right
    def in_order(self, node):
        if node is None:
            return []
        return self.in_order(node.left) + [node.value] + self.in_order(node.right)

    # level by level, with a queue
    def level_order(self):
        result = []
        queue = deque()
        if self.root is not None:
            queue.append(self.root)
        while len(queue) > 0:
            node = queue.popleft()
            result.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        return result


# ---- example ----

if __name__ == "__main__":
    tree = Tree()
    for i in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(i)

    print("in-order:   ", tree.in_order(tree.root))
    print("level-order:", tree.level_order())
    print("contains 60:", tree.contains(60))
    print("contains 65:", tree.contains(65))
