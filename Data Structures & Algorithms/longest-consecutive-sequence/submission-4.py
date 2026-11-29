class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        sortedNums = sorted(nums)
        counter = 0
        counterMax = 0
        for i in range(len(sortedNums)):
            if i == 0:
                counter = 1
                continue
            if (sortedNums[i] == sortedNums[i-1]+1) or (sortedNums[i] == sortedNums[i-1]):
                if (sortedNums[i] > sortedNums[i-1]):
                    counter += 1
            else:
                if counterMax < counter:
                    counterMax = counter
                counter = 1
        if counterMax < counter:
            counterMax = counter
        return counterMax
            