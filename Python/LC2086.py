class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        latestFoodIdx = -2
        n = len(hamsters)
        ans = 0
        for i, h in enumerate(hamsters):
            if h != 'H':
                continue
            if latestFoodIdx == i - 1:
                continue
            if i + 1 >= n or hamsters[i + 1] == 'H':
                if i == 0 or hamsters[i - 1] == 'H':
                    return -1
                latestFoodIdx = i - 1
                ans += 1
            else:
                latestFoodIdx = i + 1
                ans += 1
        return ans
