class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # piles.sort()
        min_rate = sum(piles) // h
        l, r = max(min_rate,1), max(piles)
        valid_rate = l
        
        while l <= r:
            # print(l, r)

            rate = (l+r) // 2
            # print("rate=",rate)
            hours = 0
            for i in piles:
                hours += i // rate
                if i % rate != 0:
                    hours += 1
            # print("hours=",hours)
            
            if hours > h:
                l = rate + 1
            else:
                r = rate - 1
                valid_rate = rate
        return valid_rate
        # for i in range(mid, min_rate)
        