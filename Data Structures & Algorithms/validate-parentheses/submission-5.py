class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }

        for c in s:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return True if not stack else False

        # stack = []
        # if len(s) % 2 != 0:
        #     return False

        # for i in s:
        #     if i == '(' or i == '{' or i == '[':
        #         stack.append(i)
        #     else:
        #         if len(stack):
        #             if i == ')' and stack.pop() == '(':
        #                 continue
        #             elif i == '}' and stack.pop() == '{':
        #                 continue
        #             elif i == ']' and stack.pop() == '[':
        #                 continue
        #             else:
        #                 return False
        #         else:
        #             return False

        # return len(stack) == 0              
                    