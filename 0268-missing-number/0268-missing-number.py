class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # num=set(nums)
        n= len(nums)

        # for i in range(n+1):
        #     if i  not in nums:
        #         return i
        # return  TC-> O(n) SC -> O(N)


        #return ((n*(n+1))//2) - sum(nums) #tc -> o(n) bttt sc -> o(1) 
        return ((n*(n+1))//2)- sum(nums)

        