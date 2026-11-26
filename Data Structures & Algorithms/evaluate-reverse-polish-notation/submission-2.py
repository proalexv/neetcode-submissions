class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens: 
            
            if token in {'+', '-', '*', '/'}: 
                if token == '+':
                    value2 = stack.pop()
                    value1 = stack.pop()
                    summation = int(value1) + int(value2)
                    stack.append(summation)
                
                elif token == '-':
                    value2 = stack.pop()
                    value1 = stack.pop()
                    sub = int(value1) - int(value2)
                    stack.append(sub)
                elif token == '*':
                    value2 = stack.pop()
                    value1 = stack.pop()
                    mul = int(value1) * int(value2)
                    stack.append(mul)
                elif token == '/':
                    value2 = stack.pop()
                    value1 = stack.pop()
                    div = int(int(value1) / int(value2))
                    stack.append(div)   
            else: 
                stack.append(int(token))
            
        return stack[0]
            


        