class Twitter:

    def __init__(self):
        self.users = defaultdict(list) # userID : [(timeOfTweet, tweetID)]
        self.time = 0
        self.followData = defaultdict(set) # userID : [userIDs]
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.users[userId].append((self.time, tweetId))
        
        

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []

        self.followData[userId].add(userId)
        for followeeId in self.followData[userId]:
            if followeeId in self.users:
                index = len(self.users[followeeId]) - 1
                count, tweetId = self.users[followeeId][index]
                heapq.heappush_max(minHeap, [count, tweetId, followeeId, index - 1])

        while minHeap and len(res) < 10:
            count, tweetId, followeeId, index = heapq.heappop_max(minHeap)
            res.append(tweetId)
            if index >= 0:
                count, tweetId = self.users[followeeId][index]
                heapq.heappush_max(minHeap, [count, tweetId, followeeId, index - 1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        # print(self.users)
        
        self.followData[followerId].add(followeeId)
        # print(f"{followerId} is following {self.followData}")
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        
        self.followData[followerId].discard(followeeId)

