class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        seen = [0]*26
        
        for i in tasks:
            idx = ord(i) - ord('A')
            seen[idx] += 1
        
        maxHeap = [cnt for cnt in seen if cnt > 0]
        heapq.heapify_max(maxHeap)

        time = 0
        queue = deque()
        while maxHeap or queue:
            time += 1

            if not maxHeap:
                time = queue[0][1]
            else:
                cnt = heapq.heappop_max(maxHeap) - 1
                if cnt:
                    queue.append([cnt, time + n])
            
            if queue and queue[0][1] == time:
                heapq.heappush_max(maxHeap, queue.popleft()[0])
        
        return time

        # while len(tasks):
        #     if tasks[i] not in seen or (k - seen[tasks[i]] > n):
        #         seen[tasks[i]] = k
        #         minHeap.append((k, tasks[i]))
        #         tasks.pop(i)
        #         i -= 1
        #         k += 1
        #     elif turn>1:
        #         turn = 0
        #         k += 1
        #     i += 1
        #     print(f"i={i}\n")
        #     if i == len(tasks):
        #         i = 0
        #         turn += 1
        
        # heapq.heapify_max(minHeap)
        # return minHeap[0][0]
