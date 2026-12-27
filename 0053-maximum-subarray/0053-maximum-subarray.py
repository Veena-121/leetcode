from typing import List
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # n=len(nums)
        # maxi = float("-inf")
        # total =0

        # for i in range(n):
        #     total = total +nums[i]
        #     maxi = max(total,maxi)

        #     if total <0:
        #         total =0
        # return maxi

        n=len(nums)
        total=0
        max_sum=float('-inf')

        for i in range(n):
            total=total+nums[i]
            max_sum=max(max_sum,total)
            if total<0:
                total=0

        return max_sum


        