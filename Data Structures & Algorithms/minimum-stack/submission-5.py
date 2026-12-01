class MinStack:

    def __init__(self):
        self.stack=[]
        self.min=None

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.min=val
        else:
            self.stack.append(val-self.min)
            if val < self.min:
                self.min = val
        

    def pop(self) -> None:
        num = self.stack.pop()
        if num < 0 :
            self.min =  self.min - num

        

    def top(self) -> int:
        top = self.stack[-1]
        if top >= 0:
            return self.min + top
        else:
            return self.min
        

    def getMin(self) -> int:
        return self.min
        
