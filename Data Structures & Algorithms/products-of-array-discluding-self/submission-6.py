class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [0]*len(nums)
        counter = 1
        for i in range(len(nums)):
            if(i == 0):
                prefix[i] = counter
            else:
                counter *= nums[i-1]
                prefix[i] = counter
        output = [0]*len(nums)
        j = len(nums)-1
        counter = 1
        while j >= 0:
            if(j == len(nums)-1):
                output[j] = counter * prefix[j]
                counter = counter * nums[j]
            else:
                output[j] = counter * prefix[j]
                counter *= nums[j]
            
            j = j - 1
        return output
        

            