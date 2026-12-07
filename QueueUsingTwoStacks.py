class Queue:
    def __init__(self):
        self.s1 = []
        self.s2 = []

    def enqueue(self, value):
        self.s1.append(value)

    def dequeue(self):
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())

        if not self.s2:
            print("Queue is Empty")
            return

        print("Deleted:", self.s2.pop())

    def display(self):
        elements = self.s2[::-1] + self.s1
        print("Queue:", elements)


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()
q.dequeue()
q.display()
