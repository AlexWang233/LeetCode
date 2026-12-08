class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        l = len(nums)
        if l <= 1:
            return 0
        leftAvg = []
        rightAvg = [0]
        cur = 0
        for n in nums:
            cur += n
            temp = cur // (len(leftAvg) + 1)
            leftAvg.append(temp)

        cur = 0
        for n in nums[:0:-1]:
            cur += n
            temp = cur // len(rightAvg)
            rightAvg.append(temp)
        rightAvg = rightAvg[::-1]
        #print(leftAvg, rightAvg)

        curMin = 10 ** 6
        ans = l
        for i in range(l):
            curDiff = abs(leftAvg[i] - rightAvg[i])
            if curDiff < curMin:
                curMin = curDiff
                ans = i

        return ans