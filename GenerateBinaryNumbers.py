from collections import deque

def generate_binary(n):
    q = deque()

    q.append("1")

    for _ in range(n):
        current = q.popleft()

        print(current, end=" ")

        q.append(current + "0")
        q.append(current + "1")


n = int(input("Enter N: "))

generate_binary(n)
