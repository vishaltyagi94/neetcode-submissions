class Twitter:

    def __init__(self):
        self.users = defaultdict(list) # userID : [(timeOfTweet, tweetID)]
        self.time = 0
        self.followData = defaultdict(set) # userID : [userIDs]
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.users[userId].append((self.time, tweetId))
        if len(self.users[userId]) > 10:
            self.users[userId].pop(0)
        # self.time -= 1
        
        

    def getNewsFeed(self, userId: int) -> List[int]:
        
        minHeap = []
        res = []

        self.followData[userId].add(userId)
        if len(self.followData[userId]) >= 10:
            maxHeap = []

            for user in self.followData[userId]:
                if user in self.users:
                    index = len(self.users[user]) - 1
                    time, tweetId = self.users[user][index]
                    heapq.heappush(maxHeap, [time, tweetId, user, index - 1])
                    # print("Push", maxHeap)
                    if len(maxHeap) > 10:
                        heapq.heappop(maxHeap)
                        # print("Pooped\n", maxHeap)
            
            while maxHeap:
                time, tweetId, user, index = heapq.heappop(maxHeap)
                heapq.heappush_max(minHeap, [time, tweetId, user, index - 1])
                # print(f"Transfer \n{maxHeap}\nto\n{minHeap}")

        else:
            for user in self.followData[userId]:
                if user in self.users:
                    index = len(self.users[user]) - 1
                    time, tweetId = self.users[user][index]
                    heapq.heappush_max(minHeap, [time, tweetId, user, index - 1])
        
        # heapq.heapify(minHeap)

        while minHeap and len(res) < 10:

            time, tweetId, user, index = heapq.heappop_max(minHeap)
            res.append(tweetId)
            if index >= 0:
                time, tweetId = self.users[user][index]
                heapq.heappush_max(minHeap, [time, tweetId, user, index - 1])
        
        return res
        

    def follow(self, followerId: int, followeeId: int) -> None:
        # print(self.users)
        
        self.followData[followerId].add(followeeId)
        # print(f"{followerId} is following {self.followData}")
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        
        self.followData[followerId].discard(followeeId)

