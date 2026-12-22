class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # n=len(nums)
        # my_dict={}
        # for i in range(n):
        #     my_dict[nums[i]]=0

        # j=0
        # for k in my_dict:
        #     nums[j]=k
        #     j+=1

        # return j

        #2POINTER
        n=len(nums)
        i=0
        if n==1:
            return 1
        for j in range(n):
            if nums[i]!=nums[j]:
                i+=1
                nums[i]=nums[j]
        return i+1
        # i=j=0
        # while j<n:
        #     if nums[i] == nums[j]:
        #         j+=1
        #     else:
        #         i+=1
        #         nums[i]=nums[j]
        # return i+1



        


        