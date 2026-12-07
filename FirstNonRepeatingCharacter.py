from collections import deque

def first_non_repeating(string):
    q = deque()
    freq = {}

    for ch in string:

        freq[ch] = freq.get(ch, 0) + 1

        q.append(ch)

        # Remove repeating characters
        while q and freq[q[0]] > 1:
            q.popleft()

        if q:
            print(q[0], end=" ")
        else:
            print("-1", end=" ")


string = input("Enter a string: ")

first_non_repeating(string)
