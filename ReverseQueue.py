from collections import deque

def reverse_queue(q):
    stack = []

    while q:
        stack.append(q.popleft())

    while stack:
        q.append(stack.pop())


q = deque([10, 20, 30, 40, 50])

print("Original Queue:", list(q))

reverse_queue(q)

print("Reversed Queue:", list(q))
