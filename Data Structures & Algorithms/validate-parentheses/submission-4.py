class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        if len(s) % 2 != 0:
            return False

        for i in s:
            if i == '(' or i == '{' or i == '[':
                stack.append(i)
            else:
                if len(stack):
                    if i == ')' and stack.pop() == '(':
                        continue
                    elif i == '}' and stack.pop() == '{':
                        continue
                    elif i == ']' and stack.pop() == '[':
                        continue
                    else:
                        return False
                else:
                    return False

        return len(stack) == 0              
                    