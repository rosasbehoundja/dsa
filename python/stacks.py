"""
Stacks are simple data structure used for storing data
(similar to linked Lists). In a stack, the order in which the data arrives
is important.
Definition : Stack is an ordered list in which insertion and deletion are done
at one end, called top. The last element inserted is the first one to be
deleted.
"""


class Stack:
    # :) Constructor
    def __init__(self):
        self.list = []

    def __str__(self):
        return str(self.list)

    # Add element at the bottom of the stack
    def push(self, data):
        self.list.append(data)

    # removes the last element inserted in the stack
    def pop(self):
        if self.isEmpty():
            print("Stack is already empty.")
            return
        self.list.pop()

    # return the first element of the stack without changing the stack
    def top(self):
        if self.isEmpty():
            print("Stack is empty.")
            return
        return self.list[0]

    # return the last element inserted in the stack
    def peek(self):
        if self.isEmpty():
            print("Stack is empty.")
            return
        return self.list[-1]

    # return the number of elements stored in the stack
    def size(self):
        return len(self.list)

    # return whetever the stack is empty or not
    def isEmpty(self):
        return len(self.list) == 0


s = Stack()
s.push("Monday")
s.push("Tues")
s.push("Wednes")
s.push("Thurs")
s.push("Fri")
s.push("Satur")
s.push("Sun")
print(s.pop())
print(s.__str__())
