"""
Queues are data structure used to store data.
Definition : Queue is an ordered list in which insertions are done at one end
            and deletions are done at other end.
The first element in the queue is the first out.
"""


class Queue:
    def __init__(self):
        self.list = []

    def __str__(self):
        return str(self.list)

    # return whetever the queue is empty or not
    def isEmpty(self):
        return len(self.list) == 0

    # insert element at the end of the queue
    def enqueue(self, data):
        self.list.append(data)

    # remove element at the front of the queue
    def dequeue(self):
        if self.isEmpty():
            print("Queue is empty")
            return
        self.list.pop(0)

    # return size of the queue
    def size(self):
        return len(self.list)

    # return element in front of the queue
    def front(self):
        return self.list[0]

    # return last element of the queue
    def last(self):
        return self.list[-1]
