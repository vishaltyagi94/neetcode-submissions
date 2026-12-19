class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        operation = {'+', '-', '/', '*'}
        stack = []
        for tok in tokens:
            if tok in operation:
                val2 = stack.pop()
                val1 = stack.pop()
                
                if tok == '+':
                    stack.append(val1 + val2)
                elif tok == '-':
                    stack.append(val1 - val2)
                elif tok == '*':
                    stack.append(val1 * val2)
                else:
                    stack.append(int(val1 / val2))
                
                    # print(stack[-1])
                # print(stack)
                
            else:
                stack.append(int(tok))
            
        return stack[-1]