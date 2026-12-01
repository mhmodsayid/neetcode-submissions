import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        res=0
        operation = {'+':operator.add,
                     '-':operator.sub,
                     '*':operator.mul,
                     '/':lambda a, b: int(a / b)}

        for token in tokens:
            if token not in operation:
               stack.append(int(token))
            else:
                b=stack.pop()
                a=stack.pop()
                stack.append(int(operation.get(token)(a,b)))

        return stack.pop()
                
       