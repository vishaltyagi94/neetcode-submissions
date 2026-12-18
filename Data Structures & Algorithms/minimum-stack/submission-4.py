class MinStack:

    def __init__(self):
        self.stack = []
        self.mini = None
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.mini is None or val < self.mini:
            self.mini = val
        # print(self.stack)
        # print(self.mini)
        

    def pop(self) -> None:
        val = self.stack.pop()
        # print("popped-",val)
        if self.stack:
            if val == self.mini:
                self.mini = min(self.stack)
        else:
            self.mini = None
        
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.mini
        