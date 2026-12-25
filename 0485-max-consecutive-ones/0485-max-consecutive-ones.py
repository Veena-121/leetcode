class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:

        count=0
        n=len(nums)
        max_count=0
        for i in range(n):
            if nums[i]==1:
                count+=1
            if nums[i] !=1 or i==n-1:
                max_count=max(max_count,count)
                count=0
        return max_count