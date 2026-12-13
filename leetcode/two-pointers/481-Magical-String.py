class Solution:
    def magicalString(self, n: int) -> int:

        if n == 0:
            return 0

        s = [1, 2, 2]

        head = 2
        num = 1

        while len(s) < n:

            repeat = s[head]

            for _ in range(repeat):
                if len(s) < n:
                    s.append(num)

            num = 3 - num
            head += 1

        return s.count(1)