class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        hashmap = sorted(zip(position, speed), key=lambda x:x[0], reverse=True)
        
        blockingStack = []
        # count = 0
        # print(hashmap)
        for i in hashmap:
            finishTime = (target - i[0])/i[1]
            # print("Car=",i)

            while blockingStack and blockingStack[-1] >= finishTime:
                # print(blockingStack)
                # print(count)
                # print("After")
                finishTime = max(finishTime, blockingStack[-1])
                
                # count += 1
                blockingStack.pop()
            
            blockingStack.append(finishTime)
            # print(blockingStack)
            # print(count)
     

        # print(blockingStack)
        # print(count)
        return len(blockingStack)