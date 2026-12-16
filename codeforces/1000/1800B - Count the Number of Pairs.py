
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input()

    freq = {}

    for ch in s:
        key = ch.lower()

        if key not in freq:
            freq[key] = [0, 0]

        if ch.islower():
            freq[key][0] += 1
        else:
            freq[key][1] += 1

    pairs = 0
    extra = 0

    for key in freq:
        lower = freq[key][0]
        upper = freq[key][1]

        pairs += min(lower, upper)
        extra += abs(lower - upper) // 2

    extra = min(k, extra)
    answer = pairs + extra

    print(answer)
