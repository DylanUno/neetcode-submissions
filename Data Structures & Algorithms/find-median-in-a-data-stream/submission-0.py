import heapq


class MedianFinder:
    def __init__(self):
        # Max-heap for the lower half (stored as negated values for heapq).
        self.small = []
        # Min-heap for the upper half.
        self.large = []

    def addNum(self, num: int) -> None:
        # 1. Push to max-heap, then hand off its max to min-heap to keep the boundary valid.
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))

        # 2. Rebalance so len(small) is either equal to or 1 greater than len(large).
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0