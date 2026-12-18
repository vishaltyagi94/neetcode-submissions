class MinStack:

    def __init__(self):
        self.stack = []
        

    def push(self, val: int) -> None:
        if len(self.stack) == 0:
            self.stack.append(0)
            self.mini = val
        else:
            self.stack.append(val - self.mini)
            if val - self.mini < 0:
                self.mini = val
            
        # print("stack=",self.stack)
        # print("mini=",self.mini)
        

    def pop(self) -> None:
        calc = self.stack.pop()
        if calc < 0:
            self.mini = self.mini - calc
        # print("stack=",self.stack)
        # print("mini=",self.mini)
        

    def top(self) -> int:
        top = self.stack[-1]
        if top > 0:
            return top + self.mini
        else:
            return self.mini
        

    def getMin(self) -> int:
        return self.mini
