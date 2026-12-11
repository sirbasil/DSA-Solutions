class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        sign = 1
        res = num = 0
        for ch in s:
            if ch.isdigit():
                num = num*10 + int(ch)
            elif ch == "+":
                res += num * sign
                num = 0
                sign = 1

            elif ch == "-":
                
                res += num * sign
                num = 0
                sign = -1
            
            elif ch == "(":
                stack.append(res)
                stack.append(sign)
                res = 0
                num = 0
                sign = 1

            elif ch ==")":
                res += num * sign
                num = 0
                res = res * stack.pop()
                res = res + stack.pop()

        return res + num * sign
    