from collections import deque

def reverse_first_k(q, k):
    if k <= 0 or k > len(q):
        print("Invalid K value")
        return

    stack = []

    # Remove first K elements
    for _ in range(k):
        stack.append(q.popleft())

    # Insert them in reverse order
    while stack:
        q.append(stack.pop())

    # Move remaining elements to the rear
    for _ in range(len(q) - k):
        q.append(q.popleft())


q = deque([1, 2, 3, 4, 5])

k = 3

print("Original Queue:", list(q))

reverse_first_k(q, k)

print("Modified Queue:", list(q))
