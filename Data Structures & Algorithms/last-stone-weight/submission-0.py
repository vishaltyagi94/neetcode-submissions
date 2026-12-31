class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            big = heapq.heappop_max(stones)
            small = heapq.heappop_max(stones)
            rem = big - small
            # print(f"{big} - {small}={rem}")
            # print(stones)
            if rem:
                heapq.heappush_max(stones, rem)
            # print(stones)
        if len(stones):
            return stones[0]
        else:
            return 0