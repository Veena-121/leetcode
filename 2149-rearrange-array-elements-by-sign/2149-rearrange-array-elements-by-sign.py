class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        # arr1=[]
        # arr2=[]
        
        # for i in range(len(nums)):
        #     if nums[i]>0:
        #         arr1.append(nums[i])
        #     else:
        #         arr2.append(nums[i])

        # for i in range(len(arr1)):
        #     pos=i*2
        #     neg=i*2+1
        #     nums[pos]=arr1[i]
        #     nums[neg]=arr2[i]

        # return nums
        n=len(nums)
        res=[0]*n
        p=0
        neg=1
        for i in range(n):
            if nums[i]>=0:
                res[p]= nums[i]
                p+=2
            else:
                res[neg]=nums[i]
                neg+=2
        return res



        
        