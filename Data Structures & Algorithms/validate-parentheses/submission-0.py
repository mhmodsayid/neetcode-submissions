class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open_bracket = {
            "}":"{",
            ")":"(",
            "]":"["
        }
        for i in range(len(s)):
            if s[i] not in open_bracket:
                stack.append(s[i])
            else:
                if len(stack)==0:
                    return False
                if stack.pop() != open_bracket[s[i]]:
                    return False
        return len(stack)==0
