class Twitter:

    def __init__(self):
        self.users = defaultdict(list) # userID : [(timeOfTweet, tweetID)]
        self.time = 0
        self.followData = defaultdict(set) # userID : [userIDs]
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        if userId in self.users:
            self.users[userId].append((self.time, tweetId))
        else:
            self.users[userId] = [(self.time, tweetId)]
        

    def getNewsFeed(self, userId: int) -> List[int]:
        n = len(self.users[userId])
        minHeap = []
        for t in range(n-1, -1, -1):
            minHeap.append(self.users[userId][t])
        
        # print(minHeap)
        # print(self.followData)
        

        # print(maxHeap)
        res = []

        if userId in self.followData:    
            for user in self.followData[userId]:
                if user in self.users:
                    minHeap.extend(self.users[user])
        
        heapq.heapify(minHeap)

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
        for idx, following in enumerate(self.followData[followerId]):
            if following == followeeId:
                self.followData[followerId].remove(followeeId)
                return
                

