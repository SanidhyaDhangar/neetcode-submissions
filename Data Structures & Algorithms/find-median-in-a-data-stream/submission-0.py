import heapq

class MedianFinder:

    def __init__(self):
        self.small = []  # max-heap (store negated values)
        self.large = []  # min-heap

    def addNum(self, num: int) -> None:
        # Push to max-heap (small), then move largest from small to large
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))

        # Keep small's size >= large's size
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0