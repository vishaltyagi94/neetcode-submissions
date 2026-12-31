class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = []
        res = []
        for i in points:
            distance.append((i[0]*i[0] + i[1]*i[1], [i[0],i[1]]))
        
        heapq.heapify(distance)

        while k > 0:
            d, c = heapq.heappop(distance)
            res.append(c)
            k-=1
        
        return res
