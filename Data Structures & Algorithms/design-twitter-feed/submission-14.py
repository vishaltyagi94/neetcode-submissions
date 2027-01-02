class Twitter:

    def __init__(self):
        self.users = defaultdict(list) # userID : [(timeOfTweet, tweetID)]
        self.time = 0
        self.followData = defaultdict(set) # userID : [userIDs]
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.users[userId].append((self.time, tweetId))
        
        

    def getNewsFeed(self, userId: int) -> List[int]:
        
        minHeap = []
        res = []

        self.followData[userId].add(userId)    
        for user in self.followData[userId]:
            for tweet in self.users[user]:
                heapq.heappush(minHeap, tweet)
    
        # heapq.heapify(minHeap)

        while len(minHeap):
            item = heapq.heappop(minHeap)
            if len(minHeap) < 10:
                res.append(item[1])
        
        return res[::-1]
        

    def follow(self, followerId: int, followeeId: int) -> None:
        # print(self.users)
        
        self.followData[followerId].add(followeeId)
        # print(f"{followerId} is following {self.followData}")
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        
        self.followData[followerId].discard(followeeId)

