import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operation = {'+':operator.add,
                '-':operator.sub,
                '*':operator.mul,
                '/':lambda a, b: int(a / b)}
        def dfs():
            token = tokens.pop()
            if token not in operation:
                return int(token)
            right = dfs()
            left = dfs()

            return operation[token](left,right)
        return dfs()