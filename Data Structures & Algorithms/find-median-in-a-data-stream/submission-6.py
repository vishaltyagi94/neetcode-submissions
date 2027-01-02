class MedianFinder:

    def __init__(self):
        self.lower = []
        self.higher = []
        self.median = 0

    def addNum(self, num: int) -> None:
        # self.median = self.findMedian()
        if self.higher and num > self.higher[0]:
            heapq.heappush(self.higher, num)
        else:
            heapq.heappush_max(self.lower, num)
        
        difference = len(self.higher) - len(self.lower)
        if difference > 1:
            transfer = heapq.heappop(self.higher)
            heapq.heappush_max(self.lower, transfer)

        elif difference < -1:
            transfer = heapq.heappop_max(self.lower)
            heapq.heappush(self.higher, transfer)
        

    def findMedian(self) -> float:
        # print(f"lower={self.lower}")
        # print(f"higher={self.higher}\n")
        if len(self.lower) < len(self.higher):
            return self.higher[0]
        elif len(self.lower) > len(self.higher):
            return self.lower[0]
        else:
            return ((self.higher[0] if self.higher else 0) + (self.lower[0] if self.lower else 0)) / 2
        