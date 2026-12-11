class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        for ch in s:
            if ch == "]":
                char = []

                while stack[-1] != "[":
                    char.append(stack.pop())

                char.reverse()
                stack.pop()

                num = ""
                while stack and stack[-1].isdigit():
                    num += stack.pop()

                num = num[::-1]
                decoded = ''.join(char)

                stack.append(decoded * int(num))

            else:
                stack.append(ch)

        return ''.join(stack)