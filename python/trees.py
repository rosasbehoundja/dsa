"""
Trees are data structure similar to LinkedList but instead of each node
pointing simply to the next node in a linear fashion, each node points
to a number of nodes.
Trees are non-linear data structures.
In trees, the order of the element is not important.
"""
##########################################################################
# BINARY TREES


class BinaryNode:
    # :) Constructor
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def __str__(self):
        return f"Node : {self.data}==== Right successor is {self.right}==== Left successor is {self.left}."

    # :) Getters
    def getData(self):
        return self.data

    def getRight(self):
        return self.right

    def getLeft(self):
        return self.left

    # :) Setters
    def setData(self, value):
        self.data = value

    def setRight(self, value):
        self.right = value

    def setLeft(self, value):
        self.left = value


class BinaryTree:
    # :) Constructor
    def __init__(self):
        self.root = None
        self.tree = []

    # root -> left -> right
    def preOrder(self, node):
        res = []
        if node is None:
            return res

        res.append(node.getData())  # Process the current node
        res += self.preOrder(node.getLeft())  # Recur on left subtree
        res += self.preOrder(node.getRight())  # Recur on right subtree
        return res

    # left -> root -> right
    def inOrder(self, node):
        pass

    # TODO
    def preOrder_Iterative(self):
        pass

    # TODO
    def postOrder(self):
        pass

    # TODO
    def postOrderIterative(self):
        pass

    # TODO
    def levelOrder(self):
        pass

    # :) Setter
    def setRoot(self, value: BinaryNode):
        self.root = value


# Let's define 7 nodes. e1 is the root node.
e1 = BinaryNode(1)
e2 = BinaryNode(2)
e3 = BinaryNode(3)
e4 = BinaryNode(4)
e5 = BinaryNode(5)
e6 = BinaryNode(6)
e7 = BinaryNode(7)

# e1 -> left: e2 -> right: e3
e1.setLeft(e2)
e1.setRight(e3)

# e2 -> left : e4 -> right : e5
e2.setLeft(e4)
e2.setRight(e5)

# e3 -> left : e6 -> right : e7
e3.setLeft(e6)
e3.setRight(e7)

# e6 & e7 have none child

# Create the binary tree bt
bt = BinaryTree()

# set e1 as root for bt
bt.setRoot(e1)

# print the preOrder of traversal
print(bt.preOrder(bt.root))
