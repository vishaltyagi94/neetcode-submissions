class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        
        self.nums, self.k = nums, k
        self.nums = self.heapify()

        while len(self.nums) > k:
            self.heap_pop()

    def heapify(self):
        n = len(self.nums)
        for i in range((n//2 - 1), -1, -1):
            self._sink(i, n)
        
        return self.nums

    def heap_pop(self):
        if not self.nums:
            return None
        min_val = self.nums[0]
        last_val = self.nums.pop()

        if self.nums:
            self.nums[0] = last_val
            self._sink(0, len(self.nums))

    
    def _swim(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self.nums[idx] < self.nums[parent]:
                self.nums[parent], self.nums[idx] = self.nums[idx], self.nums[parent]
                idx = parent
            else:
                break
        

    def _sink(self, i, n):

        idx = i
        left = i*2 + 1 if i*2+1 < n else 0
        right = i*2 + 2 if i*2+2 < n else 0

        if left and self.nums[idx] > self.nums[left]:
            idx = left
        
        if right and self.nums[idx] > self.nums[right]:
            idx = right
        
        if idx != i:
            self.nums[i], self.nums[idx] = self.nums[idx], self.nums[i]
            self._sink(idx, n)
        

        # self.minHeap, self.k = self.nums, k
        
        # heapq.heapify(self.minHeap)
        
        # while len(self.minHeap) > k:
        #     heapq.heappop(self.minHeap)
        

    # Heap Push implementation
    def add(self, val: int) -> int:
        self.nums.append(val)
        self._swim(len(self.nums) - 1)
        if len(self.nums) > self.k:
            self.heap_pop()
        return self.nums[0]
        # self._swim(len(self.nums)-1)
        # heapq.heappush(self.minHeap, val)
        
        # if len(self.minHeap) > self.k:
        #     heapq.heappop(self.minHeap)
        
        # return self.minHeap[0]