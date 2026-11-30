class MinStack:

    def __init__(self):
        self.stack = []
        self.minVal = [] # min at end most curr val

    def push(self, val: int) -> None:
        self.stack.append(val)

        if not self.minVal:
            self.minVal.append(val)
        else:
            minValue = min(val, self.minVal[-1])
            self.minVal.append(minValue)

    def pop(self) -> None:
        self.minVal.pop()
        self.stack.pop()
        
    def top(self) -> int:
        return self.stack[-1] # reflect new start

    def getMin(self) -> int:
        return self.minVal[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()