class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = []
        for i in points:
            distance.append(((math.sqrt(i[0]*i[0] + i[1]*i[1])), [i[0],i[1]]))
        
        heapq.heapify_max(distance)

        while len(distance) > k:
            heapq.heappop_max(distance)
        
        return [i[1] for i in distance]
