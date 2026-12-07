from collections import deque

dq = deque()

# Insert elements from rear
dq.append(10)
dq.append(20)
dq.append(30)

print("Deque:", dq)

# Insert element from front
dq.appendleft(5)

print("After Front Insertion:", dq)

# Delete element from front
dq.popleft()

print("After Front Deletion:", dq)

# Delete element from rear
dq.pop()

print("After Rear Deletion:", dq)

# Display elements
print("Final Deque:", list(dq))
