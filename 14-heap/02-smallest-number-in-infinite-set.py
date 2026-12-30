import heapq

class SmallestInfiniteSet:

    def __init__(self):
        self.curr = 1
        self.heap = []
        self.seen = set()

    def popSmallest(self) -> int:
        if self.heap:
            num = heapq.heappop(self.heap)
            self.seen.discard(num)
            return num

        num = self.curr
        self.curr += 1
        return num

    def addBack(self, num: int) -> None:
        if num < self.curr and num not in self.seen:
            self.heap.append(num)
            self.seen.add(num)
            heapq.heapify(self.heap)