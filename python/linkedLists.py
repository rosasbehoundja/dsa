"""
LinkedLists are data structures used for storing collections of data.
Particularly, linkedList follow some properties:
 - successive elements are connected by pointers
 - the last element points to NULL
 - can grow or shrink in size during execution of a program
 - can be made just as long as required
 - doesn't wate memory space (but take some extra memory for pointers)

LinkedList are called Abstract Data Type. The following are there operations :
 - Insert : insert an element into the list
 - Delete : removes and returns the specified position element from the list
 - Delete List : removes all element of the list
 - Count : returns the number of element in the list
 - Find n_th node form the end of the list
"""


class Node:
    # :) Constructor
    def __init__(self, data):
        self.data = data
        self.next = None

    def __str__(self):
        return str(self.data)
    # :) Setter

    def setData(self, value):
        self.data = value

    def setNext(self, value):
        self.next = value

    # :) Getter
    def getData(self):
        return self.data

    def getNext(self):
        return self.next

    # :) Other attributes
    def hasNext(self):
        return self.next


class SimpleLinkedList:
    # :) Constructor
    def __init__(self):
        self.head = None

    def __str__(self):
        result = []
        node = self.head

        while node:
            result.append(node.__str__())
            node = node.next

        return str(result)

    # :) Setter
    def insertBeginning(self, value):
        newNode = Node(value)
        newNode.next = self.head
        self.head = newNode

    def insertEnd(self, value):
        newNode = Node(value)
        node = self.head
        while node.hasNext():
            node = node.next
        # add newNode to the linkedList
        node.setNext(newNode)

    def insertIntoMiddle(self, position: int, value):
        newNode = Node(value)
        node = self.head
        count = 1

        if self.listLength() < position or position < 0:
            print("Overflow...the list is too small")
            return
        elif position == 0:
            self.insertBeginning(newNode)
        elif position == self.listLength():
            self.insertEnd(newNode)
        else:
            while count != position:
                node = node.getNext()
                count += 1
            newNode.setNext(node.getNext())
            node.setNext(newNode)

    def deleteBeginning(self):
        self.head = self.head.getNext()

    def deleteEnd(self):
        node = self.head
        count = 1
        while count < (self.listLength() - 1):
            node = node.getNext()
            count += 1
        node.setNext(None)

    def deleteMiddle(self, position: int):
        if position < 0 or position > self.listLength():
            print("Position not found")
            return
        elif position == 0:
            self.deleteBeginning()
        elif position == self.listLength()-1:
            self.deleteEnd()
        else:
            count = 0
            node = self.head
            while count < position - 1:
                count += 1
                node = node.getNext()

            node.setNext(node.getNext().getNext())

    def deleteAll(self):
        self.head = None

    # :) Getter
    def listLength(self):
        current = self.head
        count = 0
        while current:
            count += 1
            current = current.getNext()
        return count


# create LinkedList
L1 = SimpleLinkedList()

# create node
e1 = Node("Mon")

# add node at head of the linkedList
L1.insertBeginning(e1)

# print linkedList
print(L1.__str__())

# create node e2 & add it to the LinkedList
e2 = Node("Tues")
L1.insertEnd("Tues")

# print linkedList
print(L1.__str__())

# create node e3 & add it to the LinkedList
e3 = Node("Wed")
L1.insertEnd("Wed")

# print linkedList
print(L1.__str__())

# create node e4 & add it to the LinkedList
e4 = Node("Thurs")
L1.insertEnd(e4)

# print linkedList
print(L1.__str__())

# set e1 value to Sun
e5 = Node("Rosas")
L1.insertIntoMiddle(2, e5)

# print linkedList
print(L1.__str__())
L1.deleteMiddle(7)

# print linkedList
print(L1.__str__())
