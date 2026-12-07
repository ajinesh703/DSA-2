from collections import deque

class Stack:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, value):
        self.q2.append(value)

        while self.q1:
            self.q2.append(self.q1.popleft())

        self.q1, self.q2 = self.q2, self.q1

    def pop(self):
        if not self.q1:
            print("Stack is Empty")
            return

        print("Deleted:", self.q1.popleft())

    def top(self):
        if not self.q1:
            print("Stack is Empty")
            return

        print("Top:", self.q1[0])

    def display(self):
        print("Stack:", list(self.q1))


s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()
s.top()
s.pop()
s.display()
