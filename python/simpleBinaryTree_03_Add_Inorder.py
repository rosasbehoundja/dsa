# This library will only be used to draw the binary tree on the screen
from Tree import drawTree


class BinaryTree:

    def __init__(self, value):

        self.left = None
        self.right = None
        self.value = value

    def insert(self, data):
        if self.value:
            if data < self.value:
                if self.left is None:
                    self.left = BinaryTree(data)
                else:
                    self.left.insert(data)
            elif data > self.value:
                if self.right is None:
                    self.right = BinaryTree(data)
                else:
                    self.right.insert(data)
        else:
            self.value = data

    def PrintTree(self):
        if self.left:
            self.left.PrintTree()
        print(self.value),
        if self.right:
            self.right.PrintTree()

# Inorder traversal
# Left -> Root -> Right
    def inorderTraversal(self, root):
        res = []
        if root:
            res = self.inorderTraversal(root.left)
            res.append(root.value)
            res = res + self.inorderTraversal(root.right)
        return res

# Inorder traversal
# Left -> Root -> Right
    def inOrder2(self):
        res = []
        if self:
            res = self.inorderTraversal(self.left)
            res.append(self.value)
            res = res + self.inorderTraversal(self.right)
        return res

    def inOrder(self):
        if self.left:
            self.left.inOrder()
        if self.value:
            print(self.value)
        if self.right:
            self.right.inOrder()

# Preorder traversal
# Root -> Left ->Right
    def preorderTraversal(self, root):
        res = []
        res.append(root.value)
        if root:
            res.append(root.value)
            res = res + self.preorderTraversal(root.left)
            res = res + self.preorderTraversal(root.right)
        return res

# Postorder traversal
# Left ->Right -> Root
    def postorderTraversal(self, root):
        res = []
        if root:
            res = self.postorderTraversal(root.left)
            res = res + self.postorderTraversal(root.right)
            res.append(root.value)
        return res


# MAIN TEST
root = BinaryTree(52)
root.insert(50)
root.insert(55)
root.insert(60)
root.insert(20)
root.insert(52)

root1 = BinaryTree(30)
root1.insert(16)
root1.insert(9)
root1.insert(20)
root1.insert(40)
root1.PrintTree()

# inorder(root)
drawTree(root1)
# print(root.inOrder())

# drawTree(root1)
# print(root1.postorderTraversal(root1))
