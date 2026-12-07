import heapq

class PriorityQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, value, priority):
        # Higher priority number gets served first
        heapq.heappush(
            self.queue, (-priority, value)
        )

    def dequeue(self):
        if not self.queue:
            print("Queue is Empty")
            return

        priority, value = heapq.heappop(self.queue)
        print("Deleted:", value)

    def display(self):
        elements = sorted(self.queue)

        for priority, value in elements:
            print(value, "(Priority:", -priority, ")")

pq = PriorityQueue()

pq.enqueue(10, 2)
pq.enqueue(20, 5)
pq.enqueue(30, 1)

pq.display()
pq.dequeue()
pq.display()
